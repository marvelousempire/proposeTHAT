"""Staged source coverage, not empirical or native receiving proof."""
import hashlib
import json
from pathlib import Path
import unittest
import shutil
import tempfile
from tools.check_oh_negative_preparation import PreparationError, check_packet

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'intakes'/'jetson-thor-20261202'
def read(path):
    return json.loads(path.read_text())
def stable(value):
    return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode('utf-8')

class ThorDepth(unittest.TestCase):
    def test_shared_packet_and_hold(self):
        p=read(BASE/'deep-research'/'review-packet.json')
        r=read(BASE/'deep-research'/'structural-receipt.json')
        digest=hashlib.sha256(stable(p['evidence'])).hexdigest()
        self.assertEqual(digest,p['council']['digest'])
        self.assertEqual(digest,r['digest'])
        self.assertEqual(p['council']['status'],'partial')
        self.assertEqual(p['council']['receipts'],{'research':None,'two':None,'cards':None})
        self.assertEqual(len(p['evidence']['depth']['claims']),20)
        self.assertEqual(len(p['evidence']['depth']['calculations']),18)
        self.assertEqual(len(p['council']['gaps']),10)
        self.assertEqual(len(p['council']['cards']),9)
        self.assertTrue(all(c['digest']==digest and c['status']=='proposed' for c in p['council']['cards']))
        claim_ids={c['id'] for c in p['evidence']['depth']['claims']}
        self.assertTrue(all(set(c['claimIds'])<=claim_ids for c in p['council']['cards']))
        self.assertTrue(all(not t['ownerReady'] for t in p['work']['tasks']))
        self.assertEqual(r['combinedErrors'],[])
        self.assertTrue(r['negativeCases']['falseCompletionRefused'])
        self.assertTrue(r['negativeCases']['changedEvidenceRefused'])

    def test_anatomy_covers_every_recommendation(self):
        src=BASE/'oh-negative'
        p=read(src/'preparation.json')
        node=read(src/'node.json')
        recs=read(BASE/'recommendations.json')['recommendations']
        ids=[r['id'] for r in recs]
        self.assertEqual(ids,[f'jetson-thor-r{i:02}' for i in range(1,36)])
        self.assertEqual(p['composition']['counts'],{'slice_definitions':15,'slice_references':15,'mounted_instances':0,'verified_executions':0})
        self.assertEqual([len(page['cards']) for page in p['composition']['pages']],[5,5,5])
        self.assertEqual(len(p['capability_reviews']),7)
        self.assertEqual(sum(len(g['source_slices']) for g in p['capability_reviews']),24)
        self.assertEqual(check_packet(src), {'id':'jetson-thor','slices':15,'references':15,'recommendations':35,'capability_groups':7,'donor_slices':24})
        self.assertEqual(len(p['my_world_reviews']),18)
        self.assertEqual(p['receiving']['oh_negative'],'unverified')
        self.assertFalse(p['receiving']['installed'])
        self.assertEqual(len(node['children']),15)
        self.assertEqual({x['folder'] for x in node['children']},{x['folder'] for x in p['slices']})
        self.assertEqual({x['id'] for x in p['slices']},{s for page in p['composition']['pages'] for c in page['cards'] for s in c['slices']})
        seen=[]
        targets=set()
        for item in p['slices']:
            d=src/item['folder']
            self.assertEqual({x.name for x in d.iterdir()},{'node.json','slice.json','README.md','Makefile','build.be.md'})
            child=read(d/'node.json')
            part=read(d/'slice.json')
            self.assertEqual(child['id'],item['id'])
            self.assertEqual(part['id'],item['id'])
            self.assertEqual(child['source'],'slice.json')
            self.assertEqual(part['recommendation_ids'],item['recommendation_ids'])
            self.assertFalse(part['runtime_verified'])
            self.assertIsNone(part['particular_frequency']['coordinates'])
            self.assertEqual(child['children'],[])
            for target in child['targets']:
                self.assertTrue(target.startswith('cartridge/jetson-thor/'))
                self.assertNotIn(target,targets)
                targets.add(target)
            seen+=part['recommendation_ids']
        self.assertEqual(sorted(seen),sorted(ids))

    def test_multipage_and_merged_candidate_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            target=Path(tmp)/'intake'
            shutil.copytree(BASE,target)
            path=target/'oh-negative'/'preparation.json'
            original=path.read_text()
            for transform, reason in (
                (lambda v: v['composition']['pages'][1]['cards'].pop(), 'five cue cards'),
                (lambda v: v['composition']['pages'][1].update(id=v['composition']['pages'][0]['id']), 'distinct identities'),
                (lambda v: v['candidate_reviews'][0].update(merge_revision='0'*40), 'exact reviewed pins'),
            ):
                value=json.loads(original)
                transform(value)
                path.write_text(json.dumps(value))
                with self.assertRaisesRegex(PreparationError,reason):
                    check_packet(target/'oh-negative')

    def test_actual_arithmetic_receipt_scope(self):
        q=BASE/'qualification'
        self.assertEqual(hashlib.sha256((q/'budget.go').read_bytes()).hexdigest(),'c3bc9abbbec3e5fc133655d9782cef59e2d2b84f7c0440297b71a40aadeb202f')
        self.assertEqual(hashlib.sha256((q/'budget-receipt.json').read_bytes()).hexdigest(),'6accd699fdd5fe6bfce4e0a3aeba594a1b8e5ee92315028deae14b846116cdd5')
        r=read(q/'budget-receipt.json')
        self.assertEqual(len(r['checks']),12)
        self.assertTrue(all(r['checks'].values()))
        self.assertFalse(r['bgra_5gbe']['fits_ideal_link'])
        self.assertTrue(r['nv12_5gbe']['fits_ideal_link'])
        self.assertIn('calculation-only',r['scope'])

if __name__=='__main__':
    unittest.main()
