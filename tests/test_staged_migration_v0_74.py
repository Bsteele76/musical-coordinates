import sys,unittest
from pathlib import Path
from fractions import Fraction as F
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import staged_migration_v0_74 as v
class StagedMigrationTests(unittest.TestCase):
    def test_switch_cost(self):
        s=v.Scenario();self.assertEqual(v.switch_cost(s,0,3),8);self.assertEqual(v.switch_cost(s,3,0),2);self.assertEqual(v.switch_cost(s,1,2),5)
    def test_bundle(self):
        s=v.Scenario(cost='bundle');self.assertEqual(v.switch_cost(s,0,3),6);self.assertEqual(v.switch_cost(s,0,1)+v.switch_cost(s,1,3),10)
    def test_nonnegative_switch(self):
        for c,a,b in product(v.COSTS,v.STATES,v.STATES):self.assertGreaterEqual(v.switch_cost(v.Scenario(cost=c),a,b),0)
    def test_invalid(self):
        for kw in ({'horizon':0},{'rate':F(-1,10)},{'hybrid':-1},{'cost':'x'},{'budget':-1}):
            with self.assertRaises(ValueError):v.Scenario(**kw)
    def test_stay(self):
        self.assertEqual(v.optimal(v.Scenario(),'stay'),(F(0),(0,0,0,0)))
    def test_budget_split(self):
        s=v.Scenario(hybrid=0,budget=5);self.assertIsNone(v.optimal(s,'immediate'));self.assertEqual(v.optimal(s,'monotone'),(F(10),(1,3,3,3)))
    def test_partial_only(self):
        s=v.Scenario(cost='ordinal_expensive',hybrid=0,budget=5);self.assertEqual(v.optimal(s,'reversible'),(F(6),(2,2,2,2)))
    def test_deferral(self):
        s=v.Scenario(pattern='improving');self.assertEqual(v.optimal(s,'immediate')[0],0);self.assertEqual(v.optimal(s,'deferred'),(F(6),(0,0,3,3)))
    def test_reversal(self):
        s=v.Scenario(pattern='worsening',synergy=4,horizon=6);self.assertEqual(v.optimal(s,'reversible'),(F(23),(3,3,3,0,0,0)));self.assertEqual(v.optimal(s,'monotone')[0],10)
    def test_forced_staging_loses(self):
        s=v.Scenario(cost='bundle',hybrid=0);self.assertEqual(v.optimal(s,'immediate')[0],14);self.assertEqual(v.optimal(s,'single_step')[0],8)
    def test_hybrid_penalty(self):
        a=v.Scenario(hybrid=0);b=v.Scenario(hybrid=7)
        self.assertEqual(v.ledger(a,(1,3,3,3))['net']-v.ledger(b,(1,3,3,3))['net'],7)
    def test_discount_timing(self):
        s=v.Scenario(horizon=1,rate=F(1,10),hybrid=0)
        self.assertEqual(v.ledger(s,(1,))['net'],F(30,11)-4)
    def test_reentry_pays_again(self):
        s=v.Scenario(hybrid=0);self.assertEqual(v.ledger(s,(1,0,1,0))['setup'],10)
    def test_matrix_independent_ledger(self):
        for s in (v.Scenario(),v.Scenario(rate=F(1,10),pattern='worsening',synergy=4,cost='bundle')):
            w,k=v.matrix(s)
            for path in product(v.STATES,repeat=s.horizon):
                self.assertEqual(F(sum(w[t][a][b] for t,(a,b) in enumerate(zip((0,)+path,path))),k),v.ledger(s,path)['net'])
    def test_independent_path_search(self):
        for s in (v.Scenario(),v.Scenario(pattern='improving',rate=F(1,10),horizon=6),v.Scenario(pattern='worsening',synergy=4,horizon=6),v.Scenario(cost='bundle',hybrid=7,budget=5),v.Scenario(cost='ordinal_expensive',budget=5,hybrid=0)):
            ex=v.exhaustive(s)
            for p in v.POLICIES:
                ans=v.optimal(s,p);self.assertEqual(ans,ex[p])
                if ans is not None:self.assertEqual(ans[0],v.ledger(s,ans[1])['net'])
    def test_grid_size(self):
        cases=list(v.scenarios());self.assertEqual(len(cases),432);self.assertEqual(sum(4**s.horizon for s in cases),940032)
    def test_budget_zero(self):
        s=v.Scenario(budget=0);self.assertEqual(v.optimal(s,'reversible'),(F(0),(0,0,0,0)))
    def test_policy_inclusion(self):
        s=v.Scenario(budget=5)
        for a,b in product(v.STATES,v.STATES):
            if v.allowed(s,'deferred',0,a,b):self.assertTrue(v.allowed(s,'monotone',0,a,b))
            if v.allowed(s,'monotone',0,a,b):self.assertTrue(v.allowed(s,'reversible',0,a,b))
    def test_tie_break(self):
        self.assertEqual(v.best([(1,(2,)),(1,(1,)),(0,(0,))]),(1,(1,)))
if __name__=='__main__':unittest.main()
