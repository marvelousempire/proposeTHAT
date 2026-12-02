"""Reject preparation drift and invented proof without touching a device."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from tools.check_oh_negative_preparation import PreparationError, check_packet


ROOT = Path(__file__).resolve().parents[1]
INTAKE = ROOT / "intakes" / "home-assistant-20261201"


class OhNegativePreparationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.intake = Path(self.temporary.name) / "intake"
        shutil.copytree(INTAKE, self.intake)
        self.packet = self.intake / "oh-negative"

    def change(self, relative, transform):
        path = self.packet / relative
        data = json.loads(path.read_text())
        transform(data)
        path.write_text(json.dumps(data, indent=2) + "\n")

    def test_real_preparation_preserves_recommendations_and_distinct_counts(self):
        self.assertEqual(check_packet(self.packet), {
            "id": "home-assistant", "slices": 12, "references": 14,
            "recommendations": 8, "capability_groups": 7, "donor_slices": 24,
        })

    def test_downgrading_primary_target_refuses(self):
        self.change("preparation.json", lambda value: value.update(primary_target="ACT V5"))
        with self.assertRaisesRegex(PreparationError, "primary target"):
            check_packet(self.packet)

    def test_missing_slice_settings_refuses(self):
        self.change("state-read/slice.json", lambda value: value.pop("settings"))
        with self.assertRaisesRegex(PreparationError, "settings"):
            check_packet(self.packet)

    def test_live_completion_and_invented_order_refuse(self):
        path = self.packet / "preparation.json"
        original = path.read_text()
        for field, claimed in (("installed", True), ("production_accepted", True),
                               ("five_star_complete", True), ("registered_order", "invented-order")):
            with self.subTest(field=field):
                path.write_text(original)
                self.change("preparation.json", lambda value: value["receiving"].update({field: claimed}))
                with self.assertRaisesRegex(PreparationError, field):
                    check_packet(self.packet)

    def test_invented_frequency_coordinates_refuse(self):
        self.change("state-read/slice.json", lambda value: value["particular_frequency"].update(coordinates=[1, 2, 3]))
        with self.assertRaisesRegex(PreparationError, "Particular Frequency"):
            check_packet(self.packet)

    def test_unknown_recommendation_refuses(self):
        self.change("preparation.json", lambda value: value["slices"][0].update(recommendation_ids=["invented-r99"]))
        with self.assertRaisesRegex(PreparationError, "unknown recommendation"):
            check_packet(self.packet)

    def test_unknown_card_reference_refuses(self):
        self.change("preparation.json", lambda value: value["composition"]["cards"][0]["slices"].append("invented-slice"))
        with self.assertRaisesRegex(PreparationError, "unknown slice"):
            check_packet(self.packet)

    def test_recommendation_and_slice_maps_must_agree_in_both_directions(self):
        self.change("../recommendations.json", lambda value: value["recommendations"][0].update(microslice_ids=["home-assistant.sensor-ingest"]))
        with self.assertRaisesRegex(PreparationError, "mappings disagree"):
            check_packet(self.packet)

    def test_capability_applicability_requires_a_reason(self):
        self.change("preparation.json", lambda value: value["capability_reviews"][0].pop("reason"))
        with self.assertRaisesRegex(PreparationError, "reason"):
            check_packet(self.packet)

    def test_missing_or_wrong_donor_repository_refuses(self):
        path = self.packet / "preparation.json"
        original = path.read_text()
        for repository in (None, "https://github.com/example/wrong-owner"):
            with self.subTest(repository=repository):
                path.write_text(original)
                if repository is None:
                    self.change("preparation.json", lambda value: value["capability_reviews"][0].pop("donor_repository"))
                else:
                    self.change("preparation.json", lambda value: value["capability_reviews"][0].update(donor_repository=repository))
                with self.assertRaisesRegex(PreparationError, "donor repository"):
                    check_packet(self.packet)

    def test_reference_count_cannot_be_reported_as_unique_definitions(self):
        self.change("preparation.json", lambda value: value["composition"]["counts"].update(slice_definitions=14))
        with self.assertRaisesRegex(PreparationError, "composition counts"):
            check_packet(self.packet)

    def test_removing_a_capability_group_or_donor_refuses(self):
        path = self.packet / "preparation.json"
        original = path.read_text()
        for transform, message in (
            (lambda value: value["capability_reviews"].pop(), "owner group"),
            (lambda value: value["capability_reviews"][0]["source_slices"].pop(), "source slices"),
        ):
            with self.subTest(message=message):
                path.write_text(original)
                self.change("preparation.json", transform)
                with self.assertRaisesRegex(PreparationError, message):
                    check_packet(self.packet)

    def test_changing_owner_revision_requires_a_new_review(self):
        self.change("preparation.json", lambda value: value["owner_source"].update(revision="a" * 40))
        with self.assertRaisesRegex(PreparationError, "reviewed capability baseline"):
            check_packet(self.packet)

    def test_escaping_reference_path_refuses(self):
        outside = Path(self.temporary.name) / "outside.md"
        outside.write_text("Existing file outside the intake")
        self.change("preparation.json", lambda value: value.update(intent_ref="../../outside.md"))
        with self.assertRaisesRegex(PreparationError, "escapes the intake"):
            check_packet(self.packet)

    def test_symlink_and_undeclared_folder_refuse(self):
        extra = self.packet / "undeclared"
        extra.mkdir()
        with self.assertRaisesRegex(PreparationError, "undeclared"):
            check_packet(self.packet)
        extra.rmdir()
        extra.symlink_to(self.packet / "state-read", target_is_directory=True)
        with self.assertRaisesRegex(PreparationError, "symlink"):
            check_packet(self.packet)

    def test_duplicate_output_target_refuses(self):
        target = json.loads((self.packet / "state-read/node.json").read_text())["targets"]
        self.change("event-subscribe/node.json", lambda value: value.update(targets=target))
        with self.assertRaisesRegex(PreparationError, "duplicate or reserved target"):
            check_packet(self.packet)

    def test_compiler_node_and_slice_contract_must_agree(self):
        self.change("state-read/node.json", lambda value: value.update(output="Claim a different result"))
        with self.assertRaisesRegex(PreparationError, "differs from slice contract"):
            check_packet(self.packet)

    def test_cli_is_read_only_and_reports_source_scope(self):
        before = {path.relative_to(self.intake): path.read_bytes() for path in self.intake.rglob("*") if path.is_file()}
        result = subprocess.run([sys.executable, str(ROOT / "tools/check_oh_negative_preparation.py"),
                                 "--packet", str(self.packet)], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("source preparation only", result.stdout)
        self.assertIn("installed=false; receiving=unverified", result.stdout)
        after = {path.relative_to(self.intake): path.read_bytes() for path in self.intake.rglob("*") if path.is_file()}
        self.assertEqual(after, before)


if __name__ == "__main__":
    unittest.main()
