import copy
import json
import unittest
from pathlib import Path

from engine.validate_research import audit, compare_cluster

ROOT=Path(__file__).resolve().parents[1]
SAMPLE=ROOT/"records/qwen3-8-27b-ultimate-heretic-agi-neo.v2.json"

class ResearchRecordTests(unittest.TestCase):
    def setUp(self):
        self.r=json.loads(SAMPLE.read_text())

    def test_reference_record_has_all_sections_and_holds(self):
        self.assertEqual(audit(self.r), [])
        self.assertEqual(self.r["decision"]["state"],"hold")
        self.assertFalse(self.r["performance"]["comparison_valid"])

    def test_missing_nested_field_fails(self):
        del self.r["hardware"]["machines"][0]["memory_gb"]
        self.assertTrue(any("memory_gb" in e for e in audit(self.r)))

    def test_unexpected_field_fails(self):
        self.r["identity"]["made_up_installation"] = True
        self.assertTrue(any("unknown key" in e for e in audit(self.r)))

    def test_wrong_data_type_fails(self):
        self.r["hardware"]["machines"][0]["memory_gb"] = "128 gigabytes"
        self.assertTrue(any("memory_gb" in e for e in audit(self.r)))

    def test_cloud_provider_adoption_refused(self):
        self.r["decision"]["state"]="adopt"
        self.r["decision"]["human_acceptance"]="accepted"
        self.r["receipts"]["tested"]={"state":"verified","reference":"synthetic-test","observed_at":"2026-11-19"}
        self.r["risk_privacy"]["local_first"]={
            "execution":"remote","inference":"remote","browser_control":"remote",
            "private_data_egress":"allowed","cloud_fallback":"enabled",
            "endpoint_policy":"open","proven_by":"synthetic","test_state":"passed"}
        self.assertTrue(any("fully local" in e for e in audit(self.r)))

    def test_local_only_must_be_proven_even_if_claimed(self):
        self.r["decision"]["state"]="reuse"
        self.r["decision"]["human_acceptance"]="accepted"
        self.r["receipts"]["tested"]={"state":"verified","reference":"synthetic-test","observed_at":"2026-11-19"}
        self.r["risk_privacy"]["local_first"]={
            "execution":"local","inference":"local","browser_control":"none",
            "private_data_egress":"unknown","cloud_fallback":"disabled",
            "endpoint_policy":"deny-by-default","proven_by":None,"test_state":"unverified"}
        self.assertTrue(any("fully local" in e for e in audit(self.r)))

    def test_missing_section_fails(self):
        del self.r["hardware"]
        self.assertTrue(any("hardware" in e for e in audit(self.r)))

    def test_cannot_claim_running_without_install(self):
        self.r["receipts"]["running"]={"state":"verified","reference":"fake","observed_at":"2026-11-19"}
        self.assertTrue(any("installed" in e for e in audit(self.r)))

    def test_cannot_claim_benchmark_without_test(self):
        self.r["receipts"]["benchmarked"]={"state":"verified","reference":"fake","observed_at":"2026-11-19"}
        self.assertTrue(any("tested" in e for e in audit(self.r)))

    def test_cannot_qualify_distributed_model_without_evidence(self):
        self.r["cluster"]["strategies"][-1]["state"]="qualified"
        self.assertTrue(any("distributed" in e or "qualified" in e for e in audit(self.r)))

    def test_cannot_select_candidate(self):
        self.r["cluster"]["selected_strategy"]="parallel"
        self.assertTrue(any("selected cluster" in e for e in audit(self.r)))

    def test_cannot_claim_speedup_without_measurements(self):
        self.r["performance"]["comparison_valid"]=True
        self.assertTrue(any("comparison" in e or "measured" in e for e in audit(self.r)))

    def test_cannot_adopt_without_real_tests_and_acceptance(self):
        self.r["decision"]["state"]="adopt"
        self.assertTrue(any("adoption" in e for e in audit(self.r)))

    def test_cannot_claim_installed_from_prepared_folder(self):
        self.r["experiment"]["setup_state"]="installed"
        self.assertTrue(any("installed" in e for e in audit(self.r)))

    def test_cannot_claim_stage_without_receiver(self):
        self.r["presentation"]["stage_verified"]=True
        self.assertTrue(any("receiver" in e for e in audit(self.r)))

    def test_cannot_claim_production_change_without_authorization(self):
        self.r["receipts"]["production_changed"]={"state":"verified","reference":"fake","observed_at":"2026-11-19"}
        self.assertTrue(any("authorization" in e for e in audit(self.r)))

    def test_compare_is_read_only_and_discloses_blocked(self):
        original=copy.deepcopy(self.r)
        rows=compare_cluster(self.r)
        self.assertEqual(self.r,original)
        self.assertEqual(len(rows),5)
        self.assertEqual(rows[-1]["state"],"blocked")

    def test_missing_worker_blocks(self):
        self.r["cluster"]["strategies"][0]["workers"]=["invented-machine"]
        self.assertTrue(any("unknown worker" in e for e in audit(self.r)))

if __name__=="__main__":
    unittest.main()
