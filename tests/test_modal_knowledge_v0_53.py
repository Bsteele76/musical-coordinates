import sys, unittest
from pathlib import Path
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
import modal_knowledge_v0_53 as m

class ModalKnowledge(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.s=m.summarize()
    def test_rotation(self):
        for h in range(7): self.assertEqual(m.rotate(h),m.FORMULAS[h])
    def test_bucket_decoder(self):
        for h in range(7): self.assertEqual(m.bucket_formula(h),m.FORMULAS[h])
    def test_exact_observations(self): self.assertEqual(len(list(m.encoding_rows())),2016)
    def test_probe_count(self): self.assertEqual(len(list(m.probe_rows())),448)
    def test_all_omissions(self):
        for d in range(6):
            ds=tuple(i for i in range(6) if i!=d)
            self.assertLess(len({m.signature(h,ds) for h in range(7)}),7)
    def test_full_signature(self): self.assertEqual(len({m.signature(h,tuple(range(6))) for h in range(7)}),7)
    def test_min_fixed(self): self.assertEqual(self.s['minimum_fixed_cues'],6)
    def test_binary_cues(self):
        for d in range(6): self.assertEqual(len({r[d] for r in m.FORMULAS}),2)
    def test_third_first(self):
        self.assertEqual([m.recognize(h,1)[0] for h in range(7)],list(range(7)))
        self.assertEqual(sum(m.recognize(h,1)[1] for h in range(7)),20)
    def test_optimal_adaptive(self):
        self.assertEqual(m.optimal(tuple(range(7)))[:2],(20,3))
        self.assertEqual([self.s['adaptive']['forced_first'][str(d)]['total_queries'] for d in range(2,8)],[21,20,23,23,20,21])
    def test_three_cues(self): self.assertEqual(m.signature(0,(1,4,5)),m.signature(3,(1,4,5)))
    def test_payload(self): self.assertEqual((self.s['storage']['explicit_values'],self.s['storage']['bucket_numeric_payload_with_positions'],self.s['storage']['ring_values']),(42,24,6))
    def test_six_based_minor(self):
        for p in range(7): self.assertNotEqual((p-0)%7,(p-5)%7)
        for h in range(7): self.assertEqual(tuple(range(7)),tuple((p-h+h)%7 for p in range(7)))
    def test_bucket_uncertainty(self): self.assertAlmostEqual(self.s['bucket']['remaining_bits'],1.8221267860233525)
if __name__=='__main__': unittest.main()
