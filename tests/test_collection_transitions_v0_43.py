import sys,unittest
from itertools import product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
from collection_transitions_v0_43 import *

class TestCollectionTransitions(unittest.TestCase):
    def check_all(self,a,s,ops):
        want=reference(a,s,ops)
        for profile in PROFILES:self.assertEqual(Machine(a,s,profile).run(ops)[0],want)
    def test_active(self):
        for a,s,d in product(range(12),(-37,-1,0,48),range(-15,16)):
            ops=(('active',d),('read_both',0));self.check_all(a,s,ops)
            self.assertEqual(reference(a,s,ops),(a+d,s+d,((a+d,s+d,s-a),)))
    def test_passive(self):
        for a,s,d in product(range(12),(-37,-1,0,48),range(-15,16)):
            ops=(('passive',d),('read_both',0));self.check_all(a,s,ops)
            self.assertEqual(reference(a,s,ops),(a+d,s,((a+d,s,s-a-d),)))
    def test_inverse_transitions(self):
        for a,s,d,kind in product(range(12),(-37,0,48),range(-15,16),('active','passive')):
            ops=((kind,d),(kind,-d));self.check_all(a,s,ops);self.assertEqual(reference(a,s,ops),(a,s,()))
    def test_empty(self):self.check_all(-13,55,())
    def test_mixed_exhaustive(self):
        choices=(('active',2),('passive',-5),('chromatic',-13),('planet_walk',2),('star_snap',7),('read_both',0),('read_star',0),('read_planet',0))
        for a,s,ops in product((0,3,11),(-13,25),product(choices,repeat=3)):self.check_all(a,s,ops)
    def test_visit_bound(self):
        for n in range(11):
            for home in ('star','planet'):
                for visits in product(('star','planet'),repeat=n):self.assertLessEqual(visits_cost(home,visits),pinned_cost(home,visits))
    def test_strict_visit(self):self.assertEqual((visits_cost('star',('planet','planet')),pinned_cost('star',('planet','planet'))),(2,4))
    def test_chromatic_no_conversion(self):
        ops=(('chromatic',4),('chromatic',-7),('chromatic',12))*20
        for profile in ('fixed_star','switching','dual_cache'):self.assertEqual(Machine(3,0,profile).run(ops)[1].conversions,0)
    def test_cache_reads(self):
        ops=(('read_planet',0),('read_star',0))*20
        self.assertEqual(Machine(3,0,'dual_cache').run(ops)[1].conversions,1)
        self.assertEqual(Machine(3,0,'switching').run(ops)[1].conversions,40)
    def test_cache_maintenance(self):
        ops=(('read_planet',0),('chromatic',2))*20
        self.assertEqual(Machine(3,0,'dual_cache').run(ops)[1].coordinate_adjustments,40)
        self.assertEqual(Machine(3,0,'fixed_star').run(ops)[1].coordinate_adjustments,20)
    def test_ocean_register(self):
        for a,p,n in product(range(12),range(-25,26),(-3,-1,0,1,3)):
            self.check_all(a,a+p,(('planet_walk',n),('read_both',0)))
    def test_census(self):
        rows=census();self.assertEqual(len(rows),6144)
        for r in rows:
            self.assertGreaterEqual(r['conversions'],0)
            self.assertLessEqual(r['peak_views'],2 if r['profile']=='dual_cache' else 1)

if __name__=='__main__':unittest.main()
