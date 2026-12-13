import sys, unittest
from pathlib import Path
from fractions import Fraction as F
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import migration_economics_v0_69 as v

class MigrationTests(unittest.TestCase):
    def test_common_cancels(self):
        a,b,s,t=v.scenario(60,6,2,12,F(0),'steady')
        self.assertEqual(v.evaluate(a,b,s,t)['net'],v.evaluate(a,b,[v.Period(x.switching,x.other,x.compatibility,x.maintenance,0) for x in s],[v.Period(x.switching,x.other,x.compatibility,x.maintenance,0) for x in t])['net'])
    def test_initial_common(self):
        self.assertEqual(v.evaluate(v.Initial(10),v.Initial(70),[],[])['net'],-60)
    def test_stay_not_free(self):
        x=v.run_case(0,0,0,12,F(0),'steady'); self.assertEqual(x['stay_pv'],420);self.assertEqual(x['net'],0)
    def test_exact_steady_formula(self):
        for m,s,c,n,r in product((0,60,120),(0,3,9),(0,2,10),(12,36),(F(0),F(1,100))):
            self.assertEqual(v.run_case(m,s,c,n,r,'steady')['net'],(s-c)*v.annuity(r,n)-m)
    def test_annuity_no_discount(self):self.assertEqual(v.annuity(0,60),60)
    def test_annuity_geometric(self):
        r=F(1,100);self.assertEqual(v.annuity(r,60),(1-(1+r)**-60)/r)
    def test_threshold(self):
        for r in (F(0),F(1,100)):
            g=v.constant_threshold(120,r,60);self.assertEqual(g*v.annuity(r,60),120)
    def test_discount_delays_crossing(self):
        a=v.run_case(120,9,2,60,F(0),'steady');b=v.run_case(120,9,2,60,F(1,100),'steady');self.assertLess(a['first_payback'],b['first_payback']);self.assertGreater(a['net'],b['net'])
    def test_reversal(self):
        x=v.run_case(60,6,2,36,F(0),'late_burden');self.assertEqual(x['first_payback'],15);self.assertIsNone(x['sustained_payback']);self.assertEqual(x['net'],-60)
    def test_time_zero(self):
        x=v.run_case(0,0,10,12,F(0),'steady');self.assertEqual(x['first_payback'],0);self.assertIsNone(x['sustained_payback'])
    def test_negative_incremental_initial(self):
        x=v.evaluate(v.Initial(60),v.Initial(30),[],[]);self.assertEqual(x['net'],30);self.assertEqual(x['sustained_payback'],0)
    def test_no_architecture_gain(self):self.assertEqual(v.run_case(120,0,0,60,F(0),'steady')['net'],-120)
    def test_compatibility_dominates(self):self.assertIsNone(v.run_case(120,6,10,60,F(0),'steady')['first_payback'])
    def test_ramp_costs(self):self.assertEqual(v.run_case(120,9,2,60,F(0),'steady')['net']-v.run_case(120,9,2,60,F(0),'ramp')['net'],39)
    def test_initial_ledger(self):self.assertEqual(v.scenario(120,9,2,60,F(0),'steady')[1].total,120)
    def test_validation(self):
        with self.assertRaises(ValueError):v.Period(-1)
        with self.assertRaises(ValueError):v.Initial(-1)
        with self.assertRaises(ValueError):v.evaluate(v.Initial(),v.Initial(),[],[v.Period()])
        with self.assertRaises(ValueError):v.constant_threshold(120,0,0)
        with self.assertRaises(ValueError):v.discount(-1,2)
    def test_sustained_crossing(self):
        x=v.run_case(120,9,2,60,F(0),'steady');self.assertEqual(x['first_payback'],18);self.assertEqual(x['sustained_payback'],18)
    def test_components(self):
        x=v.run_case(120,9,2,60,F(1,100),'ramp');self.assertEqual(x['components']['common'],0);self.assertEqual(sum(x['components'].values())-x['initial_delta'],x['net'])
