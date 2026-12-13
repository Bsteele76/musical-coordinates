import unittest
from fractions import Fraction as F
from benchmark.network_compatibility_v0_70 import Bridge, POLICIES, access, channel, threshold, evaluate, census, summary
from benchmark.migration_economics_v0_69 import Initial, Period, evaluate as migration_evaluate

class NetworkCompatibilityTests(unittest.TestCase):
    def test_access_endpoints(self):
        for p in (F(0), F(1,4), F(1)):
            self.assertEqual(access(p,1),1); self.assertEqual(access(p,0),p)
    def test_access_gap(self):
        self.assertEqual(1-access(F(1,4),F(3,4)),F(3,16))
    def test_invalid_bridge(self):
        for q,c in ((-1,0),(2,0),(1,-1)):
            with self.assertRaises(ValueError): Bridge(F(q),F(c))
    def test_invalid_share(self):
        with self.assertRaises(ValueError): access(F(5,4),0)
    def test_perfect_access_costs(self):
        b=Bridge(F(1),F(3)); x=channel(F(0),6,b,b)
        self.assertEqual(x['adopt_access'],1); self.assertEqual(x['adopt_loss'],0); self.assertEqual(x['adopt_spend'],3)
    def test_partial_cost_vs_quality(self):
        self.assertEqual(Bridge(F(3,4),1).burden(6),F(5,2))
        self.assertGreater(Bridge(F(1),3).burden(6),F(5,2))
    def test_direction_matters(self):
        a,s=Bridge(F(1),1),Bridge(F(0),0)
        x=channel(F(1,2),6,a,s)
        self.assertEqual(x['adopt_total'],F(1,2));self.assertEqual(x['stay_total'],3)
    def test_independent_resource_share(self):
        b=POLICIES[0]
        x=evaluate(0,1,b,4,60,60,upkeep=1); y=evaluate(1,0,b,4,60,60,upkeep=1)
        self.assertEqual(x['network_penalty'],2); self.assertEqual(y['network_penalty'],-2)
    def test_threshold_exact(self):
        b=POLICIES[0]; x=evaluate(F(2,5),F(2,5),b,4,60,60,upkeep=1)
        self.assertEqual(x['tied_threshold'],F(2,5)); self.assertEqual(x['net'],0)
    def test_threshold_outside(self):
        self.assertEqual(threshold(10,10,40,0,1)[0],'all')
        self.assertEqual(threshold(10,10,0,0,30)[0],'none')
    def test_zero_slope(self):
        self.assertEqual(threshold(0,0,2,1,1),('all',F(0)))
        self.assertEqual(threshold(0,0,1,1,1),('none',None))
    def test_free_bridge_share_invariance(self):
        for p,z in ((0,0),(0,1),(1,0),(1,1)):
            self.assertEqual(evaluate(p,z,POLICIES[-1],4,60,60,upkeep=1)['net'],120)
    def test_no_share_can_win(self):
        self.assertEqual(evaluate(0,0,POLICIES[3],4,60,60,upkeep=1)['net'],75)
        self.assertLess(evaluate(0,0,POLICIES[0],4,60,60,upkeep=1)['net'],0)
    def test_discounting_positive_flow(self):
        a=evaluate(0,0,POLICIES[3],4,60,60,upkeep=1)
        b=evaluate(0,0,POLICIES[3],4,60,60,F(1,100),upkeep=1)
        self.assertLess(b['net'],a['net'])
    def test_invalid_economic_inputs(self):
        for m,n,r in ((-1,12,0),(1,0,0),(1,12,-1)):
            with self.assertRaises(ValueError): evaluate(0,0,POLICIES[0],4,m,n,r)
    def test_v69_ledger_equivalence(self):
        for b in POLICIES:
            x=evaluate(F(1,4),F(1,2),b,4,60,12,F(1,100),upkeep=1)
            s=Period(other=F(4),compatibility=x['stay_spend']+x['stay_loss'],common=F(20))
            a=Period(compatibility=x['adopt_spend']+x['adopt_loss'],maintenance=F(1),common=F(20))
            y=migration_evaluate(Initial(),Initial(learning=F(60)),[s]*12,[a]*12,F(1,100))
            self.assertEqual(x['net'],y['net'])
    def test_census_counts_and_classification(self):
        rows=census(); self.assertEqual(len(rows),2160)
        self.assertEqual(len({tuple(x[k] for k in ('p','z','policy','gain','migration','horizon','rate')) for x in rows}),2160)
        for x in rows:
            self.assertEqual(x['net'],x['stay_pv']-x['adopt_pv'])
            self.assertEqual(x['outcome'],'adopt' if x['net']>0 else 'stay' if x['net']<0 else 'tie')
        self.assertEqual(sum(x['zero_share_scenarios'] for x in summary(rows)),144)
    def test_monotonicity_fixed_other_parameters(self):
        for b in POLICIES:
            vals=[evaluate(F(i,4),F(1,2),b,4,60,12)['net'] for i in range(5)]
            self.assertEqual(vals,sorted(vals))

if __name__=='__main__': unittest.main()
