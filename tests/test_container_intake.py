import unittest, tempfile, pathlib, json
from tools.container_intake import create
class Intake(unittest.TestCase):
    def test_dry_run_and_preserve(self):
        with tempfile.TemporaryDirectory() as d:
            root=pathlib.Path(d); folder=root/'experiments'/'test-app'; folder.mkdir(parents=True)
            (folder/'manifest.json').write_text(json.dumps({'id':'test-app','upstream':{'revision':'a'*40}}))
            self.assertEqual(create(root,'test-app')['plan.json'],'would-create'); self.assertFalse((folder/'container').exists())
            self.assertEqual(create(root,'test-app',True)['runtime.json'],'created')
            p=folder/'container'/'runtime.json'; before=p.read_bytes()
            self.assertEqual(create(root,'test-app',True)['runtime.json'],'preserved'); self.assertEqual(p.read_bytes(),before)
    def test_invalid_slug(self):
        with self.assertRaises(ValueError): create(pathlib.Path('.'),'../bad')
if __name__=='__main__': unittest.main()
