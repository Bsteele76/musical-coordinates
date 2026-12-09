"""v0.11: independent semantic checks of authored steps, sounding notes and context."""
import unittest
from math import comb
from benchmark.general_chord_construction_v0_11 import (
    Meaning, StepPitch, canonical_from_notes, encode, decode, ordered_sound,
    set_sound, template_offset, realize_tone, alteration_for,
    source_relative_instructions, signed_pc, transpose, rooted_sets,verify_census,
)


class GeneralChordConstructionV11Test(unittest.TestCase):
    def test_every_source_and_every_rooted_three_to_seven_note_set(self):
        n = 0
        for notes,root in rooted_sets():
            for source in range(1,8):
                m=canonical_from_notes(0,6,root,notes,source)
                self.assertEqual(set_sound(m),notes)
                # Interpret each step+alteration independently from its root.
                actual=tuple(realize_tone(root,source,step,diff)
                             for step,diff in source_relative_instructions(m))
                self.assertEqual(actual,tuple(e.pitch for e in m.extra))
                n+=1
        self.assertEqual(n,123816)

    def test_all_84_independent_contexts(self):
        notes=frozenset((0,1,3,7,9))
        for collection in range(12):
            for modal in range(1,8):
                for source in range(1,8):
                    m=canonical_from_notes(collection,modal,9,notes,source,240,96)
                    for kind in ('coordinate','star_annotated','relative_annotated'):
                        self.assertEqual(decode(encode(m,kind),kind),m)
                        self.assertEqual(set_sound(decode(encode(m,kind),kind)),notes)

    def test_signed_steps_can_be_authored_independently(self):
        m=Meaning(0,6,120,48,9,4,(StepPitch(-1,1),StepPitch(5,4)))
        self.assertEqual(ordered_sound(m),(9,1,4))
        for kind in ('coordinate','star_annotated','relative_annotated'):
            self.assertEqual(decode(encode(m,kind),kind),m)
        standard=canonical_from_notes(0,6,9,(9,1,4),4)
        self.assertNotEqual(m,standard)
        self.assertEqual(set_sound(m),set_sound(standard))

    def test_one_sounding_chord_two_distinct_declared_sources(self):
        a=canonical_from_notes(0,6,9,(9,1,4),1)
        b=canonical_from_notes(0,6,9,(9,1,4),4)
        self.assertEqual(encode(a),'4:6@120+48|6/1[2:+0,4:+0]')
        self.assertEqual(encode(b),'4:6@120+48|6/4[2:+0,4:+0]')
        self.assertNotEqual(a,b)
        self.assertEqual(ordered_sound(a),ordered_sound(b))

    def test_signed_chromatic_adjustments_cover_all_12(self):
        for source in range(1,8):
            for root in range(12):
                for step in range(-7,15):
                    for target in range(12):
                        d=alteration_for(root,source,step,target)
                        self.assertGreaterEqual(d,-6)
                        self.assertLessEqual(d,5)
                        self.assertEqual(realize_tone(root,source,step,d),target)

    def test_scaffold_steps_wrap_after_seven_points(self):
        for source in range(1,8):
            for step in range(-13,14):
                self.assertEqual(template_offset(source,step+7),template_offset(source,step))
                self.assertEqual(template_offset(source,step-7),template_offset(source,step))

    def test_transposition_preserves_relative_instruction(self):
        for source in range(1,8):
            m=canonical_from_notes(0,6,2,(0,1,2,4,7),source)
            for amount in range(-12,13):
                t=transpose(m,amount)
                self.assertEqual(source_relative_instructions(t),source_relative_instructions(m))
                self.assertEqual((t.root-t.collection)%12,(m.root-m.collection)%12)
                self.assertEqual(set_sound(t),frozenset((p+amount)%12 for p in set_sound(m)))

    def test_arbitrary_chromatic_cluster_and_minimum_maximum_sizes(self):
        for notes,root in [(set((0,1,2)),0),(set(range(7)),3),
                           (set((1,4,8)),8),(set((0,1,2,3,5,7,11)),5)]:
            for source in range(1,8):
                m=canonical_from_notes(11,1,root,notes,source)
                self.assertEqual(set_sound(decode(encode(m))),frozenset(notes))

    def test_noncanonical_or_incomplete_packets_rejected(self):
        valid=encode(canonical_from_notes(0,6,9,(9,1,4),1))
        for bad in (valid.replace('4:6','4:9'),valid.replace('[2:+0,4:+0]','[2:0,4:0]'),
                    valid.replace('6/1','6/8'),valid.replace('+48','+00'),
                    valid.replace('2:+0','02:+0'),valid.replace('4:+0','4:+12'),
                    valid.replace('6/1','A/1'),valid.replace('120','0120'),
                    valid.replace('[2:+0,4:+0]','[2:+0,4:+0,4:+0]'),
                    '4:6|6/1[2:+0,4:+0]'):
            with self.assertRaises(ValueError,msg=bad):
                decode(bad)
        # A one-semitone change is a VALID new authored construction, not malformed syntax.
        changed = decode(valid.replace('2:+0','2:+1'))
        self.assertNotEqual(changed, decode(valid))
        with self.assertRaises(ValueError):
            canonical_from_notes(0,6,9,(9,1),1)
        with self.assertRaises(ValueError):
            canonical_from_notes(0,6,9,(0,1,4),1)
        with self.assertRaises(ValueError):
            Meaning(0,6,120,48,9,1,(StepPitch(2,9),))

    def test_cardinality_arithmetic(self):
        self.assertEqual(sum(n*comb(12,n) for n in range(3,8)),17688)
        self.assertEqual(sum(n*comb(12,n) for n in range(3,8))*7,123816)
        self.assertEqual(sum(n*comb(12,n) for n in range(3,8))*7*84,10400544)

    def test_full_one_context_census(self):
        report=verify_census()
        self.assertEqual(report['source_selected_cases_exhaustively_parsed_at_one_context'],123816)
        self.assertEqual(report['contextual_cases_from_count_only'],10400544)
        self.assertEqual(len(report['A_major_from_two_source_perspectives']),2)


if __name__=='__main__':
    unittest.main()
