"""CI cross-checks of the v0.9 construction meaning semantics."""
import unittest
from benchmark.construction_perspectives_v0_9 import (
    PerspectiveMeaning, PerspectiveMessage, borrowed_triad,
    conventional_major, encode, decode, contextual_pitch_key,
    fixed_bits_for_choice, verify_all,
)

class ConstructionPerspectivesV09Test(unittest.TestCase):
    def test_two_distinct_sources_sounding_same_major(self):
        for root in range(12):
            self.assertEqual(borrowed_triad(root, 0), borrowed_triad(root, 3))
            self.assertEqual(borrowed_triad(root, 3), conventional_major(root))

    def test_all_seven_triad_source_templates(self):
        actual = [tuple((p-root)%12 for p in borrowed_triad(root, source))
                  for root in range(12) for source in range(7)]
        self.assertEqual(set(actual), {(0,4,7),(0,3,7),(0,3,6)})

    def test_context_and_intent_persist(self):
        for k in range(12):
            for m in range(7):
                for r in range(12):
                    for source in range(7):
                        meaning = PerspectiveMeaning(k, m, r, source, 456)
                        self.assertEqual(decode(encode(meaning)), meaning)

    def test_reference_root_offset(self):
        message = encode(PerspectiveMeaning(5,6,9,3,456))
        self.assertEqual(message, PerspectiveMessage(5,6,4,3,456))

    def test_projection_loses_construction_even_with_context(self):
        i = PerspectiveMeaning(0,5,9,0,120)
        l = PerspectiveMeaning(0,5,9,3,120)
        self.assertNotEqual(i,l)
        self.assertEqual(contextual_pitch_key(i),contextual_pitch_key(l))
        self.assertNotEqual(encode(i),encode(l))

    def test_information_lower_bound_for_selected_source(self):
        self.assertEqual(fixed_bits_for_choice(2),1)
        self.assertEqual(fixed_bits_for_choice(3),2)
        self.assertEqual(fixed_bits_for_choice(1),0)

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError): borrowed_triad(12,0)
        with self.assertRaises(ValueError): borrowed_triad(0,7)
        with self.assertRaises(ValueError): PerspectiveMeaning(12,0,0,0)
        with self.assertRaises(ValueError): PerspectiveMeaning(0,7,0,0)
        with self.assertRaises(ValueError): fixed_bits_for_choice(0)

    def test_exhaustive_counts(self):
        r=verify_all()
        self.assertEqual(r['full_source_context_meanings'],7056)
        self.assertEqual(r['contextual_note_time_labels'],3024)
        self.assertEqual(r['excess_full_meanings_over_contextual_note_labels'],4032)
        self.assertEqual(r['full_meanings_in_ambiguous_contextual_note_groups'],6048)
        self.assertEqual(r['bare_root_and_sound_labels'],36)

if __name__ == '__main__':
    unittest.main()
