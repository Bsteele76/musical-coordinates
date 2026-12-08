"""GitHub CI discovers this automatically via `python3 -m unittest discover -s tests`."""
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0,str(ROOT))
from benchmark.measure import (run, chord_parity_check, chord_length_census,
                               pentatonic_comparison, ordinal_comparison,
                               materialized_transposition, absolute_label_codepoints,
                               ALGORITHMS)

class EfficiencyComparisons(unittest.TestCase):
    def test_chord_decoders_and_factorial_lengths(self):
        self.assertEqual(chord_parity_check(),168)
        vals=chord_length_census()
        self.assertEqual(vals['totals']['rel_stack'],336)
        self.assertEqual(vals['factorial']['combined_savings'],204)
        self.assertEqual(vals['factorial']['root_frame_component'],72)
        self.assertEqual(vals['factorial']['construction_component'],132)

    def test_pent_methods_all_origins(self):
        _,rows=pentatonic_comparison()
        self.assertEqual(len(rows),12*len(ALGORITHMS))
        self.assertEqual(len(ALGORITHMS),4)
        self.assertEqual({r['algorithm'] for r in rows},set(ALGORITHMS))
        for row in rows:
            self.assertEqual(len(row['pitch_set'].split(',')),5)

    def test_ordinal_endpoint_adjustments(self):
        for n in (1,2,7,32,100):
            x=ordinal_comparison(n)
            self.assertEqual(x['literal_ordinal']['per_join_endpoint_subtractions'],n-1)
            self.assertEqual(x['direct_signed_internal']['additions'],n-1)

    def test_transposition_includes_conventional_optimized_controls(self):
        x=materialized_transposition(24,12)
        self.assertEqual(x['materialized_absolute_new_event_labels'],264)
        self.assertEqual(x['conventional_Roman_or_relative_quality_new_event_labels'],0)
        self.assertEqual(x['deferred_absolute_plus_transposition_metadata_new_event_labels'],0)

    def test_numeric_label_claim_is_scoped(self):
        x=absolute_label_codepoints()
        self.assertEqual(x['one_based_clock_characters'],15)
        self.assertEqual(x['canonical_sharp_letter_characters'],17)

    def test_full_summary(self):
        x,rows=run()
        self.assertTrue(x['pentatonic_12_origin_workflows']['all_methods_equal_sound_content'])
        self.assertEqual(len(rows),48)

if __name__=='__main__':
    unittest.main()
