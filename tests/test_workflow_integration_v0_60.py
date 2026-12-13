import sys,unittest
from itertools import product
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import workflow_integration_v0_60 as m

class WorkflowIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,cls.totals=m.census();cls.s=m.State(4,9,11,(0,4,-2,4,12))
    def pick(self,order,edits,contract,profile):
        return Counter(next(r for r in self.totals if (r['order'],r['edits'],r['contract'],r['profile'])==(order,edits,contract,profile)))
    def test_census(self):self.assertEqual((len(list(m.seeds())),len(self.rows),sum(r['tasks'] for r in self.rows)),(96,10752,172032))
    def test_seed_contract(self):
        self.assertTrue(any(min(s.ds)<0 and len(set(s.ds))<len(s.ds) for s in m.seeds()))
    def test_codec_pair(self):
        for a,b in product(set(m.FIXED.values()),repeat=2):
            c=Counter();x=m.convert(m.encode(self.s,a,Counter()),b,c)
            self.assertEqual(x,m.encode(self.s,b,Counter()))
            if a==b:self.assertEqual(m.arithmetic(c),0)
    def test_steps(self):
        for code,op in product(set(m.FIXED.values()),set(m.OPS.values())):
            x=m.step(m.encode(self.s,code,Counter()),op,Counter())
            self.assertEqual(m.decode(x,Counter()),m.oracle_step(self.s,op))
    def test_modal_home(self):
        s=self.s
        for _ in range(7):s=m.oracle_step(s,'rehome');self.assertIn(s.h,m.k.LAND)
        self.assertEqual(s,self.s)
    def test_relay_no_within(self):self.assertTrue(all(not r.get('within_arithmetic',0) for r in self.rows if not r['edits']))
    def test_relay_boundary(self):
        r=self.pick('interleaved',False,'local','forced');self.assertEqual((r['arithmetic_total'],r['between_arithmetic'],r['resident_switches']),(8704,8608,1536))
    def test_order_effect(self):
        a=self.pick('blocked',False,'local','forced');b=self.pick('interleaved',False,'local','forced');self.assertLess(a['arithmetic_total'],b['arithmetic_total'])
        self.assertEqual(a['tasks'],b['tasks'])
    def test_equal_edits(self):
        for order in ('blocked','interleaved','reverse'):
            s=self.s
            for t in m.ORDERS[order]:s=m.oracle_step(s,m.OPS[t])
            self.assertEqual(s,m.State(self.s.a+2,m.k.LAND[(m.k.LAND.index(self.s.h)+4)%7],self.s.p+4,self.s.ds[:-1]+(self.s.ds[-1]+4,)))
    def test_cache_relay(self):
        vals=[self.pick('interleaved',False,'local',p)['arithmetic_total'] for p in ('forced','cached','component_cached')]
        self.assertEqual(vals,[8704,2272,1184])
    def test_cache_invalidation(self):
        x=self.pick('interleaved',True,'local','cached');y=self.pick('interleaved',True,'local','component_cached');self.assertEqual(x['cache_hits'],0);self.assertGreater(y['cache_hits'],0);self.assertGreater(x['arithmetic_total'],y['arithmetic_total'])
    def test_native_tie(self):
        for o,e,c in product(m.ORDERS,(False,True),m.CONTRACTS):self.assertEqual({k:v for k,v in self.pick(o,e,c,'native').items() if k!='profile'},{k:v for k,v in self.pick(o,e,c,'retained_conventional').items() if k!='profile'})
    def test_native_zero(self):
        for o,e in product(m.ORDERS,(False,True)):
            x=self.pick(o,e,'local','native');self.assertEqual((x['arithmetic_total'],x['resident_switches']),(0,0))
    def test_required_contract(self):
        self.assertTrue(all(r.get('required_outputs',0)==(16 if r['contract']=='required_views' else 0) for r in self.rows))
        self.assertGreater(self.pick('interleaved',False,'required_views','native')['arithmetic_total'],0)
    def test_required_counterexample(self):
        self.assertLess(self.pick('blocked',False,'required_views','forced')['arithmetic_total'],self.pick('blocked',False,'required_views','native')['arithmetic_total'])
        self.assertLess(self.pick('interleaved',True,'required_views','native_component_cached')['arithmetic_total'],self.pick('interleaved',True,'required_views','native')['arithmetic_total'])
    def test_dp_exhaustive(self):
        order=('chords','roman','nashville','solfege','figures')
        for edits,contract in product((False,True),m.CONTRACTS):
            path,cost,_=m.optimal_path(self.s,order,edits,contract)
            self.assertEqual(cost,min(m.schedule_cost(self.s,order,edits,p,contract) for p in product(*(m.MENUS[t] for t in order))))
    def test_dp_never_worse(self):
        for o,e,c in product(m.ORDERS,(False,True),m.CONTRACTS):self.assertLessEqual(self.pick(o,e,c,'optimized_menu')['arithmetic_total'],self.pick(o,e,c,'forced')['arithmetic_total'])
    def test_ledger(self):
        for r in self.rows:self.assertEqual(r['arithmetic_total'],sum(r.get(x+'_arithmetic',0) for x in ('entry','between','within','output','exit')))
    def test_domain_coverage(self):
        self.assertTrue(all(m.MENUS.values()));self.assertEqual(m.integration_inventory()['menu_intersection'],[])
    def test_projection_collision(self):
        a=(0,4,7);b=(0,4,7,12)
        self.assertNotEqual(a,b);self.assertEqual(set(x%12 for x in a),set(x%12 for x in b))
if __name__=='__main__':unittest.main()
