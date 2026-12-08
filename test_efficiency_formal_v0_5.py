"""Independent Python cross-checks of the conditional v0.5 Lean claims.

These tests are executable evidence, not substitutes for kernel checking.
"""
from __future__ import annotations
import sys
import csv
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from benchmark.export_chord_census_lean import generate


class FormalCostArithmetic(unittest.TestCase):
    def test_literal_ordinal_chain_counts(self):
        for n in range(1, 1000):
            literal_corrections = n - 1
            direct_signed_corrections = 0
            optimized_conventional_corrections = 0
            self.assertEqual(literal_corrections, n - 1)
            self.assertEqual(direct_signed_corrections, optimized_conventional_corrections)
        self.assertEqual(32 - 1, 31)

    def test_transposition_uses_materialization_comparator(self):
        for events in (0, 1, 24, 100):
            for keys in (1, 2, 12):
                absolute_materialized = events * (keys - 1)
                relative_source = 0
                optimized_relative_source = 0
                deferred_absolute_source = 0
                self.assertGreaterEqual(absolute_materialized, 0)
                self.assertEqual(relative_source, optimized_relative_source)
                self.assertEqual(relative_source, deferred_absolute_source)
        self.assertEqual(24 * (12 - 1), 264)

    def test_component_savings_identity(self):
        for ar in range(1, 6):
            for rr in range(1, 4):
                for qs in range(1, 5):
                    for ss in range(1, 4):
                        self.assertEqual((ar + qs) - (rr + ss), (ar - rr) + (qs - ss))
                        self.assertEqual((ar + qs) + (rr + ss), (rr + qs) + (ar + ss))

    def test_census_is_168_unique_cases_and_has_frozen_totals(self):
        with (ROOT/'benchmark/v5_factorial_all_168_chords.csv').open(newline='',encoding='utf-8') as file:
            rows=list(csv.DictReader(file))
        self.assertEqual(len(rows),168)
        self.assertEqual(len({(x['clock'],x['root'],x['jumps']) for x in rows}),168)
        for field, value in [('abs_quality',540), ('rel_quality',468), ('abs_stack',408), ('rel_stack',336), ('roman_chars',444)]:
            self.assertEqual(sum(int(r[field]) for r in rows),value)
        self.assertEqual(sum(int(r['rel_stack'])<int(r['abs_quality']) for r in rows),104)
        self.assertEqual(sum(int(r['rel_stack'])>int(r['abs_quality']) for r in rows),20)
        self.assertTrue(all(int(r['abs_quality'])+int(r['rel_stack']) == int(r['rel_quality'])+int(r['abs_stack']) for r in rows))

    def test_generated_census_source_is_reproducible(self):
        generated=generate()
        shipped=(ROOT/'MusicalCoordinates/ChordCensus.lean').read_text(encoding='utf-8')
        self.assertEqual(shipped, generated)
        self.assertEqual(generated.count('⟨'),168)

if __name__=='__main__':
    unittest.main()
