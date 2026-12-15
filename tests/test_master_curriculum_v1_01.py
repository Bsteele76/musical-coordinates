import json,sys,unittest
from pathlib import Path
from graphlib import CycleError
from test_release_audit_v0_99 import audit,Page
ROOT=Path(__file__).resolve().parents[1]; PUB=ROOT/'docs/research/v101'
sys.path.insert(0,str(ROOT/'benchmark'))
from master_curriculum_v1_01 import report,COSTS
class Curriculum(unittest.TestCase):
    def setUp(self):self.d=json.loads((PUB/'curriculum.json').read_text())
    def test_graph_and_report(self):
        r=report(self.d);self.assertEqual((r['nodes'],r['edges'],r['tracks'],r['milestones']),(50,95,9,12));self.assertEqual(r,json.loads((ROOT/'results/master_curriculum_v1_01.json').read_text()))
    def test_cycle_rejected(self):
        self.d['nodes'][0]['requires']=['beatgroups'];self.assertRaises(CycleError,report,self.d)
    def test_equal_cost_and_tradeoff(self):
        r=report(self.d)
        for s,policies in r['cases'].items():
            self.assertEqual(len({v['total'] for v in policies.values()}),1)
            for v in policies.values():
                pos={n:i for i,n in enumerate(v['order'])};self.assertEqual(len(pos),50)
                for n in self.d['nodes']:
                    self.assertTrue(all(pos[p]<pos[n['id']] for p in n['requires']))
            self.assertLess(policies['task']['ready']['steady_phrase'],policies['foundation']['ready']['steady_phrase']);self.assertLess(policies['foundation']['ready']['map'],policies['task']['ready']['map'])
    def test_data_and_routes(self):
        self.assertEqual(json.loads((PUB/'data.js').read_text().removeprefix('globalThis.MCMasterData = ').strip().removesuffix(';')),self.d)
        self.assertIn('research/v101/',Page(ROOT/'docs/index.html').refs);self.assertIn('v101/',Page(ROOT/'docs/research/index.html').refs)
        r=audit();self.assertGreaterEqual(r['html_pages'],60)
        for k in ['missing','bad_fragments','duplicate_ids']:self.assertEqual(r[k],[])
if __name__=='__main__':unittest.main()
