import sys
import unittest
from itertools import product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
from single_plane_distance_v0_39 import (encode,decode,direct_merge,signed_fold,ordinal_fold,
    ordinal_batch,ordinal_uniform_batch,lift_continental,independent_walk,workloads,analyze)

class TestSinglePlaneDistance(unittest.TestCase):
    def test_roundtrip_signed(self):
        for d in range(-1000,1001):self.assertEqual(decode(encode(d)),d)
    def test_roundtrip_ordinal(self):
        for o in range(-1000,1001):
            if o not in (0,-1):self.assertEqual(encode(decode(o)),o)
    def test_invalid(self):
        for o in (0,-1):
            with self.assertRaises(ValueError):decode(o)
            with self.assertRaises(ValueError):direct_merge(o,1)
            with self.assertRaises(ValueError):direct_merge(1,o)
    def test_pairwise_exhaustive(self):
        for a,b in product(range(-36,37),repeat=2):
            x,y=encode(a),encode(b)
            result,c=direct_merge(x,y)
            self.assertEqual(result,encode(a+b))
            self.assertEqual(abs(c),1)
            self.assertNotEqual(x+y,result)
    def test_triples(self):
        for a,b,c in product(range(-12,13),repeat=3):
            x,y,z=map(encode,(a,b,c))
            left=direct_merge(direct_merge(x,y)[0],z)[0]
            right=direct_merge(x,direct_merge(y,z)[0])[0]
            self.assertEqual(left,right)
            self.assertEqual(decode(left),a+b+c)
    def test_zero_and_cancellation(self):
        for d in range(-100,101):
            x=encode(d)
            self.assertEqual(direct_merge(x,1)[0],x)
            self.assertEqual(direct_merge(1,x)[0],x)
            self.assertEqual(direct_merge(x,encode(-d))[0],1)
    def test_registered_lift(self):
        for n in range(-200,201):
            self.assertEqual(lift_continental(n),independent_walk(n))
            self.assertEqual(lift_continental(n+7),lift_continental(n)+12)
            self.assertEqual(lift_continental(n-7),lift_continental(n)-12)
    def test_registered_motion(self):
        for p,d in product(range(-21,22),range(-21,22)):
            self.assertEqual(lift_continental(p+d)-lift_continental(p),
                             independent_walk(p+d)-independent_walk(p))
            for k in (7,12):
                q,r=divmod(p,k)
                self.assertEqual(divmod(p+k,k),(q+1,r))
                self.assertEqual(divmod(p-k,k),(q-1,r))
    def test_workload_costs(self):
        for family,ds in workloads():
            labels=tuple(map(encode,ds)); n=len(ds)
            a,ca=signed_fold(ds);b,cb=ordinal_fold(labels);c,cc=ordinal_batch(labels)
            self.assertEqual(a,sum(ds));self.assertEqual(decode(b),a);self.assertEqual(decode(c),a)
            self.assertEqual(ca.additions,n-1);self.assertEqual(cb.corrections,n-1)
            self.assertEqual(cb.arithmetic_total,2*(n-1))
            self.assertEqual(cc.arithmetic_total,2*n if n>1 else 0)
    def test_shortcut(self):
        for n in range(1,65):
            for ds in ((2,)*n,(-2,)*n,(0,)*n):
                out,c=ordinal_uniform_batch(tuple(map(encode,ds)))
                self.assertEqual(decode(out),sum(ds))
                self.assertEqual(c.arithmetic_total,n-1+int(n>1))
        self.assertIsNone(ordinal_uniform_batch((2,-2)))
    def test_empty(self):
        for fn,expected in ((signed_fold,0),(ordinal_fold,1),(ordinal_batch,1),(ordinal_uniform_batch,1)):
            value,c=fn(())
            self.assertEqual(value,expected);self.assertEqual(c.arithmetic_total,0)
    def test_summary(self):
        _,s=analyze()
        self.assertEqual(s['pair_cases'],5329)
        self.assertEqual(s['workload_cases'],135)
        self.assertEqual(s['totals']['ordinal_direct']['arithmetic_total'],2*s['totals']['signed_native']['arithmetic_total'])
        u=s['uniform_eligible_arithmetic_totals']
        self.assertLess(u['ordinal_uniform_batch'],u['ordinal_direct'])

if __name__=='__main__':unittest.main()
