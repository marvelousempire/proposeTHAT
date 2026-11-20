"""The 30 concept-child records are source-only and indexed exactly once."""
import json
import pathlib
import unittest

ROOT=pathlib.Path(__file__).resolve().parents[1]
ID="stackthat-productivity-value-opportunities"

class OpportunityIntake(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parent=json.loads((ROOT/"experiments"/ID/"manifest.json").read_text())
        cls.children=json.loads((ROOT/"experiments"/ID/"recommendations.json").read_text())
        cls.record=json.loads((ROOT/"records"/(ID+".v2.json")).read_text())
        cls.index=json.loads((ROOT/"inventory/experiments.json").read_text())
        cls.child_index=json.loads((ROOT/"inventory/recommendations.json").read_text())

    def test_parent_and_child_registry(self):
        self.assertEqual(self.parent["id"],ID)
        self.assertEqual(self.record["identity"]["id"],ID)
        self.assertEqual(self.children["parent_id"],ID)
        self.assertEqual(len(self.children["recommendations"]),30)
        self.assertEqual(len(set(x["id"] for x in self.children["recommendations"])),30)
        self.assertTrue(any(x["id"]==ID for x in self.index["entries"]))
        self.assertEqual(self.index["count"],len(self.index["entries"]))
        self.assertEqual(self.child_index["count"],len(self.child_index["entries"]))
        self.assertEqual(sum(x["parent_id"]==ID for x in self.child_index["entries"]),30)

    def test_no_imaginary_demand_or_adoption(self):
        self.assertFalse(self.parent["installed"])
        self.assertFalse(self.parent["tested"])
        self.assertFalse(self.parent["hardware_verified"])
        self.assertEqual(self.record["decision"]["state"],"research")
        self.assertFalse(self.record["performance"]["comparison_valid"])
        for child in self.children["recommendations"]:
            self.assertEqual(child["market_demand"],"unverified-hypothesis")
            self.assertIsNone(child["adoption_receipt"])
            self.assertEqual(child["evidence_state"],"unverified")
            self.assertIn(child["status"],("proposed","hold"))
            self.assertTrue((ROOT/child["source_ref"]).is_file())

    def test_library_ids_and_local_ids_are_stably_related(self):
        for number,child in enumerate(self.children["recommendations"],1):
            self.assertEqual(child["id"],ID+"-r%02d"%number)
            self.assertEqual(child["source_value_id"],"stackthat-value-r%02d"%number)
            self.assertTrue(child["linked_source_url"].startswith("https://github.com/"))
            self.assertTrue(child["receiving"]["function_owner"])
            self.assertTrue(child["receiving"]["result_owner"])

    def test_owner_research_validator(self):
        from engine.validate_research import audit
        self.assertEqual(audit(self.record),[])

if __name__=="__main__":unittest.main()
