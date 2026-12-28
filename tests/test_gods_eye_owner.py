import importlib.util
import pathlib
import tempfile
import unittest
from unittest.mock import patch

ROOT=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("gev_owner",ROOT/"experiments/gods-eye-view/owner.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


class OwnerTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.owner=m.Owner(pathlib.Path(self.temp.name)/"home",pathlib.Path(self.temp.name)/"received"/"owner.py")

    def test_unreceived_launch_refuses(self):
        with self.assertRaisesRegex(m.Refused,"Receive"):
            self.owner.launch()

    def test_initial_status(self):
        self.assertEqual(self.owner.status()["state"],"stopped")

    def test_occupied_port_refuses_without_spawning(self):
        with patch.object(self.owner,"verified_source",return_value=self.owner.source),patch.object(m,"free_port",return_value=False),patch.object(m.subprocess,"Popen") as popen:
            with self.assertRaisesRegex(m.Refused,"occupied"):
                self.owner.launch()
            popen.assert_not_called()

    def test_live_owner_reuses_only_ready_instance(self):
        with patch.object(self.owner,"verified_source"),patch.object(self.owner,"record",return_value={"pid":22}),patch.object(m,"ready",return_value=True),patch.object(m.subprocess,"Popen") as popen:
            self.assertTrue(self.owner.launch()["reused"])
            popen.assert_not_called()

    def test_link_refused(self):
        self.owner.home.mkdir()
        self.owner.source.symlink_to(self.owner.home)
        with self.assertRaisesRegex(m.Refused,"Linked"):
            self.owner.status()

    def test_tampered_receipt_refused(self):
        self.owner.home.mkdir()
        self.owner.receipt.write_text('{"pid":1}')
        with self.assertRaisesRegex(m.Refused,"Unrecognized"):
            self.owner.status()

if __name__=="__main__":unittest.main()
