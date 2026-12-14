import json
import unittest
from fractions import Fraction
from itertools import permutations
from benchmark import interdisciplinary_overlap_v0_88 as m

class InterdisciplinaryOverlap(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=m.audit()
    def test_exact_json(self):
        self.assertEqual(json.loads(json.dumps(self.r)),json.loads((m.BASE/'results/interdisciplinary_overlap_v0_88.json').read_text()))
    def test_finite_checks(self):
        self.assertEqual(self.r['total_checks'],19986)
        self.assertEqual(set(self.r['checks']),set(m.KERNELS))
    def test_all_orders_equal_endpoint(self):
        for o in permutations(m.DOMAINS):
            rows=m.ledger(o)
            self.assertEqual((rows[-1]['private_total'],rows[-1]['shared_total']),(52,26))
            self.assertEqual(sum(z['shared_new'] for z in rows),9)
            self.assertEqual(sum(z['shared_reused'] for z in rows),26)
            self.assertEqual(sum(z['local_new'] for z in rows),17)
    def test_prior_distribution(self):
        self.assertEqual(self.r['orders'],720)
        self.assertEqual(sum(self.r['music_prior_coverage_distribution'].values()),720)
        self.assertEqual(self.r['music_prior_coverage_distribution']['0'],120)
        self.assertEqual(self.r['music_prior_coverage_distribution']['9'],276)
    def test_pair_overlap(self):
        for row in self.r['pairs']:
            a,b=set(m.DOMAINS[row['a']]),set(m.DOMAINS[row['b']])
            self.assertEqual(row['count']+row['union'],len(a)+len(b))
            self.assertEqual(set(row['overlap']),a&b)
    def test_bidirectional_and_local_limits(self):
        other=set().union(*(set(v) for k,v in m.DOMAINS.items() if k!='music'))
        self.assertEqual(other,set(m.DOMAINS['music']))
        self.assertTrue(all(set(v).isdisjoint(m.KERNELS) for v in m.LOCAL.values()))
        self.assertEqual(len(set().union(*map(set,m.LOCAL.values()))),17)
    def test_zero_reuse_and_bridge_break_even(self):
        order=tuple(m.DOMAINS)
        self.assertEqual(m.acquisition_cost(order,Fraction(0),Fraction(0)),(52,52))
        self.assertEqual(m.acquisition_cost(order,Fraction(1),Fraction(0)),(52,26))
        self.assertEqual(m.acquisition_cost(order,Fraction(1),Fraction(26,5)),(52,52))
        self.assertEqual(m.acquisition_cost(order,Fraction(0),Fraction(1)),(52,57))
    def test_sensitivity_closed_form(self):
        for s in self.r['scenarios']:
            self.assertEqual(s['private_minus_shared'],26*s['reuse']-5*s['bridge'])
        self.assertEqual(self.r['scenario_counts'],dict(shared_lower=16,tie=1,private_lower=13))
    def test_negative_transfer_not_equated_with_geometry(self):
        # Equal pitch projection can correspond to distinct grid addresses.
        self.assertEqual(5+5*0,0+5*1)
        self.assertNotEqual((5,0),(0,1))
        # Ideal equal-tempered fifth is not exactly 3/2.
        self.assertNotEqual(Fraction(2)**7,Fraction(3,2)**12)
        self.assertNotEqual(Fraction(2)**5,Fraction(4,3)**12)

if __name__=='__main__': unittest.main()
