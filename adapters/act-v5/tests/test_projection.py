import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from plan_projection import plan

class ProjectionTests(unittest.TestCase):
    def setUp(self):
        self.subject={"id":"film-1","kind":"video","source_verified":True,"output_verified":True,
                      "required_capabilities":["video-playback"]}
        self.seats=[{"id":"mac-example","priority":1,"status":"verified","health":"verified",
                     "observation_fresh":True,"authorized":True,"capabilities":["video-playback"]}]
        self.receivers=[{"id":"bone-owner","mode":"bone-fast-look","status":"verified","health":"verified",
                         "observation_fresh":True,"controls_authorized":True,"owner_revision":"demo-revision",
                         "kinds":["video"]},
                        {"id":"canvas-owner","mode":"full-grand-canvas","status":"verified","health":"verified",
                         "observation_fresh":True,"controls_authorized":True,"owner_revision":"demo-revision",
                         "kinds":["video"]}]

    def test_both_choices_with_explicit_fixture(self):
        r=plan(self.subject,self.seats,self.receivers)
        self.assertEqual(r["status"],"ready-for-user-choice")
        self.assertEqual([x["mode"] for x in r["choices"]],["bone-fast-look","full-grand-canvas"])
        self.assertTrue(all(x["available"] for x in r["choices"]))
        self.assertEqual(r["effect"],"none")

    def test_unverified_output_holds(self):
        self.subject["output_verified"]=False
        self.assertEqual(plan(self.subject,self.seats,self.receivers)["status"],"hold")

    def test_stale_hardware_holds(self):
        self.seats[0]["observation_fresh"]=False
        self.assertEqual(plan(self.subject,self.seats,self.receivers)["status"],"hold")

    def test_missing_bone_never_substituted(self):
        self.receivers=self.receivers[1:]
        r=plan(self.subject,self.seats,self.receivers)
        self.assertFalse(r["choices"][0]["available"])
        self.assertTrue(r["choices"][1]["available"])

    def test_unverified_bone_holds_mode(self):
        self.receivers[0]["status"]="unknown"
        self.assertFalse(plan(self.subject,self.seats,self.receivers)["choices"][0]["available"])

    def test_no_port_or_run_claim(self):
        r=plan(self.subject,self.seats,self.receivers)
        self.assertNotIn("port",r)
        self.assertEqual(r["effect"],"none")

if __name__=="__main__":
    unittest.main()
