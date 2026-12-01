import unittest
from tools.container_trial import plan
class ContainerTrialTests(unittest.TestCase):
    def test_pin_required(self):
        with self.assertRaises(ValueError): plan("docker","alpine:latest","fixture")
    def test_docker_boundary(self):
        p=plan("docker","alpine@sha256:"+"a"*64,"fixture")
        for flag in ["--read-only","--cap-drop","--security-opt","--pids-limit","--network","none"]:
            self.assertIn(flag,p)
        self.assertNotIn("-v",p)
        self.assertNotIn("-p",p)
    def test_apple_plan(self):
        self.assertEqual(plan("apple","alpine@sha256:"+"a"*64,"fixture")[0],"container")
