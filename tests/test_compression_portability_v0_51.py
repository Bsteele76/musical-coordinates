import sys, unittest
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import compression_portability_v0_51 as m

class TestPortability(unittest.TestCase):
    def test_round_trip(self):
        for x in range(-100,101): self.assertEqual(m.decode(m.encode(x)),x)
    def test_workload_count(self): self.assertEqual(len(list(m.workloads())),1296)
    def test_all_policies_preserve_observations(self):
        for _,es in m.workloads():
            ref,_=m.run(es,m.NONE)
            for p in m.POLICIES: self.assertEqual(m.run(es,p)[0],ref)
    def test_costs_and_credits(self):
        for r in m.rows():
            self.assertGreaterEqual(r['ordinal_credit'],0)
            self.assertGreaterEqual(r['frame_credit'],0)
            self.assertGreaterEqual(r['independent_credit'],0)
    def test_policy_union(self):
        for _,es in m.workloads():
            for e in es:
                for p in m.POLICIES:
                    for q in m.POLICIES: self.assertEqual(m.rewrite(m.rewrite(e,q),p),m.rewrite(e,m.join(p,q)))
    def test_idempotence(self):
        for _,es in m.workloads():
            for p in m.POLICIES:
                for e in es: self.assertEqual(m.rewrite(m.rewrite(e,p),p),m.rewrite(e,p))
    def test_unequal_anchor(self):
        e=('frame',('value',8),5,6)
        self.assertEqual(m.rewrite(e,(True,True,True)),e)
        self.assertEqual(m.run((e,),(True,True,True))[0],(7,))
    def test_required_output(self):
        e=('output',('ordinal',('value',-3)))
        self.assertEqual(m.run((e,),(True,True,True)),((-4,),(0,1,0,0,0)))
    def test_independent_shortcut(self):
        e=('move',('value',4),0)
        self.assertEqual(sum(m.run((e,),(False,False,True))[1]),0)
        self.assertEqual(sum(m.run((e,),(True,True,False))[1]),1)
    def test_strict_witness(self):
        e=('frame',('ordinal',('value',0)),2,2)
        self.assertEqual(sum(m.run((e,),m.NONE)[1]),4)
        self.assertEqual(sum(m.run((e,),(True,True,False))[1]),0)
    def test_required_vs_internal_credit(self):
        e=('output',('frame',('ordinal',('value',0)),2,3))
        self.assertEqual(m.run((e,),(True,True,True))[1],(0,1,0,1,1))
    def test_shared_matched_dominance(self):
        for _,es in m.workloads():
            for p in m.POLICIES:
                a=m.run(es,(True,True,p[2]))[1]; b=m.run(es,p)[1]
                self.assertTrue(all(x<=y for x,y in zip(a,b)))
    def test_fused_traversal(self):
        for _,es in m.workloads():
            for e in es:
                separate=[0]; fused=[0]; t=e
                for p in ((True,False,False),(False,True,False),(False,False,True)):
                    t=m.rewrite(t,p,separate)
                self.assertEqual(t,m.rewrite(e,(True,True,True),fused))
                self.assertLessEqual(fused[0],separate[0])
if __name__=='__main__': unittest.main()
