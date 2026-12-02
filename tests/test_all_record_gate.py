"""Regression: a non-reference packet cannot escape the actual Make gate."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


class EveryRecordGate(unittest.TestCase):
    def test_make_check_refuses_nonreference_invalid_claim(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / 'source'
            shutil.copytree(root, copy, ignore=shutil.ignore_patterns('.git', '__pycache__', 'build', 'target'))
            path = copy / 'records/lemo-opuscar.v2.json'
            record = json.loads(path.read_text())
            record['ecosystem']['existing_capabilities'] = ['invalid untyped claim']
            path.write_text(json.dumps(record))
            run = subprocess.run(['make', 'check'], cwd=copy, text=True,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
            self.assertNotEqual(run.returncode, 0, run.stdout)
            self.assertIn('existing_capabilities[0]: expected object', run.stdout)


if __name__ == '__main__':
    unittest.main()
