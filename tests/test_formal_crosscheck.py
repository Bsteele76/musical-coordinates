"""Independent finite checks of Lean theorem statements, not Lean certificates."""
import sys
from pathlib import Path
import unittest

BASE = Path(__file__).resolve().parents[1] / 'baseline_v0_2' / 'reference'
sys.path.insert(0, str(BASE))
from model import (S7, P5, O7, Frame, Context, Address,
                   absolute_pc, decode_all_addresses, pent_to_pivot_ocean,
                   lifted_offset)

PENT_PAIRS = (
    (1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (3, 1), (3, 2),
    (4, 0), (4, 1), (5, 0), (5, 1), (5, 2),
)
SOLFA_PAIRS = (
    (1, 0), (1, 1), (2, 0), (2, 1), (3, 0),
    (4, 0), (4, 1), (5, 0), (5, 1),
    (6, 0), (6, 1), (7, 0),
)

class FormalCrosscheck(unittest.TestCase):
    def test_exact_symbolic_address_tables(self):
        for frame, pairs in ((Frame.PENT5, PENT_PAIRS), (Frame.SOLFA7, SOLFA_PAIRS)):
            for origin in range(12):
                pairs_decoded = [absolute_pc(Context(frame, origin), Address(*pair)) for pair in pairs]
                self.assertEqual(pairs_decoded, [(origin + j) % 12 for j in range(12)])
                self.assertEqual(set(pairs_decoded), set(range(12)))
                self.assertEqual(len(pairs_decoded), len(set(pairs_decoded)))
                self.assertEqual(len(decode_all_addresses(Context(frame,origin))), 12)

    def test_pivot_uniqueness_and_all_origins(self):
        self.assertEqual(set(S7), {0,2,4,5,7,9,11})
        self.assertEqual(set(O7), {1,3,6,8,10})
        self.assertEqual(set(P5), {0,2,4,7,9})
        self.assertEqual([t for t in range(12) if {(x+t)%12 for x in O7} == set(P5)], [6])
        for k in range(12):
            self.assertEqual({(k+6+o)%12 for o in O7},
                             {(k+p)%12 for p in P5})
            self.assertEqual((k+6+6)%12, k)
        self.assertEqual(pent_to_pivot_ocean(0),
                         {'1':'4.','2':'5.','3':'6.','4':'1.','5':'2.'})

    def test_signed_distance_composition_reverse_transposition(self):
        for a in range(-12,13):
            for b in range(-12,13):
                for c in range(-12,13):
                    self.assertEqual((b-a)+(c-b), c-a)
                    self.assertEqual(a-b, -(b-a))
                for t in (-24,-12,-7,-1,0,1,6,12,24):
                    self.assertEqual((b+t)-(a+t), b-a)
        for k in range(12):
            for p in range(12):
                for t in range(12):
                    self.assertEqual(((p+t)-(k+t))%12, (p-k)%12)

    def test_both_octave_cycles(self):
        for frame,period in ((Frame.SOLFA7,7),(Frame.PENT5,5)):
            for step in range(-100,101):
                self.assertEqual(lifted_offset(frame,step+period)-lifted_offset(frame,step),12)

    def test_modal_center_independence(self):
        for frame, limit in ((Frame.SOLFA7,7),(Frame.PENT5,5)):
            for k in range(12):
                base = decode_all_addresses(Context(frame,k))
                for m in range(1,limit+1):
                    self.assertEqual(decode_all_addresses(Context(frame,k,m)),base)

if __name__ == '__main__':
    unittest.main()
