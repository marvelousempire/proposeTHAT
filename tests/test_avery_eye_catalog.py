"""Avery Eye source catalog integrity. Offline; no simulation of installed features."""
import json
import unittest
from pathlib import Path
from engine.validate_research import audit
from tools.build_inventory import generate

ROOT=Path(__file__).resolve().parents[1]
SLUG="avery-eye-setting-to-actor"
PARENT=ROOT/"experiments"/SLUG

class AveryEyeCatalogTests(unittest.TestCase):
    def test_truthful_13_section_source_record(self):
        record=json.loads((ROOT/"records"/(SLUG+".v2.json")).read_text())
        self.assertEqual(audit(record),[])
        self.assertFalse(record["presentation"]["receiver_verified"])
        self.assertFalse(record["presentation"]["stage_verified"])
        self.assertEqual(record["receipts"]["installed"]["state"],"unknown")
        self.assertEqual(record["receipts"]["tested"]["state"],"unknown")
        self.assertEqual(record["performance"]["comparison_valid"],False)
        self.assertEqual(record["decision"]["state"],"research")

    def test_all_distinct_high_value_hypotheses_are_individually_owned(self):
        packet=json.loads((PARENT/"recommendations.json").read_text())
        rows=packet["recommendations"]
        self.assertEqual(len(rows),21)
        self.assertEqual(len({row["id"] for row in rows}),len(rows))
        self.assertEqual([r["id"] for r in rows],[f"{SLUG}-r{i:02d}" for i in range(1,22)])
        for row in rows:
            self.assertEqual(row["status"],"proposed")
            self.assertEqual(row["evidence_state"],"unverified")
            self.assertIsNone(row["adoption_receipt"])
            self.assertTrue(row["receiving"]["function_owner"])
            self.assertTrue(row["receiving"]["result_owner"])
            self.assertEqual(row["value_hypothesis"]["willingness_to_pay"],"unmeasured")
            self.assertEqual(row["value_hypothesis"]["customer_demand"],"unverified")
            self.assertIsNone(row["value_hypothesis"]["estimated_financial_return"])

    def test_living_catalog_preserves_all_parents_and_children(self):
        generated=generate(ROOT)
        index=json.loads(generated[ROOT/"inventory"/"experiments.json"])
        recommendations=json.loads(generated[ROOT/"inventory"/"recommendations.json"])
        self.assertEqual(index["count"],len(index["entries"]))
        self.assertEqual(recommendations["count"],len(recommendations["entries"]))
        self.assertGreaterEqual(index["count"],23)
        self.assertGreaterEqual(recommendations["count"],140)
        self.assertTrue(any(row["id"]==SLUG for row in index["entries"]))
        self.assertEqual(len([r for r in recommendations["entries"] if r["parent_id"]==SLUG]),21)
        for path,expected in generated.items():
            self.assertEqual(path.read_text(),expected,"Generated catalog drift: "+str(path))

if __name__=="__main__":
    unittest.main()
