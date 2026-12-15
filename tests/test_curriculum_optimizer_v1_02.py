import json,sys,unittest
from pathlib import Path
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'benchmark'))
from curriculum_optimizer_v1_02 import verify,evaluate
class CurriculumOptimizer(unittest.TestCase):
    def setUp(self):
        self.d=json.loads((ROOT/'docs/research/v101/curriculum.json').read_text());self.r=json.loads((ROOT/'results/curriculum_optimizer_v1_02.json').read_text())
    def test_saved_schedules(self):
        self.assertEqual(verify(self.d,self.r),76);self.assertEqual(len(self.r['redundant_edges']),15)
    def test_complete_factorial(self):
        self.assertEqual({(c['profile'],c['settings']['scenario'],c['settings']['guard']) for c in self.r['cases']},{(p,s,g) for p in ('balanced','foundation','performance') for s in ('equal','ear','symbolic') for g in (True,False)});self.assertEqual(len(self.r['cases']),18)
        self.assertEqual(self.r['review']['best']['total'],59)
    def test_invalid_order(self):
        c=self.r['cases'][0];self.assertRaises(AssertionError,evaluate,self.d,c['best']['order'][::-1],c['settings'])
    def test_routes(self):
        self.assertIn('research/v102/',Page(ROOT/'docs/index.html').refs);self.assertIn('v102/',Page(ROOT/'docs/research/index.html').refs)
        r=audit();self.assertGreaterEqual(r['html_pages'],62)
        for k in ('missing','bad_fragments','duplicate_ids'):self.assertEqual(r[k],[])
