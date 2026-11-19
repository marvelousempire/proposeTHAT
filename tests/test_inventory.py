import json
import tempfile
import unittest
from pathlib import Path
from tools.build_inventory import scan, generate, category
from tools.recommendations_index import scan_recommendations

ROOT = Path(__file__).resolve().parents[1]

class InventoryTests(unittest.TestCase):
    def test_every_real_experiment_is_in_the_index(self):
        entries = scan(ROOT)
        actual = {p.name for p in (ROOT / "experiments").iterdir() if p.is_dir() and not p.name.startswith(".")}
        self.assertEqual(actual, {e["id"] for e in entries})
        self.assertEqual(len(entries), len(actual))
        self.assertTrue(all(e["record"].endswith(e["id"] + ".v2.json") for e in entries))

    def test_every_experiment_has_individual_recommendations(self):
        entries = scan(ROOT)
        children = scan_recommendations(ROOT, entries)
        self.assertEqual(set(e["id"] for e in entries), set(c["parent_id"] for c in children))
        self.assertEqual(len(children), len(set(c["id"] for c in children)))
        self.assertGreaterEqual(len(children), len(entries))
        for child in children:
            self.assertTrue(child["owners"])
            self.assertTrue(child["next_test"])
            self.assertTrue(child["source_ref"])
            self.assertEqual(child["evidence_state"], "unverified" if child["status"] == "proposed" else child["evidence_state"])

    def test_no_empty_parent_recommendations(self):
        entries = [{"id":"blank"}]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            folder = root / "experiments" / "blank"
            folder.mkdir(parents=True)
            (folder / "recommendations.json").write_text(json.dumps({
                "schema":"proposethat.recommendations/v1",
                "parent_id":"blank",
                "recommendations":[]
            }))
            with self.assertRaisesRegex(ValueError, "missing or empty recommendation children"):
                scan_recommendations(root, entries)

    def test_unverified_child_cannot_claim_integration(self):
        entries=[{"id":"source"}]
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            folder=root/"experiments"/"source"
            folder.mkdir(parents=True)
            (folder/"review.md").write_text("Source review")
            (folder/"recommendations.json").write_text(json.dumps({
                "schema":"proposethat.recommendations/v1","parent_id":"source",
                "recommendations":[{
                    "id":"source-r01","title":"Test feature","role":"Study",
                    "result":"Result","owners":["ACT V5"],"status":"integrated",
                    "evidence_state":"unverified","source_ref":"experiments/source/review.md",
                    "why":"Original recommendation","next_test":"Run proof",
                    "receiving":{"function_owner":"Nephew One","result_owner":"Niece One"},
                    "adoption_receipt":None
                }]
            }))
            with self.assertRaisesRegex(ValueError, "without verified receipt"):
                scan_recommendations(root, entries)

    def test_files_match_authoritative_folders(self):
        for path, generated in generate(ROOT).items():
            with self.subTest(path=path.name):
                self.assertTrue(path.is_file(), str(path))
                self.assertEqual(path.read_text(), generated)

    def test_missing_research_record_refuses(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            exp = root / "experiments" / "new-tool"
            exp.mkdir(parents=True)
            for name in ("README.md", "review.md", "Makefile"):
                (exp / name).write_text("research")
            (exp / "manifest.json").write_text(json.dumps({
                "schema": "proposethat.experiment/v1", "id": "new-tool",
                "upstream": {"url": "https://github.com/example/new-tool"},
                "review_date": "2026-11-19", "installed": False
            }))
            with self.assertRaisesRegex(ValueError, "missing records/new-tool.v2.json"):
                scan(root)

    def test_manifest_identity_mismatch_refuses(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            exp = root / "experiments" / "correct-tool"
            exp.mkdir(parents=True)
            (root / "records").mkdir()
            for name in ("README.md", "review.md", "Makefile"):
                (exp / name).write_text("research")
            (exp / "manifest.json").write_text(json.dumps({
                "schema": "proposethat.experiment/v1", "id": "wrong-tool",
                "upstream": {"url": "https://github.com/example/correct-tool"},
                "review_date": "2026-11-19", "installed": False
            }))
            (root / "records" / "correct-tool.v2.json").write_text(json.dumps({
                "schema": "proposethat.research-record/v2",
                "identity": {"id": "correct-tool"},
                "decision": {"state": "hold"},
                "receipts": {k: {"state": "unknown"} for k in (
                    "source", "installed", "running", "tested", "benchmarked", "production_changed")}
            }))
            with self.assertRaisesRegex(ValueError, "manifest identity/schema mismatch"):
                scan(root)

    def test_orphan_record_refuses(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            (root / "experiments" / "active").mkdir(parents=True)
            (root / "records").mkdir()
            for name in ("README.md", "review.md", "Makefile"):
                (root / "experiments" / "active" / name).write_text("research")
            (root / "experiments" / "active" / "manifest.json").write_text(json.dumps({
                "schema":"proposethat.experiment/v1", "id":"active",
                "review_date":"2026-11-19", "installed":False,
                "upstream":{"url":"https://github.com/example/active"}
            }))
            receipt = {k:{"state":"unknown"} for k in
                       ("source","installed","running","tested","benchmarked","production_changed")}
            (root / "records" / "active.v2.json").write_text(json.dumps({
                "schema":"proposethat.research-record/v2",
                "identity":{"id":"active"}, "decision":{"state":"hold"},
                "receipts":receipt
            }))
            (root / "records" / "forgotten.v2.json").write_text("{}")
            with self.assertRaisesRegex(ValueError, "orphan v2 record"):
                scan(root)

    def test_categories_keep_model_and_game_distinct(self):
        self.assertEqual(category("local-llm", "qwen-test"), "Models")
        self.assertEqual(category("skill", "awesome-gamedev-agent-skills"), "Games")

if __name__ == "__main__":
    unittest.main()
