import sys, unittest
from pathlib import Path
from fractions import Fraction as F
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import cohort_economics_v0_71 as v

class CohortTests(unittest.TestCase):
    def a(self,cohort='beginner',contract='local',grain='fine',transfer='semantic',comparison='matched_preselected',weight='equal'):
        return v.acquisition(comparison,contract,grain,v.COHORTS[cohort],transfer,weight)
    def test_beginner(self):
        a=self.a();self.assertEqual((a['stay_cost'],a['adopt_cost']),(33,30));self.assertFalse(a['prior'])
    def test_external_beginner(self):
        a=self.a(contract='external');self.assertEqual((a['stay_cost'],a['adopt_cost']),(33,31))
    def test_coarse_external_tie(self):
        a=self.a(contract='external',grain='coarse');self.assertEqual((a['stay_cost'],a['adopt_cost']),(30,30))
    def test_experienced_transfer(self):
        a=self.a('experienced');self.assertEqual((a['stay_cost'],a['adopt_cost']),(0,0));self.assertEqual(len(a['adopt_reused']),30)
    def test_conservative_transfer(self):
        a=self.a('experienced',transfer='domain_only');self.assertEqual((a['stay_cost'],a['adopt_cost']),(0,13))
    def test_partial_prior(self):
        self.assertEqual((self.a('melody')['stay_cost'],self.a('melody')['adopt_cost']),(21,21))
    def test_domain_equal(self):
        a=self.a();self.assertEqual(len([r for r in a['adopt'] if r.startswith('domain:')]),17)
        self.assertEqual({r for r in a['adopt'] if r.startswith('domain:')},{r for r in a['stay'] if r.startswith('domain:')})
    def test_routes_not_equated(self):
        a=self.a('experienced','external',comparison='shared_routing');self.assertEqual(a['adopt_cost'],6)
        self.assertFalse({r for r in a['adopt_reused'] if r.startswith('route:')})
    def test_equivalent(self):
        for c,g,t,h in product(v.curriculum.CONTRACTS,('fine','coarse'),v.TRANSFERS,v.COHORTS):
            a=self.a(h,c,g,t,'equivalent_foundation');self.assertEqual(a['stay_cost'],a['adopt_cost'])
    def test_cost_partition(self):
        for c,g,t,h,w in product(v.curriculum.CONTRACTS,('fine','coarse'),v.TRANSFERS,v.COHORTS,v.WEIGHTS):
            a=self.a(h,c,g,t,weight=w);self.assertEqual(a['stay_new']|a['stay_reused'],a['stay']);self.assertFalse(a['adopt_new']&a['adopt_reused']);self.assertEqual(a['adopt_new']|a['adopt_reused'],a['adopt'])
    def test_negative_initial_delta(self):
        z=v.evaluate(self.a(),0,12,0,0);self.assertEqual(z['initial_delta'],-3);self.assertEqual(z['net'],3)
    def test_sunk_history_not_charged(self):
        z=v.evaluate(self.a('experienced'),4,60,0,0);self.assertEqual(z['net'],-4)
    def test_compatibility_can_reverse(self):
        self.assertLess(v.evaluate(self.a(),0,12,0,2)['net'],0)
    def test_exact_threshold(self):
        a=self.a('experienced',transfer='domain_only');z=v.evaluate(a,4,60,1,0,F(1,100));self.assertEqual(z['required_net_flow']*v.annuity(F(1,100),60),17)
    def test_full_ledger_crosscheck(self):
        for h,t,r in product(v.COHORTS,v.TRANSFERS,(F(0),F(1,100))):
            a=self.a(h,transfer=t);z=v.evaluate(a,4,12,3,2,r)
            m=v.migration.evaluate(v.migration.Initial(learning=a['stay_cost']),v.migration.Initial(learning=a['adopt_cost'],setup=4),[v.migration.Period(other=3)]*12,[v.migration.Period(compatibility=2)]*12,rate=r)
            self.assertEqual(z['net'],m['net'])
    def test_invalid_horizon(self):
        with self.assertRaises(ValueError):v.evaluate(self.a(),0,0,0,0)
    def test_monotone_prior(self):
        for p,c,g,t in product(v.PROFILES,v.curriculum.CONTRACTS,('fine','coarse'),v.TRANSFERS):
            vals=[v.acquisition(p,c,g,h,t)['adopt_cost'] for h in v.COHORTS.values()];self.assertEqual(vals,sorted(vals,reverse=True))
    def test_subset_dominance(self):
        for mask in range(256):
            a=v.acquisition('matched_preselected','local','fine',tuple(t for i,t in enumerate(v.TASKS) if mask>>i&1));self.assertLessEqual(a['adopt_cost'],a['stay_cost'])
    def test_census(self):
        a,r,s=v.census();self.assertEqual((len(a),len(r),len(s)),(240,11520,6144));self.assertEqual(sum(x['adopt']+x['stay']+x['tie'] for x in v.summarize(r)),len(r))

if __name__=='__main__':unittest.main()
