"""Finite cross-checks for semantic equivalence (v0.7)."""
import unittest
import csv
from pathlib import Path
from benchmark.semantic_equivalence import (
    StandardMeaning, standard_cases, coordinate_pitches, conventional_pitches,
    contextual_quality_label, bare_quality_label, decode_full_standard_family,
    two_constructions_same_sound, verify,
)


class SemanticEquivalenceTests(unittest.TestCase):
    def test_all_168_root_ordered_pitch_class_sequences(self):
        for case in standard_cases():
            with self.subTest(case=case):
                self.assertEqual(coordinate_pitches(case), conventional_pitches(case))

    def test_full_contextual_labels_round_trip(self):
        codes = {contextual_quality_label(case) for case in standard_cases()}
        self.assertEqual(len(codes), 168)
        for case in standard_cases():
            self.assertEqual(decode_full_standard_family(contextual_quality_label(case)), case)

    def test_parent_context_is_not_in_bare_quality_label(self):
        d_minor_in_C = StandardMeaning(0, 1, False)
        d_minor_in_F = StandardMeaning(5, 5, False)
        self.assertNotEqual(d_minor_in_C, d_minor_in_F)
        self.assertEqual(bare_quality_label(d_minor_in_C), bare_quality_label(d_minor_in_F))
        self.assertEqual(bare_quality_label(d_minor_in_C), (2, 'min'))

    def test_distinct_constructions_can_share_sounding_pitches(self):
        altered, parallel = two_constructions_same_sound()
        self.assertEqual(altered, parallel)
        self.assertEqual(altered, (9, 1, 4))

    def test_out_of_family_code_rejected(self):
        with self.assertRaises(ValueError):
            decode_full_standard_family((0, 1, 'maj'))
        with self.assertRaises(ValueError):
            decode_full_standard_family((0, 0, 'nonsense'))

    def test_frozen_census_is_exactly_our_standard_family(self):
        csv_path = Path(__file__).resolve().parents[1] / 'benchmark' / 'v5_factorial_all_168_chords.csv'
        with csv_path.open(newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        observed = set()
        for row in rows:
            clock, root, jumps = int(row['clock']), int(row['root']), int(row['jumps'])
            self.assertIn(jumps, (2, 3))
            case = StandardMeaning((clock - 4) % 12, root - 1, jumps == 3)
            self.assertEqual(coordinate_pitches(case), conventional_pitches(case))
            observed.add(case)
        self.assertEqual(len(rows), 168)
        self.assertEqual(observed, set(standard_cases()))

    def test_summary(self):
        report = verify()
        self.assertEqual(report['standard_cases'], 168)
        self.assertEqual(report['contextual_round_trips'], 168)


if __name__ == '__main__':
    unittest.main()
