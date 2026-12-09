"""v0.10 equality-of-information decoding, costs, and counterexamples."""
import unittest
from benchmark.equal_information_cost_v0_10 import (
    Meaning, all_meanings, chord_label, costs, decode, encode, full_census,
    sounding, transpose,
)


class EqualInformationV10Test(unittest.TestCase):
    def test_all_three_serializations_roundtrip(self):
        for e in all_meanings():
            for scheme in ('coordinate','absolute_annotated','relative_annotated','quality_annotated'):
                self.assertEqual(decode(encode(e, scheme), scheme),e)

    def test_root_ordered_sounds_agree_for_both_sizes(self):
        for e in all_meanings():
            self.assertEqual(sounding(decode(encode(e,'coordinate'),'coordinate')),
                             sounding(decode(encode(e,'absolute_annotated'),'absolute_annotated')))
            self.assertEqual(len(sounding(e)),e.jumps+1)

    def test_user_chord_example_and_distinct_perspectives(self):
        ionian=Meaning(0,6,120,9,1,2)
        lydian=Meaning(0,6,120,9,4,2)
        self.assertEqual(encode(ionian,'coordinate'),'4:6@120|6/12')
        self.assertEqual(encode(ionian,'absolute_annotated'),'4:6@120|A~12')
        self.assertEqual(encode(lydian,'coordinate'),'4:6@120|6/42')
        self.assertEqual(sounding(ionian),(9,1,4))
        self.assertEqual(sounding(ionian),sounding(lydian))

    def test_coordinate_token_stays_under_transposition(self):
        for e in all_meanings():
            for shift in (1,5,11):
                self.assertEqual(chord_label(transpose(e,shift),'coordinate'),
                                 chord_label(e,'coordinate'))
                self.assertNotEqual(chord_label(transpose(e,shift),'absolute_annotated'),
                                    chord_label(e,'absolute_annotated'))

    def test_equal_length_of_optimized_relative_baseline(self):
        for e in all_meanings():
            self.assertEqual(len(encode(e,'coordinate')),
                             len(encode(e,'relative_annotated')))

    def test_per_event_counterexamples_to_universal_length_advantage(self):
        major=Meaning(0,6,120,9,1,2)
        ocean=Meaning(1,6,120,2,1,2)
        self.assertEqual(len(encode(major,'coordinate')),len(encode(major,'absolute_annotated')))
        self.assertGreater(len(encode(ocean,'coordinate')),
                           len(encode(ocean,'absolute_annotated'))) # D natural is one glyph, offset 1 is dotted

    def test_quality_label_is_redundant_and_contextual(self):
        m=Meaning(0,6,120,9,1,2)
        self.assertEqual(encode(m,'quality_annotated'),'4:6@120|A~12')
        m2=Meaning(0,6,120,9,2,2)
        self.assertEqual(encode(m2,'quality_annotated'),'4:6@120|Am~22')
        with self.assertRaises(ValueError):
            decode('4:6@120|Am~12','quality_annotated')

    def test_parser_rejects_omitted_source_or_context(self):
        for bad in ('4:6@120|A', '4:6@120|6/12x','4:6@120|8/12',
                    '4:6@120|1/82','4:6@0120|6/12','4:6@120|6/1',
                    '4:9@120|6/12','4:6@120|3./12'):
            with self.assertRaises(ValueError, msg=bad):
                decode(bad,'coordinate')

    def test_census_full(self):
        r=full_census()
        self.assertEqual(r['unicode_codepoint_cost']['events'],14112)
        self.assertEqual(r['full_roundtrips_per_encoding'],14112)
        self.assertEqual(r['transposition_note_rewrites_for_24_events_11_keys'],264)
        self.assertEqual(r['unicode_codepoint_cost']['total_codepoints']['coordinate'],
                         r['unicode_codepoint_cost']['total_codepoints']['absolute_annotated'])


if __name__=='__main__':
    unittest.main()
