"""Cross-check v0.32 extended chord model against independently expected notes.

The first group gives concrete musical examples. The finite groups test exact
semantic round trips, register, provenance, and frame operations.
"""
import unittest
from dataclasses import replace
from itertools import product

from benchmark.extended_construction_v0_32 import (
    Chord, SHAPES, OCEAN_MAP, source_label, parse_source, encode, decode,
    verify_abs_list, cases, results, passage_cases, encode_passage, verify_passage, passage_results,
)


class TestKnownChordExamples(unittest.TestCase):
    def test_seventh_from_sol(self):
        c=Chord(4,1,5,3)
        self.assertEqual(c.points,(5,7,2,4))
        self.assertEqual(c.classes,(7,11,2,5))
        self.assertEqual(c.midi(),(67,71,74,77))
    def test_ninth_from_la(self):
        c=Chord(4,1,6,4)
        self.assertEqual(c.points,(6,1,3,5,7))
        self.assertEqual(c.classes,(9,0,4,7,11))
        self.assertEqual(c.midi(),(69,72,76,79,83))
    def test_eleventh_and_thirteenth_no_omissions(self):
        for n in (5,6):
            c=Chord(4,1,6,n)
            self.assertEqual(len(c.points),n+1)
            self.assertEqual(len(set(c.points)),n+1)
    def test_locrian_diminished(self):
        self.assertEqual(Chord(4,1,7,2).classes,(11,2,5))
    def test_de_ocean_raised_third(self):
        c=Chord(4,1,6,2,alterations=(0,1,0))
        self.assertEqual(c.classes,(9,1,4))
        self.assertEqual(c.relative_names,('La','De','Mi'))
        self.assertTrue(c.has_ocean_tone)
    def test_positive_chromatic_edit_not_always_ocean(self):
        c=Chord(4,1,3,2,alterations=(1,0,0))
        self.assertEqual(c.relative_names[0],'Fa')
        self.assertFalse(c.has_ocean_tone)
    def test_all_twelve_relative_names(self):
        self.assertEqual(len(OCEAN_MAP),12)
        self.assertEqual(len(set(OCEAN_MAP)),12)
    def test_range_and_stack_sounding_equivalent_but_declared_different(self):
        a=Chord(4,1,6,2,'stack')
        b=Chord(4,1,6,2,'range')
        self.assertEqual(a.classes,b.classes)
        self.assertEqual(a.midi(),b.midi())
        self.assertNotEqual(a,b)
        self.assertEqual(source_label(a),'a2')
        self.assertEqual(source_label(b),'a>p')
    def test_point_only_default_is_not_same_declared_tag(self):
        a=Chord(4,1,6,2,'default')
        b=Chord(4,1,6,2,'stack')
        self.assertEqual(a.classes,b.classes)
        self.assertNotEqual(a,b)
        self.assertEqual(source_label(a),'a')
    def test_inverted_closed_triad(self):
        c=Chord(4,1,6,2,voicing='close',bass_index=1)
        self.assertEqual(c.midi(),(60,64,69))
        self.assertEqual(tuple(x%12 for x in c.midi()),(0,4,9))
        self.assertEqual(set(c.classes),set(c.midi_classes))
    def test_second_inversion(self):
        c=Chord(4,1,6,2,voicing='close',bass_index=2)
        self.assertEqual(c.midi(),(64,69,72))
    def test_register_is_separate(self):
        a=Chord(4,1,6,2)
        b=Chord(4,1,6,2,register_shifts=(0,0,1))
        self.assertEqual(a.classes,b.classes)
        self.assertNotEqual(a.midi(),b.midi())
        self.assertEqual(b.midi(),(69,72,88))
    def test_extended_closed_voicing_not_assumed_stacked_register(self):
        a=Chord(4,1,6,4)
        b=Chord(4,1,6,4,voicing='close',bass_index=1)
        self.assertEqual(a.classes,b.classes)
        self.assertNotEqual(a.midi(),b.midi())


class TestFramesAndProvenance(unittest.TestCase):
    def test_home_independent(self):
        a=Chord(4,1,3,3)
        for h in range(1,8):
            self.assertEqual(replace(a,home=h).classes,a.classes)
            self.assertEqual(replace(a,home=h).midi(),a.midi())
    def test_transpose_as_star_motion(self):
        a=Chord(4,1,6,2)
        b=a.transpose(2)
        self.assertEqual(b.clock,6)
        self.assertEqual(b.classes,(11,2,6))
        self.assertEqual(b.midi(),(71,74,78))
        self.assertEqual(b.root,a.root)
        self.assertEqual(b.jumps,a.jumps)
    def test_transposition_wrap_carries_register(self):
        b=Chord(3,1,1,2)
        c=b.transpose(1)
        self.assertEqual(b.midi()[0],71)
        self.assertEqual(c.midi()[0],72)
        self.assertEqual(c.base_octave,5)
    def test_negative_transposition_wrap(self):
        a=Chord(4,1,1,3)
        lower=a.transpose(-1)
        self.assertEqual(lower.clock,3)
        self.assertEqual(lower.midi(),tuple(n-1 for n in a.midi()))
    def test_multi_steps_preserve_exact_registered_pitches(self):
        for clock,shift in product(range(1,13),range(-5,6)):
            a=Chord(clock,1,3,3)
            b=a.transpose(shift)
            self.assertEqual(b.midi(),tuple(n+shift for n in a.midi()))
            self.assertEqual(b.classes,tuple((p+shift)%12 for p in a.classes))
    def test_passive_reframe_all_twelve(self):
        a=Chord(4,1,3,2)
        for clock,home in product(range(1,13),range(1,8)):
            view=a.reframe(clock,home)
            self.assertEqual(view['star_classes'],a.classes)
            self.assertEqual(tuple((view['addresses'][i]+((clock-4)%12))%12 for i in range(3)),a.classes)
            self.assertEqual(view['home'],home)
            self.assertEqual(view['provenance'],a.method)
    def test_reframe_does_not_claim_stacked_in_new_collection(self):
        original=Chord(4,1,3,2)
        ocean_view=original.reframe(5)
        self.assertTrue(any(name in ('De','Ri','Fo','Sa','Li') for name in ocean_view['names']))
        self.assertEqual(ocean_view['star_classes'],original.classes)
    def test_close_voice_class_permutation(self):
        for root,n,i in product(range(1,8),range(2,7),range(7)):
            if i>n:continue
            c=Chord(4,1,root,n,voicing='close',bass_index=i)
            self.assertEqual(tuple(m%12 for m in c.midi()),c.midi_classes)
            self.assertEqual(sorted(c.midi_classes),sorted(c.classes))


class TestCoders(unittest.TestCase):
    def test_all_seven_mode_symbols(self):
        from benchmark.extended_construction_v0_32 import point_to_symbol
        self.assertEqual(''.join(point_to_symbol(i,'point') for i in range(1,8)),'idpyxan')
    def test_finite_all_roots_all_collections_all_shapes(self):
        for clock,home,root,jumps in product(range(1,13),range(1,8),range(1,8),range(2,7)):
            c=Chord(clock,home,root,jumps,'stack')
            for alpha in ('point','numeric'):
                self.assertEqual(decode(encode(c,alpha),alpha).signature,c.signature)
                self.assertEqual(decode(encode(c,alpha,True),alpha,True),c)
    def test_all_49_modal_ranges_all_collections(self):
        for clock,root,endpoint in product(range(1,13),range(1,8),range(1,8)):
            from benchmark.point_and_range_v0_31 import jumps_from_endpoints
            c=Chord(clock,1,root,jumps_from_endpoints(root,endpoint),'range')
            self.assertEqual(decode(encode(c)).signature,c.signature)
    def test_full_provenance_roundtrip_corpus(self):
        for c in cases():
            for alpha in ('point','numeric'):
                self.assertEqual(decode(encode(c,alpha,True),alpha,True),c)
    def test_abs_note_list_has_same_tier_information(self):
        for c in cases()[::19]:
            for tier in ('sound','source','registered'):
                self.assertTrue(verify_abs_list(c,tier).startswith(f'{c.clock}:{c.home};'))
    def test_invalid_symbols(self):
        for s in ('v2','p7','y>x{8:+1}','p2{1:+3}','a2{1:0}','a2{1:+1,1:-1}',
                  'a2{}','4:3;p2','p2/1'):
            with self.assertRaises(ValueError):parse_source(s)
    def test_wrong_mode_alphabet(self):
        with self.assertRaises(ValueError): parse_source('p2','numeric')
        with self.assertRaises(ValueError): parse_source('32','point')
    def test_invalid_context(self):
        for s in ('0:1;p','4:8;p','4:1;p2@4s0[0,0,0]'):
            with self.assertRaises(ValueError):decode(s)
    def test_noncanonical_close_and_octave_mods(self):
        with self.assertRaises(ValueError):Chord(4,1,6,2,voicing='close',register_shifts=(1,0,0))
    def test_registered_decode_missing_suffix(self):
        with self.assertRaises(ValueError):decode('4:1;p2',registered=True)
    def test_invalid_inversion(self):
        with self.assertRaises(ValueError):Chord(4,1,6,2,voicing='close',bass_index=3)
    def test_model_rejects_unbounded_jump_counts(self):
        with self.assertRaises(ValueError):Chord(4,1,6,7)
    def test_passages_have_one_shared_header_and_information_parity(self):
        for clock,home in product(range(1,13),range(1,8)):
            cs=passage_cases(clock,home)
            for tier,system in product(('sound','source','registered'),
                                       ('point','numeric','abs_note_list')):
                code=verify_passage(cs,system,tier)
                self.assertEqual(code.count(';'),1)
                self.assertEqual(code.count(' '),7)
    def test_passage_requires_same_section(self):
        cs=passage_cases(4,1)
        with self.assertRaises(ValueError):
            encode_passage(cs[:-1]+(replace(cs[-1],clock=5),))
    def test_passage_count(self):
        result=passage_results()
        self.assertEqual(result['verified_passage_encodings'],756)
        self.assertEqual(result['headers_per_encoding'],1)
        self.assertEqual(result['character_totals']['registered']['point'],
                         result['character_totals']['registered']['numeric'])

    def test_full_benchmark_checks(self):
        report,rows=results()
        self.assertEqual(len(rows),report['encoding_checks'])
        self.assertEqual(report['case_count'],len(cases()))
        self.assertGreater(report['cases_with_ocean_sounding_tone'],0)
        self.assertEqual(report['character_totals']['source']['point'],report['character_totals']['source']['numeric'])


if __name__=='__main__':unittest.main()
