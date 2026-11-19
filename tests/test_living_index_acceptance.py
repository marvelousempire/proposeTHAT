"""End-to-end source acceptance for the living parent + recommendation indexes.

Runs in a temporary workspace copied from committed example records.
Does not contact GitHub, connect to machines, run models or modify repo files.
"""
import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from tools.build_inventory import generate, scan
from tools.recommendations_index import scan_recommendations

SOURCE = Path(__file__).resolve().parents[1]
PARENT = "kokonutui"

def bootstrap(root):
    exp = root / "experiments" / PARENT
    exp.mkdir(parents=True)
    (root / "records").mkdir()
    (root / "inventory").mkdir()
    for filename in ("manifest.json", "README.md", "review.md", "Makefile", "recommendations.json"):
        shutil.copyfile(SOURCE / "experiments" / PARENT / filename, exp / filename)
    shutil.copyfile(SOURCE / "records" / (PARENT + ".v2.json"), root / "records" / (PARENT + ".v2.json"))
    (root / "README.md").write_text("# Acceptance workspace\n")

def write_expected(root):
    files = generate(root)
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
    return files

class LivingIndexAcceptance(unittest.TestCase):
    def test_add_one_recommendation_updates_both_indexes_and_readme(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            bootstrap(root)
            before = write_expected(root)
            parent_entries = scan(root)
            children_before = scan_recommendations(root, parent_entries)
            old_count = len(children_before)
            self.assertGreaterEqual(old_count, 5)
            self.assertEqual(len(parent_entries), 1)
            self.assertEqual(json.loads((root / "inventory/experiments.json").read_text())["count"], 1)

            source = root / "experiments" / PARENT / "recommendations.json"
            packet = json.loads(source.read_text())
            child = copy.deepcopy(packet["recommendations"][-1])
            child["id"] = PARENT + "-r99"
            child["title"] = "Acceptance-only temporary component"
            child["why"] = "Test index generation without altering the source checkout"
            child["next_test"] = "Verify new entry appears in both indexes"
            child["status"] = "proposed"
            child["evidence_state"] = "unverified"
            child["adoption_receipt"] = None
            packet["recommendations"].append(child)
            source.write_text(json.dumps(packet, indent=2) + "\n")

            changed = generate(root)
            self.assertNotEqual(before[root / "README.md"], changed[root / "README.md"])
            self.assertIn("kokonutui-r99", changed[root / "README.md"])
            self.assertIn("Acceptance-only temporary component", changed[root / "README.md"])
            self.assertEqual(json.loads(changed[root / "inventory/recommendations.json"])["count"], old_count + 1)
            self.assertEqual(json.loads(changed[root / "inventory/experiments.json"])["count"], 1)

            # Source changed but committed indexes did not: a check must report drift.
            mismatched = [path for path, expected in changed.items() if path.read_text() != expected]
            self.assertIn(root / "README.md", mismatched)
            self.assertIn(root / "inventory/recommendations.json", mismatched)

            for path, contents in changed.items():
                path.write_text(contents)
            self.assertTrue(all(path.read_text() == contents for path, contents in generate(root).items()))

    def test_missing_children_or_provenance_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            bootstrap(root)
            parent_entries = scan(root)
            child_file = root / "experiments" / PARENT / "recommendations.json"
            child_file.unlink()
            with self.assertRaisesRegex(ValueError, "missing recommendations.json"):
                scan_recommendations(root, parent_entries)
            shutil.copyfile(SOURCE / "experiments" / PARENT / "recommendations.json", child_file)
            review = root / "experiments" / PARENT / "review.md"
            review.unlink()
            with self.assertRaisesRegex(ValueError, "missing review.md"):
                scan(root)

    def test_duplicate_recommendation_id_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            bootstrap(root)
            source = root / "experiments" / PARENT / "recommendations.json"
            packet = json.loads(source.read_text())
            packet["recommendations"].append(copy.deepcopy(packet["recommendations"][0]))
            source.write_text(json.dumps(packet, indent=2) + "\n")
            with self.assertRaisesRegex(ValueError, "not unique"):
                scan_recommendations(root, scan(root))

if __name__ == "__main__":
    unittest.main()
