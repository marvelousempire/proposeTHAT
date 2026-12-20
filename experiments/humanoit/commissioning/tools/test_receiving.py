import unittest,tempfile,pathlib,json,hashlib,sys,copy
import render_local
ROOT=pathlib.Path(__file__).resolve().parents[1]
class Gate(unittest.TestCase):
    def test_example_refuses(self):
        with self.assertRaises(AssertionError): render_local.validate(json.loads((ROOT/'contracts/asset-passport.example.json').read_text()))
    def test_source_guard_cases(self):
        # Isolated bytes to exercise refusal only, not a model, no Blender invoked.
        with tempfile.TemporaryDirectory() as t:
            f=pathlib.Path(t)/'fixture.glb';f.write_bytes(b'negative-test-only')
            p={'schema':'avery.real-human.source/v1','asset':str(f),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'provenance':'consented_scan','owner_authorized':True,'source_rights':'fixture only','measured_height_m':1.7}
            for k,v in [('owner_authorized',False),('provenance','generated_portrait'),('source_rights',''),('measured_height_m',None),('measured_height_m',float('nan')),('sha256','0'*64),('asset','relative.glb'),('schema','other')]:
                with self.subTest(k=k,v=v):
                    q=copy.deepcopy(p);q[k]=v
                    with self.assertRaises(AssertionError):render_local.validate(q)
    def test_all_routes_held(self):
        r=json.loads((ROOT/'contracts/engine-routes.json').read_text())
        self.assertEqual(r['state'],'HOLD')
        self.assertTrue(all(x['state'] in ('candidate_only','source_receiver_only_uncommissioned','pending') for x in r['routes']))
    def test_order_matches_exact_blueprint(self):
        r=next((ROOT/'evidence/foundry-run/runs/creations').iterdir())
        self.assertEqual((r/'Blueprint.json').read_bytes(),(ROOT/'contracts/Blueprint.json').read_bytes())
        order=json.loads(next((r/'Orders').glob('*/order.json')).read_text())
        self.assertFalse(order['may_execute']);self.assertEqual(len(order['steps']),5)
        self.assertEqual(json.loads((r/'Failure.json').read_text())['state'],'HOLD')
if __name__=='__main__':unittest.main(verbosity=2)
