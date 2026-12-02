"""Exercise preparation defaults without qualifying a runtime or changing old work."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from engine.new_record import convert
from engine.validate_research import audit


ROOT = Path(__file__).resolve().parents[1]


class OhNegativeDefaultTests(unittest.TestCase):
    def manifest(self, kind="software"):
        return {
            "schema": "proposethat.experiment/v1",
            "id": "sample-candidate",
            "kind": kind,
            "review_date": "2026-12-02",
            "upstream": {
                "url": "https://example.invalid/sample-candidate",
                "revision": "source-revision",
                "license": "unverified",
            },
        }

    def test_new_records_carry_preparation_requirements_across_candidate_types(self):
        for kind, category in (("software", "software"), ("llm", "model"), ("hardware", "hardware")):
            with self.subTest(kind=kind):
                source = self.manifest(kind)
                original = copy.deepcopy(source)
                record = convert(source, "experiments/sample-candidate")
                self.assertEqual(audit(record), [])
                self.assertEqual(source, original)
                self.assertEqual(record["identity"]["kind"], category)
                self.assertEqual(record["identity"]["upstream_revision"], "source-revision")
                self.assertIn("Oh Negative", record["function_result"]["expected_result"])
                self.assertIn("ACT V5", record["function_result"]["expected_result"])
                requirements = " ".join(record["function_result"]["acceptance"])
                self.assertIn("docs/OH-NEGATIVE-PREPARATION.md", requirements)
                self.assertIn("MicroSlices", requirements)
                self.assertIn("Particular Frequency", requirements)
                self.assertTrue({"Oh Negative", "ACT V5", "Pineal", "ClusterTHAT"}.issubset(
                    record["ecosystem"]["owners_compared"]))

    def test_preparation_defaults_do_not_claim_qualification_or_execution(self):
        record = convert(self.manifest(), "experiments/sample-candidate")
        self.assertEqual(record["decision"]["state"], "hold")
        self.assertEqual(record["decision"]["human_acceptance"], "pending")
        self.assertEqual(record["presentation"], {
            "mode": "none", "receiver_verified": False, "stage_verified": False,
        })
        self.assertEqual(record["experiment"]["test_state"], "not-run")
        self.assertEqual(record["ecosystem"]["existing_capabilities"], [])
        self.assertEqual(record["cluster"]["owner"], "ClusterTHAT")
        self.assertIsNone(record["cluster"]["selected_strategy"])
        self.assertFalse(record["performance"]["comparison_valid"])
        self.assertEqual(record["risk_privacy"]["authorization"], "not-requested")
        for receipt in record["receipts"].values():
            self.assertEqual(receipt, {"state": "unknown", "reference": None, "observed_at": None})

    def test_cli_preserves_manifest_and_refuses_to_replace_an_existing_record(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            manifest = folder / "manifest.json"
            output = folder / "record.v2.json"
            original_source = json.dumps(self.manifest(), indent=2) + "\n"
            manifest.write_text(original_source)
            command = [sys.executable, "-m", "engine.new_record", str(manifest), "--output", str(output)]
            created = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(created.returncode, 0, created.stderr)
            self.assertEqual(manifest.read_text(), original_source)
            record = json.loads(output.read_text())
            self.assertEqual(audit(record), [])
            self.assertEqual(record, convert(self.manifest(), folder.as_posix()))

            # An earlier record, including its historical wording, must survive a rerun.
            record["function_result"]["expected_result"] = "Earlier dated assessment"
            previous = json.dumps(record, indent=2) + "\n"
            output.write_text(previous)
            refused = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(refused.returncode, 0)
            self.assertIn("Refusing overwrite", refused.stderr)
            self.assertEqual(output.read_text(), previous)
            self.assertEqual(manifest.read_text(), original_source)


if __name__ == "__main__":
    unittest.main()
