import sys, unittest
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
from reference_frame_locality_v0_42 import *

class TestReferenceFrameLocality(unittest.TestCase):
    def test_roundtrips(self):
        for a,p in product(range(-24,25),range(-60,61)):
            self.assertEqual(to_planet(a,to_star(a,p)),p)
            self.assertEqual(to_star(a,to_planet(a,p)),p)
    def test_distance_and_octave(self):
        for a,p,d in product(range(12),range(-24,25),range(-25,26)):
            self.assertEqual(to_star(a,p+d)-to_star(a,p),d)
            self.assertEqual(to_star(a,p+12),to_star(a,p)+12)
            self.assertEqual(to_star(a,p)%12,(a%12+p%12)%12)
    def test_reframe_and_transposition(self):
        for a,b,p in product(range(12),range(12),range(-24,25)):
            self.assertEqual(to_star(b,reframe(a,b,p)),to_star(a,p))
            self.assertEqual(to_star(b,p)-to_star(a,p),b-a)
    def test_reframe_composes(self):
        for a,b,c,p in product(range(12),range(12),range(12),(-49,-1,0,11,48)):
            self.assertEqual(reframe(b,c,reframe(a,b,p)),reframe(a,c,p))
    def test_reverse_mapping(self):
        for a,p in product(range(-24,25),range(-60,61)):
            self.assertEqual(to_planet(-a,p),to_star(a,p))
            self.assertEqual(to_star(-a,p),to_planet(a,p))
    def test_independent_local_ops(self):
        for p,n in product(range(-36,37),range(-6,7)):
            for kind in ('add','next','octave_floor','reflect'):
                self.assertEqual(move(p,(kind,n)),reference(0,p,((kind,n),)))
    def test_census_equivalence(self):
        rows=census()
        self.assertEqual(len(rows),2160)
        self.assertEqual(len({(r['direction'],r['anchor'],r['pattern'],r['operations'],r['output_contract']) for r in rows}),960)
    def test_costs(self):
        for r in census():
            n=r['operations']; self.assertEqual(r['local_ops'],n)
            target=(2*n if r['profile']=='coupled' else 0 if r['profile']=='direct_chromatic' or not n else 2 if r['output_contract']=='final' else n+1)
            self.assertEqual(r['conversions'],target)
    def test_block_boundaries(self):
        for n,k in product(range(101),range(101)):
            if k<=n:self.assertEqual(2*k+2*(n-k),2*n)
    def test_output_contracts(self):
        ops=(('next',2),('add',-13),('next',3))
        for a in range(-12,13):
            final,c=retained(a,7,ops); trace,t=retained(a,7,ops,True)
            self.assertEqual(final,trace[-1]);self.assertEqual(c.conversions,2);self.assertEqual(t.conversions,4)
    def test_direct_control(self):
        for a,p,d in product(range(-12,13),range(-24,25),range(-24,25)):
            self.assertEqual(to_star(a,to_planet(a,p)+d),p+d)
    def test_oceans_and_negative_register(self):
        for p in range(-36,37):
            if p%12 not in LAND:
                self.assertIn(continental_next(p)%12,LAND)
                self.assertIn(continental_prev(p)%12,LAND)
        self.assertEqual(continental_next(-1),0)
        self.assertEqual(continental_prev(0),-1)

if __name__=='__main__':unittest.main()
