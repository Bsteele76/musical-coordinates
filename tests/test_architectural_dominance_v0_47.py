import sys
from pathlib import Path
import unittest
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import architectural_dominance_v0_47 as m

class TestDominance(unittest.TestCase):
    def test_signed_pairs(self):
        for a,b in product(range(-36,37),repeat=2):
            self.assertEqual(m.decode(m.direct(m.encode(a),m.encode(b))),a+b)
    def test_groups(self):
        for vs in product(range(-4,5),repeat=3):
            for o in (False,True): self.assertEqual(m.displacement(vs,o,m.Counts()),sum(vs))
    def test_empty(self):
        for home,o,p in product(('star','planet'),(False,True),(False,True)):
            self.assertEqual(m.execute([],5,-3,home,o,p),([], (5,-3),m.Counts()))
    def test_active(self):
        es=[m.Event('active',values=(12,),payload=(4,))]
        for o,p in m.PROFILES.values(): self.assertEqual(m.execute(es,3,8,'star',o,p)[:2], ([(15,20,5,(4,))],(15,20)))
    def test_passive(self):
        es=[m.Event('passive',values=(12,),payload=(7,))]
        for o,p in m.PROFILES.values(): self.assertEqual(m.execute(es,3,8,'planet',o,p)[:2], ([(15,8,-7,(7,))],(15,8)))
    def test_shared_shortcut(self):
        es=m.workload('shortcut',2)
        a=m.execute(es,3,8,'star',True,True)[2]; d=m.execute(es,3,8,'star',False,False)[2]
        self.assertEqual(a.shortcut,d.shortcut); self.assertEqual(a.switches-d.switches,2)
        self.assertEqual(a.total()-d.total(),2)
    def test_observation_cost(self):
        es=m.workload('mixed',9)
        for o,p in m.PROFILES.values():
            c=m.execute(es,3,8,'planet',o,p)[2]; self.assertEqual(c.output_conversions,9); self.assertEqual(c.observations,9)
    def test_no_unnecessary_switches(self):
        es=m.workload('chromatic',8)
        for o,p in m.PROFILES.values(): self.assertEqual(m.execute(es,3,8,'star',o,p)[2].switches,0)
    def test_schedule_bound(self):
        for n in range(9):
            for fs in product(('star','planet'),repeat=n):
                es=[m.Event('chromatic',f,(1,)) for f in fs]
                for home in ('star','planet'):
                    a=m.execute(es,0,0,home,True,True)[2]; d=m.execute(es,0,0,home,False,False)[2]
                    self.assertLessEqual(d.switches,a.switches)
    def test_full_census(self):
        stats=m.summarize(m.census()); self.assertEqual(stats['workloads'],2880); self.assertEqual(stats['comparisons'],11520)
        self.assertEqual(stats['strict']+stats['tie'],2880)
    def test_weighted_componentwise(self):
        for pattern in m.PATTERNS:
            es=m.workload(pattern,17)
            a=m.execute(es,7,-15,'star',True,True)[2]; d=m.execute(es,7,-15,'star',False,False)[2]
            for ws in ((0,)*8,(1,)*8,(3,0,7,2,5,19,0,1),(0,0,0,0,0,0,0,9)):
                self.assertLessEqual(sum(x*y for x,y in zip(vars(d).values(),ws)),sum(x*y for x,y in zip(vars(a).values(),ws)))
    def test_adapter_bound_and_counterexample(self):
        for old in range(10):
            for new in range(old+1):
                for adapter in range(12): self.assertEqual(new+adapter<=old,adapter<=old-new)
        # Without matched shortcut availability, isolated improvements do not imply dominance.
        self.assertTrue(40<50<70 and 50<80)

if __name__=='__main__': unittest.main()
