"""v0.12: arbitrary authored steps, lossless text and fair cost baselines."""
import unittest
from math import comb
from benchmark.compact_construction_v0_12 import (
    encode, decode, body, header, sparse_stream, decode_stream,
    canonical_census, totals_for_items, SCHEMES,
)
from benchmark.general_chord_construction_v0_11 import (
    Meaning, StepPitch, canonical_from_notes, ordered_sound, set_sound,
    rooted_sets, transpose, encode as previous_encode,
)


class CompactConstructionV12Test(unittest.TestCase):
    def test_short_ordinary_two_sources_same_sound(self):
        a=canonical_from_notes(0,6,9,{9,1,4},1)
        b=canonical_from_notes(0,6,9,{9,1,4},4)
        self.assertEqual(encode(a),'4:6@120+48|6/12')
        self.assertEqual(encode(b),'4:6@120+48|6/42')
        self.assertEqual(set_sound(a),set_sound(b))
        self.assertNotEqual(a,b)
        for kind in SCHEMES:
            self.assertEqual(decode(encode(a,kind),kind),a)
            self.assertEqual(decode(encode(b,kind),kind),b)

    def test_an_altered_triad_preserves_authored_intent(self):
        a=Meaning(0,6,120,48,9,1,(StepPitch(2,0),StepPitch(4,4)))
        self.assertEqual(encode(a),'4:6@120+48|6/12(-1)')
        # The spelling above is the shortest canonical option; zero-alteration
        # second tone is inferred, never silently dropped from the meaning.
        self.assertEqual(ordered_sound(decode(encode(a))),(9,0,4))

    def test_out_of_order_author_steps_roundtrip(self):
        a=Meaning(0,6,360,24,9,4,(StepPitch(-1,1),StepPitch(5,4),StepPitch(14,7)))
        for kind in SCHEMES:
            text=encode(a,kind)
            self.assertEqual(decode(text,kind),a)
            self.assertEqual(encode(decode(text,kind),kind),text)
        altered=Meaning(0,6,360,24,9,4,(StepPitch(6,1),StepPitch(5,4),StepPitch(14,7)))
        self.assertEqual(set_sound(a),set_sound(altered))
        self.assertNotEqual(encode(a),encode(altered))

    def test_all_independent_contexts_and_source_points(self):
        notes={0,1,3,7,9}
        for col in range(12):
            for mode in range(1,8):
                for root in notes:
                    for source in range(1,8):
                        m=canonical_from_notes(col,mode,root,notes,source,240,96)
                        for scheme in SCHEMES:
                            self.assertEqual(decode(encode(m,scheme),scheme),m)

    def test_all_possible_positions_and_zero_alterations(self):
        # End-of-list step overrides, including an explicitly authored step 0.
        variants=[
            (StepPitch(2,1),StepPitch(4,4),StepPitch(6,7)),
            (StepPitch(2,1),StepPitch(0,4),StepPitch(6,7)),
            (StepPitch(-99,1),StepPitch(4,4),StepPitch(99,7)),
        ]
        for tones in variants:
            for source in range(1,8):
                m=Meaning(0,6,0,1,9,source,tones)
                for scheme in SCHEMES:
                    self.assertEqual(decode(encode(m,scheme),scheme),m)

    def test_reject_missing_fields_or_noncanonical_overrides(self):
        m=canonical_from_notes(0,6,9,{9,1,4},1)
        s=encode(m)
        for bad in (
            s+'{}',s+'(0)',s+'{1=+0}',s+'{1@2}',s+'{2@4}',
            s+'{1=-7}',s+'{1=+6}',s+'{3=-1}',s+'{1=-1,1=+1}',
            s+'{2=+1,1=-1}',s+'{01=-1}',s+'{1=1}',
            s+'(0,0)',s+'(0,+0)',s+'(+1,0)',s+'(@2)',
            s+'(@101)',s+'(@3:+0)',s+'(@-00)',
            s.replace('4:6','4:8'),s.replace('120','0120'),
            s.replace('+48','+00'),s.replace('6/12','6/112'),
            s.replace('6/12','A/12'),
        ):
            with self.subTest(bad=bad),self.assertRaises(ValueError):
                decode(bad)
        with self.assertRaises(ValueError):
            decode(s,'star_sparse')

    def test_no_invented_noncanonical_shortcuts(self):
        # The notation is root/source/count, not a positional melody token.
        m=canonical_from_notes(0,6,9,{9,1,4},1)
        self.assertNotEqual(encode(m),previous_encode(m,'coordinate'))
        self.assertEqual(decode(encode(m)),m)

    def test_chromatic_transposition_same_relative_chord_body(self):
        m=Meaning(0,6,120,48,9,4,(StepPitch(7,1),StepPitch(-1,4)))
        for delta in range(-24,25):
            moved=transpose(m,delta)
            self.assertEqual(body(moved),body(m))
            self.assertEqual(decode(encode(moved)),moved)
            self.assertEqual(set_sound(moved),frozenset((p+delta)%12 for p in set_sound(m)))
        self.assertNotEqual(body(m,'star_sparse'),body(transpose(m,1),'star_sparse'))

    def test_shared_header_stream_lossless_and_comparable(self):
        events=[canonical_from_notes(0,6,9,{9,1,4},source,onset=120+24*i,duration=12)
                for i,source in enumerate((1,4,1,4,1,4))]
        for scheme in SCHEMES:
            text=sparse_stream(events,scheme)
            self.assertEqual(decode_stream(text,scheme),events)
            self.assertLess(len(text),sum(len(encode(ev,scheme))+1 for ev in events))
        self.assertEqual(len(sparse_stream(events)),len(sparse_stream(events,'star_sparse')))
        with self.assertRaises(ValueError):
            sparse_stream([events[0],transpose(events[1],1)])
        with self.assertRaises(ValueError):
            decode_stream('4:6|@120+12|6/12\n', 'coordinate_sparse')

    def test_all_distinct_pitch_classes_are_eligible(self):
        # Full 12-class case is supported, though the census is size 3..7.
        for root in range(12):
            m=Meaning(0,6,0,1,root,1,
                  tuple(StepPitch(2*i,(root+i)%12) for i in range(1,12)))
            self.assertEqual(len(set_sound(decode(encode(m)))),12)
        single=Meaning(0,6,0,1,9,1,())
        self.assertEqual(decode(encode(single)),single)

    def test_optimization_does_not_erase_the_time_fields(self):
        a=canonical_from_notes(0,6,9,{9,1,4},1,onset=0,duration=5)
        b=canonical_from_notes(0,6,9,{9,1,4},1,onset=1,duration=5)
        self.assertNotEqual(encode(a),encode(b))

    def test_full_census_and_no_biased_strawman(self):
        report=canonical_census()
        corpus=report['canonical_corpus_C_collection_La_mode_onset120_duration48']
        self.assertEqual(corpus['events'],123816)
        costs=corpus['total_codepoints']
        self.assertEqual(costs['coordinate_sparse'],costs['star_sparse'])
        self.assertEqual(costs['coordinate_sparse'],costs['relative_sparse'])
        self.assertLess(costs['coordinate_sparse'],costs['coordinate_full_v11'])
        self.assertLess(costs['coordinate_sparse'],costs['star_full_v11'])
        self.assertEqual(report['possible_context_variants_by_independent_12x7_factor'],10400544)


if __name__=='__main__':
    unittest.main()
