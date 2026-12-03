"""Audit the staged Thor intake explicitly; generated inventory omits it."""
import json
from pathlib import Path
import unittest
from engine.validate_research import audit

ROOT = Path(__file__).resolve().parents[1]
INTAKE = ROOT / 'intakes' / 'jetson-thor-20261202'


class JetsonThorIntake(unittest.TestCase):
    def test_staged_record_uses_canonical_auditor(self):
        record = json.loads((INTAKE / 'research-record.v2.json').read_text())
        self.assertEqual(audit(record), [])
        self.assertEqual(record['decision']['state'], 'hold')
        self.assertFalse(record['performance']['comparison_valid'])
        self.assertFalse(record['presentation']['receiver_verified'])

    def test_recommendations_and_review(self):
        recommendations = json.loads((INTAKE / 'recommendations.json').read_text())
        ids = [r['id'] for r in recommendations['recommendations']]
        self.assertEqual(ids, [f'jetson-thor-r{i:02}' for i in range(1, 16)])
        review = json.loads((INTAKE / 'qualification' / 'oh-negative-capability-review.json').read_text())
        rows = review['cinematic_declarations']
        self.assertEqual(len(rows), 24)
        self.assertEqual(len({r['id'] for r in rows}), 24)
        self.assertEqual(len({r['group'] for r in rows}), 7)
        self.assertEqual(len(review['my_world_features']), 18)
        self.assertEqual(review['partitions'], ['identity', 'appearance', 'layout', 'behavior', 'function', 'distribution'])
        self.assertTrue(all(r['runtime'] == 'unverified' for r in rows))
        self.assertEqual(review['canonical_state'], 'unverified')
