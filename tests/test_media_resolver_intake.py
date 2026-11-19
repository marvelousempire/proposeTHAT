import importlib.util
from pathlib import Path
import tempfile
import unittest

S = Path(__file__).resolve().parents[1] / "tools" / "media_resolver_intake.py"
spec = importlib.util.spec_from_file_location("media_resolver_intake", S)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class IntakeTests(unittest.TestCase):
    def test_extract_and_hold(self):
        x = module.prepare({"result":{"output_true":True,"transcript":"Try https://github.com/example/tracker"}},"abc-123")
        self.assertEqual(x["candidate_repository_urls"],["https://github.com/example/tracker"])
        self.assertEqual(x["stage"],"HOLD")
        self.assertFalse(x["installed"])
        self.assertFalse(x["approved"])
        self.assertTrue(x["media_analysis_complete"])
    def test_missing_proof_is_not_complete(self):
        x=module.prepare({"transcript":"example"},"z1")
        self.assertFalse(x["media_analysis_complete"])
    def test_blocks_nonlocal(self):
        for host in ("https://127.0.0.1:9001","http://example.com:9001","http://localhost:9001/evil"):
            with self.assertRaises(ValueError):
                module.local_url(host,"abc")
    def test_only_safe_job_ids(self):
        with self.assertRaises(ValueError):
            module.prepare({},"../bad")
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"input.json";p.write_text('{"output_true":true}')
            args=["--job-id","test","--from-json",str(p),"--out",str(Path(d)/"out")]
            self.assertEqual(module.main(args),0)
            self.assertEqual(module.main(args),2)

if __name__=="__main__":
    unittest.main()
