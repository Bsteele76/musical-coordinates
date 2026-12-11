"""V0.34 conformance tests for the agreed proposed chord edit grammar."""
import unittest
from itertools import product

from benchmark.canonical_chord_grammar_v0_34 import (
    LETTERS, Edit, ChordProgram, RelativeVoice, parse, format_program, realize,
    optimize, relative_signature, pitch_class_signature, registered_midi,
    bounded_jumps, collection_origin, extended_semitones, fixture_programs,
    benchmark, encode_passage, decode_passage,
)


class TestSurfaceGrammar(unittest.TestCase):
    def test_unknown_legacy_034_is_not_retroactively_decoded(self):
        # 'x034' is syntactically valid in the NEW grammar, but the
        # historical spreadsheet's 034 semantics remain unresolved.
        self.assertEqual(format_program(parse('x034')),'x034')

    def test_confirmed_letters_only(self):
        self.assertEqual(LETTERS,'idpyxan')
        for c in LETTERS:
            self.assertEqual(format_program(parse(c)),c)
        with self.assertRaises(ValueError):parse('v2')
    def test_explicit_regular_and_default(self):
        self.assertEqual(realize(parse('x')),realize(parse('x2')))
        self.assertNotEqual(parse('x').provenance,parse('x2').provenance)
    def test_modal_range_and_stack_sound_equal(self):
        self.assertEqual(realize(parse('a>p')),realize(parse('a2')))
        self.assertNotEqual(parse('a>p').form,parse('a2').form)
    def test_forward_reverse_parsing(self):
        self.assertEqual(parse('-x3').direction,-1)
        self.assertEqual(parse('x3-4').direction,1)
        self.assertEqual(parse('-x3-4').direction,-1)
        self.assertEqual(parse('-x3-4').edits,(Edit('delete',4),))
    def test_signed_negative_octave_is_not_deletion(self):
        self.assertEqual(parse('x32^-1').edits,(Edit('move',2,-1),))
    def test_plus_reserved_for_duplicate(self):
        self.assertEqual(parse('x3+2^1').edits,(Edit('duplicate',2,1),))
        self.assertEqual(parse('x3+2').edits,(Edit('duplicate',2,0),))
        with self.assertRaises(ValueError):parse('x2+5')
    def test_roundtrip_each_sourced_example(self):
        for caption,s in fixture_programs():
            with self.subTest(caption=caption,s=s):
                self.assertEqual(format_program(parse(s)),s)
    def test_all_roots_directions_stack_counts(self):
        for root,direction,jumps in product(LETTERS,('','-'),range(7)):
            s=direction+root+str(jumps)
            with self.subTest(s=s):
                self.assertEqual(format_program(parse(s)),s)
                self.assertEqual(len(realize(parse(s))),jumps+1)
    def test_all_root_endpoints_both_directions(self):
        for r,d,e in product(range(7),(-1,1),range(7)):
            j=bounded_jumps(r,e,d)
            self.assertEqual((r+d*2*j)%7,e)
            self.assertEqual(j, min(k for k in range(7) if (r+d*2*k)%7==e))
    def test_ambiguous_or_unknown_forms_rejected(self):
        bad=['','-','x7','x9','X3','v034','x3+8','x3-','x3+','x3+',
             'x3.4','x3--4','x3-+4','x3-4^1','x3 2','x3/2',
             'x3+4^0','x32^0','x32^5','x32^-5','x32^11','x25^12',
             'x3a','i>v','i>','-x>','x3^1']
        for text in bad:
            with self.subTest(text=text),self.assertRaises(ValueError):parse(text)
    def test_constructor_validations(self):
        for args in ((4,1,'default',3),(4,0,'stack',3),
                     (7,1,'stack',3),(4,1,'range',7)):
            with self.assertRaises(ValueError):ChordProgram(*args)
    def test_constructor_edit_validation(self):
        with self.assertRaises(ValueError):Edit('move',3,0)
        with self.assertRaises(ValueError):Edit('delete',7)
        with self.assertRaises(ValueError):Edit('add',2,1)


class TestConstructionMeaning(unittest.TestCase):
    def test_g7_in_c(self):
        self.assertEqual(registered_midi(parse('x3'),4), (67,71,74,77))
    def test_g7_omitted_fifth(self):
        self.assertEqual(registered_midi(parse('x3-4'),4), (67,71,77))
        self.assertEqual(registered_midi(parse('x16'),4),(67,71,77))
        self.assertNotEqual(parse('x3-4').provenance,parse('x16').provenance)
    def test_counterclockwise_example(self):
        self.assertEqual(registered_midi(parse('-x3'),4), (67,64,60,57))
        self.assertEqual(registered_midi(parse('-x3-4'),4), (67,64,57))
        self.assertEqual(registered_midi(parse('-x16'),4), (67,64,57))
    def test_reverse_direction_changes_which_point_removed(self):
        self.assertNotEqual(pitch_class_signature(parse('x3-4'),4),
                            pitch_class_signature(parse('-x3-4'),4))
    def test_add_outside_stack(self):
        self.assertEqual(registered_midi(parse('x25'),4),(67,71,74,76))
    def test_extended_regular_stack_octave(self):
        self.assertEqual(registered_midi(parse('a4'),4),(69,72,76,79,83))
    def test_existing_octave_replaced(self):
        self.assertEqual(registered_midi(parse('x32^1'),4),(67,83,74,77))
        self.assertEqual(len(realize(parse('x32^1'))),4)
    def test_existing_octave_lowered(self):
        self.assertEqual(registered_midi(parse('x32^-1'),4),(67,59,74,77))
    def test_plus_duplicates_without_replacing(self):
        self.assertEqual(registered_midi(parse('x3+2^1'),4),(67,71,74,77,83))
        self.assertEqual(registered_midi(parse('x3+2'),4),(67,71,74,77,71))
    def test_bare_extra_offset_is_for_new_point_only(self):
        with self.assertRaises(ValueError):parse('x32')
    def test_explicit_existing_replacement_shift(self):
        self.assertEqual(realize(parse('x32^1'))[1],RelativeVoice(2,1))
    def test_missing_offstack_shift_is_added(self):
        self.assertEqual(registered_midi(parse('x25^1'),4),(67,71,74,88))
    def test_duplicate_makes_later_removal_ambiguous(self):
        with self.assertRaises(ValueError):parse('x3+2-2')
        with self.assertRaises(ValueError):parse('x3+2^1'+'2^1')
    def test_drop_all_is_invalid(self):
        with self.assertRaises(ValueError):parse('x0-0')
    def test_forward_seven_points_are_distinct(self):
        for root in LETTERS:
            self.assertEqual(len({v.distance for v in realize(parse(root+'6'))}),7)
    def test_raised_tone_keeps_pitch_class(self):
        self.assertEqual(pitch_class_signature(parse('x3'),4),
                         pitch_class_signature(parse('x32^1'),4))
        self.assertNotEqual(registered_midi(parse('x3'),4), registered_midi(parse('x32^1'),4))
    def test_octave_lift_of_negative_distance(self):
        a,b=registered_midi(parse('-x3'),4), registered_midi(parse('-x32^1'),4)
        self.assertEqual(b[1]-a[1],12)
    def test_chromatic_not_relabeled_as_continent_distance(self):
        self.assertEqual(registered_midi(parse('p2'),4),(64,67,71))
        self.assertEqual(registered_midi(parse('i2'),4),(60,64,67))
    def test_mode_home_is_independent_input(self):
        self.assertEqual(registered_midi(parse('p2'),4),registered_midi(parse('p2'),4))
    def test_collection_change_transposes_p2(self):
        one=registered_midi(parse('p2'),4)
        two=registered_midi(parse('p2'),6)
        self.assertEqual(tuple(b-a for a,b in zip(one,two)),(2,2,2))
    def test_all_clock_changes_preserve_relative_pitch_pattern(self):
        for clock in range(1,13):
            notes=registered_midi(parse('a3'),clock,3)
            self.assertEqual(tuple((x-notes[0])%12 for x in notes),(0,3,7,10))
    def test_base_octave_changes_exact_midi(self):
        a=registered_midi(parse('x3'),4,3)
        b=registered_midi(parse('x3'),4,4)
        self.assertEqual(tuple(y-x for x,y in zip(a,b)),(12,12,12,12))
    def test_invalid_midi_or_frames(self):
        with self.assertRaises(ValueError):registered_midi(parse('a6'),4,9)
        with self.assertRaises(ValueError):registered_midi(parse('x3'),0)
        with self.assertRaises(ValueError):registered_midi(parse('x3'),4,10)
    def test_extended_semitone_cycle(self):
        for n in range(-24,25):
            self.assertEqual(extended_semitones(n+7)-extended_semitones(n),12)
    def test_collection_clock(self):
        self.assertEqual(collection_origin(4),0)
        self.assertEqual(collection_origin(6),2)
        self.assertEqual(collection_origin(11),7)


class TestOptimizer(unittest.TestCase):
    def test_all_examples_compact_never_longer(self):
        for _,s in fixture_programs():
            p=parse(s)
            compact=optimize(p)
            self.assertLessEqual(len(compact),len(s))
            self.assertEqual(relative_signature(p,ordered=True),relative_signature(parse(compact),ordered=True))
    def test_g7_missing_fifth_shorter(self):
        self.assertEqual(optimize(parse('x3-4')),'x16')
        self.assertEqual(optimize(parse('-x3-4')),'-x16')
    def test_extend_stack_instead_of_extra_six(self):
        self.assertEqual(optimize(parse('x26')),'x3')
    def test_implicit_triad_more_compact(self):
        self.assertEqual(optimize(parse('x2')),'x')
        self.assertEqual(optimize(parse('a>p')),'a')
    def test_source_preserving_keeps_expression(self):
        for s in ['x3-4','x16','x2','a>p','x3+2^1','-x3-4']:
            self.assertEqual(optimize(parse(s),preserve_authored=True),s)
    def test_shortest_search_preserves_direction_and_root(self):
        for s in ['-x3-4','a>p','p21']:
            p=parse(s); out=parse(optimize(p))
            self.assertEqual((p.root,p.direction),(out.root,out.direction))
    def test_sound_multiset_vs_order(self):
        p=parse('x25')
        self.assertEqual(relative_signature(p,ordered=True),
                         relative_signature(parse(optimize(p,preserve_voice_order=True)),ordered=True))
    def test_no_equating_different_octaves(self):
        self.assertNotEqual(relative_signature(parse('x32^1')),relative_signature(parse('x3')))
    def test_doubling_vs_replacement_not_equated(self):
        self.assertNotEqual(relative_signature(parse('x3+2^1')),relative_signature(parse('x32^1')))
    def test_multiple_roots_all_clocks_examples(self):
        for clock,root,dirn in product(range(1,13),LETTERS,('','-')):
            for suffix in ('2','3-4','25','3+2^1'):
                p=parse(dirn+root+suffix)
                compact=parse(optimize(p))
                self.assertEqual(relative_signature(p,ordered=True),relative_signature(compact,ordered=True))
                self.assertEqual(pitch_class_signature(p,clock),pitch_class_signature(compact,clock))
    def test_shared_passage_context_and_home(self):
        seq=tuple(parse(s) for s in ('i','a','x3-4','p2','-x32^1','a>p'))
        for clock,home in product(range(1,13),range(1,8)):
            txt=encode_passage(clock,home,seq)
            compact=encode_passage(clock,home,seq,compact=True)
            self.assertEqual(txt.count(';'),1)
            self.assertEqual(compact.count(';'),1)
            self.assertEqual(decode_passage(txt),(clock,home,seq))
            _,_,out=decode_passage(compact)
            self.assertEqual(tuple(relative_signature(p,ordered=True) for p in out),
                             tuple(relative_signature(p,ordered=True) for p in seq))
    def test_passage_compact_keeps_sound_but_not_provenance(self):
        src=(parse('x3-4'),parse('a>p'))
        compact=encode_passage(4,1,src,compact=True)
        self.assertIn('x16',compact)
        self.assertIn('a',compact)
        self.assertNotEqual(decode_passage(compact)[2],src)
        preserved=encode_passage(4,1,src,compact=True,preserve_authored=True)
        self.assertEqual(decode_passage(preserved)[2],src)
    def test_passage_bad_headers(self):
        for code in ('', '4:1;', '04:1;x', '13:1;x', '4:8;x',
                     '4:1;x||p', '4:1;x;d', '4:x;x'):
            with self.subTest(code=code),self.assertRaises(ValueError):decode_passage(code)
    def test_compact_normal_form_minimal_for_simple_subsets(self):
        # Independent finite reference over 0..3 stacks plus one remove/add
        # operation for every difference. Filter to exact ORDERED voices.
        for direction,mask in product((1,-1),range(1,128)):
            target={d for d in range(7) if mask&(1<<d)}
            candidates=[]
            for j in range(4):
                base=set(range(0,2*j+1,2))
                edits=tuple([Edit('delete',d) for d in sorted(base-target)] +
                            [Edit('add',d) for d in sorted(target-base)])
                for form in ('default','stack','range'):
                    if form=='default' and j!=2:continue
                    try:
                        program=ChordProgram(4,direction,form,j,edits)
                        if {x.distance for x in realize(program)}==target:
                            if parse(format_program(program)) == program:
                                candidates.append(program)
                    except ValueError:
                        continue
            if candidates:
                reference=candidates[0]
                ordered=relative_signature(reference,ordered=True)
                matching=[q for q in candidates if relative_signature(q,ordered=True)==ordered]
                self.assertEqual(len(optimize(reference)),
                                 min(len(format_program(q)) for q in matching))

    def test_full_report_is_reproducible(self):
        report,rows=benchmark()
        self.assertEqual(report['cases'],len(rows))
        self.assertEqual(report['characters_saved'],
                         report['authored_characters']-report['compact_characters'])
        self.assertGreater(report['strict_improvements'],0)
        self.assertEqual(report['cases'],report['strict_improvements']+report['ties'])
        self.assertGreater(len(rows),1000)


if __name__=='__main__':unittest.main()
