import unittest, tempfile, pathlib, json
from tools.experiment_runtime import commands, digest_tree, validate, sha, Hold
class Runtime(unittest.TestCase):
    def test_provider_commands(self):
        for provider in ('apple','docker'):
            c=commands(provider,'name','image','base','context',['echo','OK'],1,256)
            self.assertIn('none',c['start']); self.assertIn('--read-only',c['start']); self.assertNotIn('-p',c['start']); self.assertNotIn('-v',c['start']); self.assertEqual(c['remove'][-1],'name')
    def test_approval_bound_to_context(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d); (p/'Dockerfile').write_text('FROM base')
            plan={'schema':'proposethat.runtime/v1','id':'test-app','revision':'a'*40,'base_image':'python@sha256:'+'b'*64,'cpu':1,'memory_mb':256,'smoke':['echo','OK'],'network':'none','expected_stdout':'OK'}
            a={'plan_sha256':sha(json.dumps(plan,sort_keys=True).encode()),'context_sha256':digest_tree(p),'provider':'docker',**{k:'example' for k in ('owner','sandbox_receipt','source_audit_receipt','offline_build_receipt','provider_version')}}
            validate(plan,a,p); (p/'Dockerfile').write_text('changed')
            with self.assertRaises(Hold): validate(plan,a,p)
    def test_unqualified_plan(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(Hold): validate({"schema":"proposethat.runtime/v1","id":"test-app","revision":"a"*40,"base_image":None},{},pathlib.Path(d))
    def test_reject_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d); (p/'link').symlink_to('/etc/passwd')
            with self.assertRaises(Hold): digest_tree(p)
if __name__=='__main__': unittest.main()
