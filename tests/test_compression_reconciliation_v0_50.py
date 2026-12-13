import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import compression_reconciliation_v0_50 as m

class TestReconciliation(unittest.TestCase):
    def test_workloads(self): self.assertEqual(len(list(m.workloads())),504)
    def test_profiles(self): self.assertEqual(len(list(m.subsets())),256)
    def test_masks_are_subsets(self):
        for w in m.workloads():
            a, masks=m.ledger(w)
            self.assertTrue(all(v<=a for v in masks.values()))
    def test_exhaustive_balance(self):
        for w in m.workloads():
            a,masks=m.ledger(w)
            for p in m.subsets():
                gone,left,overlap=m.coverage(a,masks,p)
                self.assertEqual(gone+left,len(a));self.assertGreaterEqual(overlap,0)
    def test_saturation(self):
        for w in m.workloads():
            a,masks=m.ledger(w)
            self.assertEqual(m.coverage(a,masks,m.REMEDIES)[1],0)
    def test_redundant_alternative(self):
        for w in m.workloads():
            a,masks=m.ledger(w)
            self.assertEqual(m.coverage(a,masks,('roman',))[0],m.coverage(a,masks,('roman','nashville'))[0])
    def test_overlap(self):
        for w in m.workloads():
            a,b=m.ledger(w)
            for r in m.REMEDIES:
                for s in m.REMEDIES:
                    self.assertEqual(len(b[r])+len(b[s]),len(b[r]|b[s])+len(b[r]&b[s]))
    def test_ordinal_roundtrip(self):
        for h in range(7):
            for k in range(7):
                roots=tuple(range(7));a=m.rooted_progression(h,roots);b=m.rooted_progression(k,roots)
                self.assertEqual(m.unroot(h,a),roots);self.assertEqual(m.unroot(k,b),roots)
                self.assertEqual(sum(x!=y for x,y in zip(a,b)),7 if h!=k else 0)
    def test_transposition_semantics(self):
        roots=(0,4,5,3)
        for anchor in range(12):
            for home in range(7):
                degrees=m.rooted_progression(home,roots)
                self.assertEqual(tuple((anchor+m.LAND[p])%12 for p in roots),tuple((anchor+m.LAND[p])%12 for p in m.unroot(home,degrees)))
    def test_buckets(self):
        self.assertEqual([m.mode_bucket(i) for i in range(7)],[True,False,False,True,True,False,False])
        self.assertEqual(len(set(m.modal_scale(i) for i in range(7))),7)
    def test_dispatch(self):
        from itertools import product
        for n in range(9):
            for flags in product((False,True),repeat=n):
                self.assertEqual(m.checks(flags),flags.index(True)+1 if True in flags else n)
    def test_admin_and_credit(self):
        from itertools import product
        for residual,a,d,j in product(range(7),repeat=4):
            self.assertEqual(d+j<=residual+a, d<=residual+a and j<=max(0,residual+a-d))
if __name__=='__main__':unittest.main()
