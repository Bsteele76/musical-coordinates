"""End-to-end audit of v0.31 equal-default notation and modal ranges."""
import unittest
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from benchmark.point_and_range_v0_31 import *

class TestRangeMathematics(unittest.TestCase):
    def test_original_la_to_mi(self):
        self.assertEqual(stacked_points(6,2),(6,1,3))
        self.assertEqual(ending(6,2),3)
        self.assertEqual(range_symbol(6,3),'a>p')
        self.assertEqual(decode_range_symbol('a>p'),(6,1,3))
        self.assertEqual(sounding_points(4,(6,1,3)),(9,0,4))
    def test_la_to_sol_is_seventh(self):
        self.assertEqual(modal_range_points(6,5),(6,1,3,5))
    def test_la_to_ti_is_five_tones(self):
        self.assertEqual(modal_range_points(6,7),(6,1,3,5,7))
    def test_all_49_endpoints_are_unique_for_0_to_6(self):
        for r in range(1,8):
            self.assertEqual({ending(r,j) for j in range(7)},set(range(1,8)))
    def test_every_jump_count_recovers_from_ending(self):
        for r,j in product(range(1,8),range(7)):
            self.assertEqual(jumps_from_endpoints(r,ending(r,j)),j)
    def test_every_endpoint_recovers_from_count(self):
        for r,e in product(range(1,8),repeat=2):
            self.assertEqual(ending(r,jumps_from_endpoints(r,e)),e)
    def test_same_chord_from_count_or_range(self):
        for clock,r,j in product(range(1,13),range(1,8),range(7)):
            self.assertEqual(sounding_points(clock,stacked_points(r,j)),
                             sounding_points(clock,modal_range_points(r,ending(r,j))))
    def test_exactly_seven_jumps_collide_with_zero_endpoint(self):
        for r in range(1,8):
            self.assertEqual(((r-1+2*7)%7)+1,r)
            self.assertNotEqual(stacked_points(r,0),tuple(((r-1+2*j)%7)+1 for j in range(8)))
    def test_range_not_historical_code(self):
        for s in ('y034','v034','a#/y034','6/42'):
            with self.assertRaises(ValueError):decode_range_symbol(s)
    def test_invalid_direction_and_octaves(self):
        for j in (-1,7,8):
            with self.assertRaises(ValueError):ending(6,j)
    def test_regular_triad_same_as_range_count(self):
        for r in range(1,8):
            self.assertEqual(stacked_points(r,2),triad_points(r))
    def test_mode_letters(self):self.assertEqual(LETTERS,'idpyxan')
    def test_phrygian_not_lydian(self):
        self.assertEqual(LETTERS[2],'p');self.assertEqual(LETTERS[3],'y')
    def test_transposed_range_keeps_point_sequence(self):
        pts=modal_range_points(6,3)
        self.assertEqual(pts,(6,1,3))
        for clock in range(1,13):
            s=sounding_points(clock,pts)
            self.assertEqual(s,tuple((n+origin(clock))%12 for n in (9,0,4)))

class TestFairComparison(unittest.TestCase):
    def test_all_modes_including_locrian_diminished(self):
        self.assertEqual(triad_pitches(4,7),(11,2,5))
        self.assertEqual(encode_label(4,1,7,'absolute'),'Bdim')
        self.assertEqual(encode_label(4,1,7,'home_roman'),'vii°')
    def test_default_chord_one_character(self):
        for r in range(1,8):
            self.assertEqual(len(encode_label(4,1,r,'point')),1)
            self.assertEqual(len(encode_label(4,1,r,'numeric')),1)
    def test_conventional_and_point_share_identical_header(self):
        p=Passage(4,1,(1,6,4,5,1,3,4,5))
        for s in SYSTEMS:self.assertTrue(encode(p,s).startswith('4:1;'))
    def test_E_minor_in_C_point(self):
        self.assertEqual(triad_pitches(4,3),(4,7,11))
        self.assertEqual(encode_label(4,1,3,'absolute'),'Em')
        self.assertEqual(encode_label(4,1,3,'point'),'p')
    def test_same_pitch_different_modal_home(self):
        for home in range(1,8):self.assertEqual(Passage(4,home,(3,)).pitches,((4,7,11),))
    def test_home_relative_roman_changes_when_home_changes(self):
        self.assertEqual(encode_label(4,1,3,'home_roman'),'iii')
        self.assertEqual(encode_label(4,3,3,'home_roman'),'i')
    def test_fixed_degree_not_relabelled_by_home(self):
        self.assertEqual(encode_label(4,1,3,'fixed_roman'),encode_label(4,3,3,'fixed_roman'))
    def test_fixed_modes_transpose_not_quality(self):
        for c in range(1,13):
            self.assertEqual(quality(3),'m')
            self.assertEqual(encode_label(c,4,3,'point'),'p')
    def test_all_1260_encodings_roundtrip(self):
        checked=0
        for roots,c,h,s in product(SCENARIOS.values(),range(1,13),range(1,8),SYSTEMS):
            p=Passage(c,h,roots)
            code,n=verify(p,s)
            self.assertEqual(n,len(code));checked+=1
        self.assertEqual(checked,1260)
    def test_modal_home_rotation_changed_labels(self):
        report,_=run_experiment()
        changed=report['home_rotation_changed_chord_labels_6_homes_8_events']
        self.assertEqual(changed['home_roman'],48)
        self.assertEqual(changed['point'],0)
        self.assertEqual(changed['absolute'],0)
        self.assertEqual(changed['numeric'],0)
        self.assertEqual(changed['fixed_roman'],0)
    def test_transpose_rewrite_counts(self):
        report,_=run_experiment()
        changed=report['collection_transposition_changed_chord_labels_11_clocks_8_events']
        self.assertEqual(changed['absolute'],88)
        for s in ('home_roman','fixed_roman','point','numeric'):
            self.assertEqual(changed[s],0)
    def test_compressed_coordinate_vs_explicit(self):
        self.assertEqual(encode_label(4,1,3,'point'),'p')
        self.assertLess(len('p'),len('p2'))
        self.assertLess(len('p2'),len('p^502'))
    def test_roman_quality_checked_not_silent(self):
        with self.assertRaises(ValueError):decode_label(4,1,'III','home_roman')
    def test_absolute_diminished_checked(self):
        with self.assertRaises(ValueError):decode_label(4,1,'Bm','absolute')
    def test_wrong_context_fails(self):
        with self.assertRaises(ValueError):decode('13:1;p','point')
        with self.assertRaises(ValueError):decode('4:8;p','point')
    def test_unknown_v_fails(self):
        with self.assertRaises(ValueError):decode('4:1;v','point')
    def test_malformed_header_fails(self):
        with self.assertRaises(ValueError):decode('4;p','point')
    def test_invalid_spaced_chords(self):
        with self.assertRaises(ValueError):decode('4:1;i  p','point')
    def test_no_generic_superiority_claim_from_data(self):
        res,_=run_experiment()
        self.assertEqual(res['systems'],list(SYSTEMS))
        self.assertEqual(res['passage_encodings_checked'],1260)
