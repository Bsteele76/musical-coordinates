"""Run: python -m unittest discover -s reference -p 'test_*.py' -v"""
import unittest
from model import (
  Frame, Context, Address, S7, O7, P5, SAND5,
  clock_to_pc, pc_to_clock, pivot_clock, absolute_pc,
  relative_offset, decode_all_addresses, lifted_offset, primary_step_semitones,
  registered_primary_midi, registered_address_midi, solfa_regular_stack,
  ocean_pivot_pitches, pent_pitches, pent_to_pivot_ocean, star_hue,
)

class MathematicalSpecificationTests(unittest.TestCase):
    def test_user_clock(self):
        self.assertEqual([clock_to_pc(i) for i in range(1,13)],
                         [9,10,11,0,1,2,3,4,5,6,7,8])
        for i in range(1,13):
            self.assertEqual(pc_to_clock(clock_to_pc(i)), i)
            self.assertEqual(pivot_clock(pivot_clock(i)), i)
        self.assertEqual((pivot_clock(4), pivot_clock(10)), (10,4))

    def test_sets(self):
        self.assertEqual(O7, (1,3,6,8,10))
        self.assertEqual(SAND5, (1,3,5,6,8,10,11))
        self.assertEqual({(x+6)%12 for x in O7}, set(P5))
        # The half-turn is uniquely required to make that match.
        self.assertEqual([t for t in range(12) if {(x+t)%12 for x in O7} == set(P5)], [6])
        for k in range(12):
            self.assertEqual(ocean_pivot_pitches(k), pent_pitches(k))
            self.assertEqual(ocean_pivot_pitches(k), frozenset((p+k)%12 for p in P5))

    def test_all_addresses_and_transposition(self):
        for frame in (Frame.SOLFA7, Frame.PENT5):
            self.assertEqual(len(decode_all_addresses(Context(frame))), 12)
            for k in range(12):
                ctx = Context(frame,k)
                table = decode_all_addresses(ctx)
                self.assertEqual(set(table.values()), set(range(12)))
                for t in range(12):
                    table2 = decode_all_addresses(ctx.transpose(t))
                    self.assertEqual(table.keys(),table2.keys())
                    for label,p in table.items():
                        self.assertEqual(table2[label], (p+t)%12)
            mode_max = 7 if frame == Frame.SOLFA7 else 5
            baseline=decode_all_addresses(Context(frame,0,mode=1))
            for m in range(1,mode_max+1):
                self.assertEqual(decode_all_addresses(Context(frame,0,mode=m)), baseline)

    def test_example_c_pentatonic(self):
        s = Context(Frame.SOLFA7,clock_to_pc(4),mode=1)
        p = Context(Frame.PENT5,clock_to_pc(4),mode=1)
        o = Context(Frame.SOLFA7,clock_to_pc(10))
        self.assertEqual(tuple(absolute_pc(p,Address(i)) for i in range(1,6)), (0,2,4,7,9))
        self.assertEqual(pent_to_pivot_ocean(0), {'1':'4.','2':'5.','3':'6.','4':'1.','5':'2.'})
        self.assertEqual(absolute_pc(o,Address(4,1)), absolute_pc(p,Address(1)))
        self.assertEqual(absolute_pc(s,Address(6)), 9) # La = A
        self.assertEqual([Address(3,2).label,Address(4,1).label], ['3.2','4.1'])

    def test_signed_distance_and_octaves(self):
        self.assertEqual(primary_step_semitones(Frame.SOLFA7,1,4),7) # C -> G
        self.assertEqual(primary_step_semitones(Frame.PENT5,1,3),7) # C -> G
        self.assertEqual(primary_step_semitones(Frame.SOLFA7,1,7),12)
        self.assertEqual(primary_step_semitones(Frame.PENT5,1,5),12)
        self.assertEqual(primary_step_semitones(Frame.PENT5,1,6),14)
        self.assertEqual(primary_step_semitones(Frame.PENT5,1,-1),-3)
        for frame,size in ((Frame.SOLFA7,7),(Frame.PENT5,5)):
            for i in range(-3*size,3*size+1):
                self.assertEqual(lifted_offset(frame,i+size)-lifted_offset(frame,i),12)
        self.assertEqual(registered_primary_midi(60,Frame.PENT5,1,6),74)
        self.assertEqual(registered_address_midi(60,Frame.PENT5,Address(3,2)),66)
        self.assertEqual(registered_address_midi(60,Frame.PENT5,Address(3,2),1),78)

    def test_chord(self):
        self.assertEqual(solfa_regular_stack(60,6,2),(69,72,76))
        self.assertEqual(solfa_regular_stack(60,6,3),(69,72,76,79))
        self.assertEqual(solfa_regular_stack(60,5,3),(67,71,74,77))

    def test_address_validation(self):
        with self.assertRaises(ValueError):
            relative_offset(Frame.PENT5,Address(1,2))
        with self.assertRaises(ValueError):
            relative_offset(Frame.SOLFA7,Address(3,1))
        with self.assertRaises(ValueError):
            relative_offset(Frame.SOLFA7,Address(8))

    def test_star_hue(self):
        self.assertEqual([star_hue(i) for i in range(1,13)], list(range(0,360,30)))

if __name__ == '__main__':
    unittest.main()
