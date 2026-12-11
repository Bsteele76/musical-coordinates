"""Finite, independently decoded equal-information checks for v0.33."""
import unittest
from dataclasses import replace
from itertools import product

from benchmark.full_information_v0_33 import (
    AuthoredChord, Emission, SYSTEMS, cases, encode_full, decode_full,
    encode_projection, decode_projection, example_pairs,
    passage_cases, encode_passage, decode_passage, run_report,
    conventional_base_label, decode_conventional_base_label,
)
from benchmark.extended_construction_v0_32 import Chord


class TestCoreContract(unittest.TestCase):
    def test_omitted_seventh_and_complete_triad_sound_identical(self):
        a,b=example_pairs()['omitted_seventh_vs_triad']
        self.assertEqual(a.registered_midi,b.registered_midi)
        self.assertEqual(a.sounding_multiset,b.sounding_multiset)
        self.assertNotEqual(a.complete_signature,b.complete_signature)
        self.assertEqual(b.omitted,(3,))
    def test_stack_and_range_same_midi_not_same_intent(self):
        a,b=example_pairs()['stack_vs_modal_range']
        self.assertEqual(a.registered_midi,b.registered_midi)
        self.assertNotEqual(a.base.method,b.base.method)
    def test_octave_distinct_despite_same_classes(self):
        a,b=example_pairs()['octave_change']
        self.assertEqual(a.sounding_multiset,b.sounding_multiset)
        self.assertNotEqual(a.registered_midi,b.registered_midi)
        self.assertEqual(b.registered_midi[0]-a.registered_midi[0],12)
    def test_bass_index_is_derived_from_registered_voices(self):
        c=AuthoredChord(Chord(4,1,6,2),(),(Emission(1,-1),Emission(0),Emission(2)))
        self.assertEqual(c.bass_tone_index,1)
        self.assertEqual(c.registered_midi,(60,69,76))
    def test_repeated_tone_is_doubling_not_new_chord_source(self):
        c=AuthoredChord(Chord(4,1,6,2),(),(Emission(0),Emission(1),Emission(2),Emission(0,1)))
        self.assertEqual(c.doubles,(0,))
        self.assertEqual(len(c.registered_midi),4)
        self.assertEqual(c.sounding_multiset,(0,4,9,9))
    def test_order_is_authored_not_assumed_sorted(self):
        c=AuthoredChord(Chord(4,1,6,2),(),(Emission(2),Emission(1),Emission(0)))
        self.assertEqual(c.registered_midi,(76,72,69))
    def test_chromatic_ocean_edit_is_distinct_from_voice_shift(self):
        a=AuthoredChord(Chord(4,1,6,2,alterations=(0,1,0)),(),tuple(Emission(i) for i in range(3)))
        b=AuthoredChord(Chord(4,1,6,2),(),tuple(Emission(i) for i in range(3)))
        self.assertNotEqual(a.sounding_multiset,b.sounding_multiset)
        self.assertEqual(a.base.classes,(9,1,4))
    def test_invalid_missing_non_omitted_source(self):
        with self.assertRaises(ValueError):AuthoredChord(Chord(4,1,1,2),(),(Emission(0),Emission(1)))
    def test_invalid_omission_voice_reference(self):
        with self.assertRaises(ValueError):AuthoredChord(Chord(4,1,1,2),(1,),(Emission(0),Emission(1),Emission(2)))
    def test_invalid_repeated_omission(self):
        with self.assertRaises(ValueError):AuthoredChord(Chord(4,1,1,2),(1,1),(Emission(0),Emission(2)))
    def test_out_of_range_midi(self):
        with self.assertRaises(ValueError):AuthoredChord(Chord(4,1,6,2,base_octave=9),(),(Emission(0,4),Emission(1),Emission(2)))
    def test_reject_nonzero_internal_register_shifts(self):
        with self.assertRaises(ValueError):AuthoredChord(Chord(4,1,6,2,register_shifts=(1,0,0)),(),tuple(Emission(i) for i in range(3)))
    def test_note_multiplicity_preserved(self):
        c=AuthoredChord(Chord(4,1,6,2),(),(Emission(0),Emission(0,1),Emission(1),Emission(2)))
        self.assertEqual(c.sounding_multiset,(0,4,9,9))
    def test_context_still_independent_from_source(self):
        a,b=example_pairs()['stack_vs_modal_range']
        self.assertEqual(a.base.clock,b.base.clock)
        self.assertEqual(a.base.home,b.base.home)
        self.assertNotEqual(a.base.method,b.base.method)
    def test_two_projections_have_unequal_information(self):
        a,b=example_pairs()['omitted_seventh_vs_triad']
        for tier in ('pitches','registered'):
            self.assertEqual(encode_projection(a,tier),encode_projection(b,tier))
        self.assertNotEqual(encode_full(a,'point'),encode_full(b,'point'))
    def test_reframe_is_not_a_reinterpretation_of_source(self):
        c=AuthoredChord(Chord(4,1,6,2),(),tuple(Emission(i) for i in range(3)))
        view=c.base.reframe(5)
        self.assertEqual(tuple(view['star_classes']),c.base.classes)
        self.assertEqual(c.base.method,'stack')


class TestEncoders(unittest.TestCase):
    def test_conventional_triad_and_seventh_names(self):
        for root,jumps,expected in ((1,2,'C'),(3,2,'Em'),(7,2,'Bdim'),
                                    (5,3,'G7'),(6,3,'Am7'),(7,3,'Bm7b5')):
            chord=Chord(4,1,root,jumps)
            self.assertEqual(conventional_base_label(chord),expected)
            self.assertEqual(decode_conventional_base_label(expected),chord.classes)
    def test_conventional_complex_chord_falls_back_to_absolute_list(self):
        chord=Chord(4,1,6,6)
        self.assertTrue(conventional_base_label(chord).startswith('N['))
        self.assertEqual(decode_conventional_base_label(conventional_base_label(chord)),chord.classes)
    def test_conventional_label_by_itself_lacks_omission_intent(self):
        a,b=example_pairs()['omitted_seventh_vs_triad']
        self.assertNotEqual(conventional_base_label(a.base),conventional_base_label(b.base))
        self.assertEqual(a.registered_midi,b.registered_midi)
    def test_corrupted_conventional_symbol_rejected(self):
        c=cases()[0]
        txt=encode_full(c,'conventional_augmented')
        with self.assertRaises(ValueError):
            decode_full(txt.replace('~','m~',1),'conventional_augmented')
    def test_all_four_formats_are_full_contract_equivalent(self):
        for c in cases():
            for system in SYSTEMS:
                self.assertEqual(decode_full(encode_full(c,system),system),c)
    def test_every_encoding_retains_omission_and_doubling(self):
        for c in cases()[::17]:
            for system in SYSTEMS:
                d=decode_full(encode_full(c,system),system)
                self.assertEqual(d.omitted,c.omitted)
                self.assertEqual(d.doubles,c.doubles)
                self.assertEqual(d.voices,c.voices)
    def test_registered_and_pitch_projections_roundtrip(self):
        for c in cases()[::13]:
            for tier,expected in (('pitches',c.sounding_multiset),('registered',c.registered_midi)):
                self.assertEqual(decode_projection(encode_projection(c,tier),tier),
                                 (c.base.clock,c.base.home,expected))
    def test_malformed_absolute_midi_list_is_rejected(self):
        c=cases()[0]
        s=encode_full(c,'annotated_absolute')
        self.assertIn('M[',s)
        bad=s.replace('M[', 'M[127,', 1)
        with self.assertRaises(ValueError):decode_full(bad,'annotated_absolute')
    def test_missing_full_metadata_rejected(self):
        with self.assertRaises(ValueError):decode_full('4:1;a^2','point')
    def test_v_does_not_become_a_mode(self):
        with self.assertRaises(ValueError):decode_full('4:1;v^2!b4!o-!v0@0,1@0,2@0','point')
    def test_bad_root_and_step_rejected(self):
        for s in ('4:1;8^2!b4!o-!v0@0,1@0,2@0',
                  '4:1;iii^7!b4!o-!v0@0,1@0,2@0'):
            with self.assertRaises(ValueError):decode_full(s,'numeric' if '8' in s else 'fixed_roman')
    def test_noncanonical_omission_rejected(self):
        c=cases()[0]
        code=encode_full(c,'point').replace('!o-','!o2,1')
        with self.assertRaises(ValueError):decode_full(code,'point')
    def test_cannot_relabel_roman_as_point(self):
        c=cases()[0]
        s=encode_full(c,'fixed_roman')
        with self.assertRaises(ValueError):decode_full(s,'point')
    def test_full_absolute_includes_original_source_sidecar(self):
        c=cases()[15]
        s=encode_full(c,'annotated_absolute')
        self.assertIn('~',s)
        self.assertEqual(decode_full(s,'annotated_absolute'),c)
    def test_same_pitches_distinct_source_has_different_full_codes(self):
        a,b=example_pairs()['stack_vs_modal_range']
        for s in SYSTEMS:
            self.assertNotEqual(encode_full(a,s),encode_full(b,s))
    def test_all_seven_relative_roman_root_labels_reversible(self):
        for root in range(1,8):
            c=AuthoredChord(Chord(4,1,root,2,'default'),(),tuple(Emission(i) for i in range(3)))
            self.assertEqual(decode_full(encode_full(c,'fixed_roman'),'fixed_roman'),c)
    def test_all_12_clock_frames_and_seven_home_values(self):
        for clock,home in product(range(1,13),range(1,8)):
            c=AuthoredChord(Chord(clock,home,7,2,'default'),(),tuple(Emission(i) for i in range(3)))
            self.assertEqual(decode_full(encode_full(c,'point'),'point'),c)
    def test_different_methods_never_get_collapsed_by_full_decoder(self):
        for c in cases()[::11]:
            r=decode_full(encode_full(c,'fixed_roman'),'fixed_roman')
            self.assertEqual(r.base.method,c.base.method)
    def test_reject_unknown_system(self):
        with self.assertRaises(ValueError):encode_full(cases()[0],'nashville')
    def test_projection_rejects_uncanonical_pitch_order(self):
        with self.assertRaises(ValueError):decode_projection('4:1;P[9,0,4]','pitches')
    def test_projection_rejects_outside_midi(self):
        with self.assertRaises(ValueError):decode_projection('4:1;M[300]','registered')
    def test_full_report_counts_match(self):
        r,rows=run_report()
        self.assertEqual(r['case_count'],3024)
        self.assertEqual(r['full_information_encodings'],15120)
        self.assertEqual(len(rows),15120)
        self.assertEqual(r['shared_context_passages']['verified_full_encodings'],420)
        self.assertEqual(r['full_character_totals']['point'],r['full_character_totals']['numeric'])
        self.assertTrue(r['counterexamples']['omitted_seventh_vs_triad']['same_exact_midi'])


class TestPassages(unittest.TestCase):
    def test_single_shared_context_for_all_controls(self):
        for clock,home,system in product(range(1,13),range(1,8),SYSTEMS):
            chords=passage_cases(clock,home)
            enc=encode_passage(chords,system)
            self.assertEqual(enc.count(';'),1)
            self.assertEqual(len(decode_passage(enc,system)),6)
            self.assertEqual(decode_passage(enc,system),chords)
    def test_mixed_passage_header_not_allowed(self):
        cs=passage_cases(4,1)
        changed=replace(cs[0],base=replace(cs[0].base,clock=6))
        with self.assertRaises(ValueError):encode_passage((changed,)+cs[1:],'point')
    def test_malformed_passage_rejected(self):
        cs=passage_cases(4,1)
        s=encode_passage(cs,'point')+' '
        with self.assertRaises(ValueError):decode_passage(s,'point')
    def test_passage_requires_at_least_one_chord(self):
        with self.assertRaises(ValueError):encode_passage((),'point')
    def test_inversion_bass_derived_in_full_passage(self):
        cs=passage_cases(4,1)
        self.assertEqual(cs[2].bass_tone_index,cs[2].base.jumps)
    def test_octave_and_omission_survive_full_passage(self):
        cs=passage_cases(4,1)
        decoded=decode_passage(encode_passage(cs,'annotated_absolute'),'annotated_absolute')
        self.assertEqual(decoded[1].omitted,(2,))
        self.assertEqual(decoded[2].voices[0].octave_offset,-2)


if __name__=='__main__':
    unittest.main()
