"""v0.8 source-independent and exhaustive tests; Lean must also pass CI."""
import unittest
from math import comb
from benchmark.expressive_completeness_v0_8 import (
  ALL_12, Instruction, PitchMeaning, RegisteredMeaning,
  decode_mask, encode_mask, transpose_mask,
  encode_pitch, decode_pitch, encode_registered, decode_registered,
  sounding_pitches, explicit_distances, decode_distances,
  combinatorial_counts, verify_full_domain,
)
from benchmark.semantic_equivalence import standard_cases, coordinate_pitches, conventional_pitches


class CompletenessTests(unittest.TestCase):
    def test_exhaustive_all_4096_masks_and_12_origins(self):
        for mask in range(4096):
            for k in range(12):
                rel = encode_mask(mask,k)
                self.assertEqual(decode_mask(rel,k),mask)
                self.assertEqual(encode_mask(decode_mask(rel,k),k),rel)

    def test_all_independent_modal_centers(self):
        for k in range(12):
            for modal in range(7):
                event = PitchMeaning(k,modal,0b100010010001,7,400,
                                     Instruction('regular_stack',steps=3))
                self.assertEqual(decode_pitch(encode_pitch(event)),event)

    def test_rotation_preserves_relative_mask(self):
        for mask in range(0,4096,7):
            for collection in range(12):
                for shift in range(12):
                    self.assertEqual(
                      encode_mask(transpose_mask(mask,shift),(collection+shift)%12),
                      encode_mask(mask,collection))

    def test_direct_offsets_are_complete_for_any_ordered_pitch_list(self):
        # All pitch-class sets with a selected sounded root; canonical order only.
        for mask in range(1,4096):
            pitches=sounding_pitches(mask)
            for root in pitches:
                self.assertEqual(decode_distances(root,explicit_distances(root,pitches)),pitches)
        self.assertEqual(decode_distances(9,explicit_distances(9,(9,1,4,9))), (9,1,4,9))

    def test_root_is_not_required_to_be_in_set(self):
        event=PitchMeaning(0,0,1<<2,8)
        self.assertEqual(decode_pitch(encode_pitch(event)),event)
        # Defining a CHORD with a sounding root requires an added domain predicate.

    def test_intent_is_not_inferable_from_sounding_notes(self):
        a=PitchMeaning(0,0,0b000100010010,9,123,
                       Instruction('explicit_distances',distances=(0,4,7)))
        b=PitchMeaning(0,0,0b000100010010,9,123,
                       Instruction('transplanted_shape',source_point=0,steps=2))
        self.assertNotEqual(a,b)
        self.assertEqual(a.mask,b.mask)
        self.assertNotEqual(encode_pitch(a),encode_pitch(b))
        self.assertEqual(decode_pitch(encode_pitch(a)),a)
        self.assertEqual(decode_pitch(encode_pitch(b)),b)

    def test_exact_register_repetitions_and_timing(self):
        a=RegisteredMeaning(2,6,57,(57,64,69,57),480,240,
                            Instruction('explicit_distances',distances=(0,7,12,0)))
        self.assertEqual(decode_registered(encode_registered(a)),a)
        self.assertEqual(encode_registered(a).signed_offsets,(0,7,12,0))

    def test_invalid_midi_and_pitch_context_rejected(self):
        with self.assertRaises(ValueError):
            encode_mask(4096,0)
        with self.assertRaises(ValueError):
            PitchMeaning(1,7,0,2)
        with self.assertRaises(ValueError):
            RegisteredMeaning(0,0,60,(128,),0,1,Instruction('unspecified'))

    def test_exact_combinatorial_scope(self):
        d=combinatorial_counts()
        self.assertEqual(d['nonempty_pitch_class_sets'],4095)
        self.assertEqual(d['chromatic_3_to_7_sets'],3223)
        self.assertEqual(d['contextual_3_to_7'],270732)
        self.assertEqual(d['contextual_1_to_12'],343980)
        self.assertEqual(d['contextual_strict_diatonic_3_to_7'],8316)
        self.assertEqual(d['rooted_contextual_3_to_7'],1485792)
        self.assertEqual(sum(n*comb(12,n) for n in range(3,8))*84,1485792)

    def test_prior_168_pitch_parity_remains_true(self):
        self.assertEqual(len(standard_cases()),168)
        for c in standard_cases():
            self.assertEqual(coordinate_pitches(c),conventional_pitches(c))

    def test_full_domain_summary(self):
        r=verify_full_domain()
        self.assertEqual(r['all_mask_parent_mode_roundtrips_including_empty'],344064)
        self.assertEqual(r['rooted_3_to_7_cases_counted_by_independent_enumeration'],1485792)
        self.assertTrue(r['intent_collision_kept_distinct'])

if __name__=='__main__':
    unittest.main()
