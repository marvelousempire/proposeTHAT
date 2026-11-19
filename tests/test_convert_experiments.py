import json
import unittest
from pathlib import Path
from engine.new_record import convert
from engine.validate_research import audit

ROOT=Path(__file__).resolve().parents[1]
FOLDERS=("lemo-opuscar","pentest-agent-suite-claude","rust-anything",
         "comfyui-photoshoot","agent-reach","rag-anything",
         "qwen3-8-27b-ultimate-heretic-agi-neo","penclaw-glm-5-3-offensive-cyber","artcraft-adobe-suite","reverse-engineer-anything-rea","meshtastic-raven")

# Kokonut UI uses the same experiment v1 intake contract.
class ConversionTests(unittest.TestCase):
    def test_every_intake_migrates_to_same_contract(self):
        for slug in FOLDERS:
            with self.subTest(slug=slug):
                m=json.loads((ROOT/"experiments"/slug/"manifest.json").read_text())
                r=convert(m,"experiments/"+slug)
                self.assertEqual(audit(r),[])
                self.assertEqual(r["decision"]["state"],"hold")
                self.assertEqual(r["receipts"]["installed"]["state"],"unknown")
                self.assertEqual(r["cluster"]["strategies"][-1]["state"],"blocked")
                self.assertEqual(r["presentation"]["mode"],"none")
    def test_unrecognized_manifest_refuses(self):
        with self.assertRaises(ValueError):
            convert({"schema":"unrelated","id":"z","review_date":"2026-11-19"},"none")
    def test_training_model_not_assumed(self):
        m=json.loads((ROOT/"experiments/qwen3-8-27b-ultimate-heretic-agi-neo/manifest.json").read_text())
        r=convert(m,"experiments/qwen3-8-27b-ultimate-heretic-agi-neo")
        self.assertEqual(r["stack"]["model_training"],"unverified")
if __name__=="__main__": unittest.main()
