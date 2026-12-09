"""Real, source-attributed score-REDUCTION benchmarks. Not audio recognition."""
import copy
import unittest

from benchmark.real_passages_v0_15 import (
    SCORES, parse_abc_excerpt, harmonic_pcs, melody_reduction,
    chord_annotation_reduction, score_report, report,
)
from benchmark.general_chord_construction_v0_11 import set_sound, transpose
from benchmark.independent_frames_v0_14 import encode_passage, decode_passage
from benchmark.passage_stream_v0_13 import encode_passage as v13_encode
from benchmark.compact_construction_v0_12 import SCHEMES, encode as v12_encode


class RealScoresV15Test(unittest.TestCase):
    def test_expected_source_score_measure_counts(self):
        self.assertEqual({k: len(parse_abc_excerpt(s)) for k, s in SCORES.items()}, {
            'ode_to_joy_16_bars': 16,
            'amazing_grace_16_bars': 17,  # one pickup + 16 bars
            'greensleeves_8_bars': 9,    # one pickup + eight bars
        })

    def test_ode_first_two_bars_respect_d_major_key_signature(self):
        m = parse_abc_excerpt(SCORES['ode_to_joy_16_bars'])
        self.assertEqual([t.pitch_class for t in m[0].tones], [6, 6, 7, 9])
        self.assertEqual([t.pitch_class for t in m[1].tones], [9, 7, 6, 4])
        self.assertEqual([bar.duration for bar in m], [96] * 16)

    def test_rhythmic_shift_is_meter_consistent(self):
        m = parse_abc_excerpt(SCORES['ode_to_joy_16_bars'])
        bar_four = m[3]
        self.assertEqual([t.duration for t in bar_four.tones], [36, 12, 48])
        self.assertEqual(sum(t.duration for t in bar_four.tones), 96)

    def test_amazing_grace_pickup_and_last_partial_bar(self):
        m = parse_abc_excerpt(SCORES['amazing_grace_16_bars'])
        self.assertEqual(m[0].duration, 24)
        self.assertEqual(m[1].onset, 24)
        self.assertEqual(m[-1].duration, 48)
        self.assertEqual(len(m), 17)

    def test_greensleeves_chromatic_sharp_is_preserved(self):
        m = parse_abc_excerpt(SCORES['greensleeves_8_bars'])
        self.assertIn(8, [t.pitch_class for t in m[4].tones])
        self.assertEqual(score_report(SCORES['greensleeves_8_bars'])
                         ['chromatic_outside_declared_collection'], [8])
        self.assertEqual(SCORES['greensleeves_8_bars']['collection'], 0)
        self.assertEqual(SCORES['greensleeves_8_bars']['modal'], 6)

    def test_greensleeves_two_harmony_changes_in_one_bar(self):
        m = parse_abc_excerpt(SCORES['greensleeves_8_bars'])
        self.assertEqual([tag.name for tag in m[7].tags], ['F', 'E7'])
        self.assertEqual([tag.onset - m[7].onset for tag in m[7].tags], [0, 36])

    def test_chord_symbols_means_not_melody_notes(self):
        r, pcs = harmonic_pcs('E7')
        self.assertEqual(r, 4)
        self.assertEqual(pcs, frozenset({4, 8, 11, 2}))
        self.assertEqual(harmonic_pcs('Am')[1], frozenset({9, 0, 4}))
        with self.assertRaises(ValueError):
            harmonic_pcs('Xmaj9')

    def test_all_reduced_meanings_have_3_to_7_distinct_pcs(self):
        for s in SCORES.values():
            for events in (melody_reduction(s), chord_annotation_reduction(s)):
                for e in events:
                    self.assertTrue(3 <= len(set_sound(e)) <= 7)
                    self.assertIn(e.root, set_sound(e))
                    self.assertEqual(e.collection, s['collection'])
                    self.assertEqual(e.modal_center, s['modal'])
                    self.assertEqual(e.source_point, 1)

    def test_reduced_events_roundtrip_in_all_three_strong_schemes(self):
        for name, s in SCORES.items():
            for family, events in [('melody', melody_reduction(s)),
                                   ('chord_tags', chord_annotation_reduction(s))]:
                if not events:
                    continue
                for scheme in SCHEMES:
                    with self.subTest(name=name,family=family,scheme=scheme):
                        data = encode_passage(events, scheme)
                        self.assertEqual(decode_passage(data, scheme), events)
                        self.assertEqual(encode_passage(decode_passage(data, scheme), scheme), data)

    def test_v14_ties_v13_in_fixed_frames_for_real_single_pieces(self):
        for s in SCORES.values():
            for events in [melody_reduction(s), chord_annotation_reduction(s)]:
                if events:
                    for scheme in SCHEMES:
                        self.assertEqual(encode_passage(events,scheme),v13_encode(events,scheme))

    def test_v14_shorter_than_repeating_full_header_for_score_windows(self):
        for s in SCORES.values():
            for events in [melody_reduction(s), chord_annotation_reduction(s)]:
                if len(events) < 2:
                    continue
                for scheme in SCHEMES:
                    short = encode_passage(events, scheme)
                    long = '\n'.join(v12_encode(e,scheme) for e in events)
                    self.assertLess(len(short),len(long))

    def test_coordinate_relative_body_transposition_invariant_but_star_not(self):
        for s in SCORES.values():
            for events in [melody_reduction(s), chord_annotation_reduction(s)]:
                for e in events:
                    for distance in range(1,12):
                        shifted = transpose(e,distance)
                        for scheme in ('coordinate_sparse','relative_sparse'):
                            a=v12_encode(e,scheme).partition('|')[2]
                            b=v12_encode(shifted,scheme).partition('|')[2]
                            self.assertEqual(a,b)
                        a=v12_encode(e,'star_sparse').partition('|')[2]
                        b=v12_encode(shifted,'star_sparse').partition('|')[2]
                        self.assertNotEqual(a,b)

    def test_melody_reduction_cannot_recover_ordered_original_notes(self):
        score=SCORES['ode_to_joy_16_bars']
        notes = [t.pitch_class for m in parse_abc_excerpt(score) for t in m.tones]
        self.assertGreater(len(notes),len(melody_reduction(score)))
        # A reverse ordering preserves the unique note SET in this bar,
        # so a pitch-class window is not an invertible raw-melody encoding.
        first = [n.pitch_class for n in parse_abc_excerpt(score)[0].tones]
        self.assertNotEqual(first, first[::-1])
        self.assertEqual(set(first),set(first[::-1]))

    def test_source_parser_rejects_unhandled_score_symbols(self):
        mutated=copy.deepcopy(SCORES['ode_to_joy_16_bars'])
        mutated['abc']='F !trill! G A'
        with self.assertRaises(ValueError): parse_abc_excerpt(mutated)

    def test_unsupported_chord_names_are_not_silently_simplified(self):
        for label in ('sus4','C13','Fadd9','C/G'):
            with self.subTest(label=label), self.assertRaises(ValueError):
                harmonic_pcs(label)

    def test_42_events_and_informative_metadata(self):
        summary=report()
        self.assertEqual(summary['total_reduced_events'],42)
        self.assertIn('NOT full scores',summary['scope'])
        self.assertEqual(len(summary['scores']),3)
        self.assertTrue(all(not p['analyses']['melody_bar_windows']['frame_changes']['modal_only']
                            for p in summary['scores'].values()))
        self.assertTrue(all(p['source'].startswith('https://') for p in summary['scores'].values()))


if __name__ == '__main__':
    unittest.main()
