"""Refuse unsafe outputs and changed or fictional audition evidence."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[1] / 'experiments/lemo-opuscar/scripts/audition.py'
spec = importlib.util.spec_from_file_location('audition', SOURCE)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class AuditionGuards(unittest.TestCase):
    def test_refuses_outside_relative_existing_and_symlink_outputs(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(mod, 'PRIVATE', Path(folder)):
            root = Path(folder)
            self.assertEqual(mod.target(root / 'new'), root / 'new')
            for bad in ['relative', root.parent / 'outside', root]:
                with self.assertRaises(ValueError):
                    mod.target(bad)
            (root / 'link').symlink_to(root / 'not-created')
            with self.assertRaises(ValueError):
                mod.target(root / 'link')

    def test_profile_denies_network_and_private_reads_with_scoped_output(self):
        p = mod.profile(Path('/tmp/owned-output'))
        self.assertIn('(deny network*)', p)
        self.assertIn('(deny file-read* (subpath ' + json.dumps(str(Path.home())) + '))', p)
        self.assertIn('(deny file-write*)', p)
        self.assertIn('(subpath "/tmp/owned-output")', p)

    def test_missing_fictional_receipt_refuses(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            with self.assertRaises(FileNotFoundError):
                mod.verify(root)
            (root / 'receipt.json').write_text(json.dumps({'child': 'lemo-opuscar-r04'}))
            with self.assertRaisesRegex(ValueError, 'owner'):
                mod.verify(root)

    def fixture(self, root):
        artifacts = []
        for index in range(7):
            p = root / ('artifact-' + str(index))
            p.write_text('synthetic unit test artifact')
            artifacts.append({'name': p.name, 'bytes': p.stat().st_size, 'sha256': mod.digest(p)})
        receipt = {'child': 'lemo-opuscar-r04', 'owner_source_sha256': mod.OWNER_HASH,
                   'sandbox': {'private_read_denied': True, 'network_denied': True}, 'artifacts': artifacts}
        (root / 'receipt.json').write_text(json.dumps(receipt))
        return receipt

    def test_changed_missing_and_symlink_artifact_refuse(self):
        for change in ['changed', 'missing', 'symlink']:
            with self.subTest(change=change), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                self.fixture(root)
                p = root / 'artifact-0'
                if change == 'changed':
                    p.write_text('different')
                else:
                    p.unlink()
                    if change == 'symlink':
                        p.symlink_to(root / 'artifact-1')
                with self.assertRaises(ValueError):
                    mod.verify(root)

    def test_artifact_escape_and_false_denial_refuse(self):
        for change in ['escape', 'denial']:
            with tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                r = self.fixture(root)
                if change == 'escape':
                    r['artifacts'][0]['name'] = '../outside'
                else:
                    r['sandbox']['network_denied'] = False
                (root / 'receipt.json').write_text(json.dumps(r))
                with self.assertRaises(ValueError):
                    mod.verify(root)


if __name__ == '__main__':
    unittest.main()
