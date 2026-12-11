"""Research v0.27: finite conformance tests for newly defined perspective math."""
from __future__ import annotations

import json
import random
import unittest
from dataclasses import FrozenInstanceError
from itertools import product
from pathlib import Path

from benchmark import perspective_completeness_v0_27 as m

class ModeLetters(unittest.TestCase):
    def test_user_ratifed_letters(self):
        self.assertEqual(m.MODE_LETTERS,('i','d','p','y','x','a','n'))
        self.assertEqual(m.MODE_NAMES,('Ionian','Dorian','Phrygian','Lydian','Mixolydian','Aeolian','Locrian'))
    def test_all_roundtrip(self):
        for point in range(1,8):
            with self.subTest(point=point):
                self.assertEqual(m.mode_point(m.mode_letter(point)),point)
    def test_v_not_defined(self):
        self.assertIsNone(m.mode_point('v'))
    def test_p_is_phrygian(self):
        self.assertEqual(m.mode_point('p'),3)
    def test_y_is_lydian(self):
        self.assertEqual(m.mode_point('y'),4)
    def test_letter_case_sensitive(self):
        for x in ('I','D','P','Y','X','A','N'):
            self.assertIsNone(m.mode_point(x))
    def test_non_string_rejected(self):
        with self.assertRaises(ValueError):m.mode_point(1)

class CollectionPerspective(unittest.TestCase):
    def test_clock_anchors(self):
        self.assertEqual([m.origin(i) for i in range(1,13)], [9,10,11,0,1,2,3,4,5,6,7,8])
    def test_all_pitch_classes_in_all_collections(self):
        for clock,pitch in product(range(1,13),range(12)):
            self.assertEqual(m.sound(clock,m.address(clock,pitch)),pitch)
    def test_each_frame_bijection(self):
        for clock,addr in product(range(1,13),range(12)):
            self.assertEqual(m.address(clock,m.sound(clock,addr)),addr)
    def test_144_frame_pair_pitch_preservation(self):
        for old,new,pc in product(range(1,13),range(1,13),range(12)):
            self.assertEqual(m.sound(new,m.address(new,m.sound(old,m.address(old,pc)))),pc)
    def test_reframe_sequence(self):
        song=(0,2,3,4,7,9,11,1,6,10)
        for clock in range(1,13):
            self.assertEqual(m.unreframe(m.reframe(song,clock),clock),song)
    def test_reframing_changes_labels_not_notes(self):
        self.assertEqual(m.reframe((9,0),4),(9,0))
        self.assertEqual(m.reframe((9,0),6),(7,10))
        self.assertEqual(m.unreframe(m.reframe((9,0),6),6),(9,0))
    def test_interval_invariance_every_collection(self):
        for clock,p,q in product(range(1,13),range(12),range(12)):
            self.assertEqual((m.address(clock,q)-m.address(clock,p))%12,(q-p)%12)
    def test_exact_registered_distance(self):
        self.assertEqual(m.signed_absolute_distance(57,60),3)
        self.assertEqual(m.signed_absolute_distance(60,57),-3)
        self.assertEqual(m.signed_absolute_distance(48,60),12)
    def test_register_composition(self):
        for a,b,c in ((0,3,7),(57,60,64),(90,40,30),(-12,0,15)):
            self.assertEqual(m.signed_absolute_distance(a,b)+m.signed_absolute_distance(b,c),m.signed_absolute_distance(a,c))
    def test_transposed_collection(self):
        for clock,pc,shift in product(range(1,13),range(12),(-25,-12,-1,0,1,11,12,13,37)):
            t=m.transposed_collection(clock,shift)
            self.assertEqual(m.address(t,(pc+shift)%12),m.address(clock,pc))
    def test_address_classification(self):
        self.assertEqual({i for i in range(12) if m.classify_address(i)=='continent'},set(m.S7))
        self.assertEqual({i for i in range(12) if m.classify_address(i)=='ocean'},set(m.O5))
    def test_mode_home_independent_of_pitch(self):
        # Home has no input to address()/sound().
        for clock,pitch,home in product(range(1,13),range(12),range(1,8)):
            self.assertEqual(m.sound(clock,m.address(clock,pitch)),pitch)
    def test_reject_boolean_clock(self):
        with self.assertRaises(ValueError):m.origin(True)
    def test_reject_invalid_pitch(self):
        with self.assertRaises(ValueError):m.address(4,12)
    def test_reject_bogus_collection(self):
        with self.assertRaises(ValueError):m.address(13,4)

class SevenContinentArithmetic(unittest.TestCase):
    def test_seven_point_offsets(self):
        self.assertEqual(m.S7,(0,2,4,5,7,9,11))
    def test_zero_steps(self):
        for start in range(1,8):
            self.assertEqual(m.continent_step(start,0).semitones,0)
    def test_every_forward_step(self):
        for start,steps in product(range(1,8),range(7)):
            s=m.continent_step(start,steps)
            self.assertEqual(s.destination_address,(s.origin_address+s.semitones)%12)
    def test_full_octave_for_every_start(self):
        for start in range(1,8):
            self.assertEqual(m.continent_step(start,7).semitones,12)
            self.assertEqual(m.continent_step(start,14).semitones,24)
            self.assertEqual(m.continent_step(start,-7).semitones,-12)
            self.assertEqual(m.continent_step(start,-14).semitones,-24)
    def test_negative_steps(self):
        self.assertEqual(m.continent_step(1,-1).semitones,-1)  # Do -> Ti below
        self.assertEqual(m.continent_step(3,-1).semitones,-2)  # Mi -> Re
        self.assertEqual(m.continent_step(3,1).semitones,1)   # Mi -> Fa
    def test_two_continent_steps_asymmetric(self):
        self.assertEqual([m.continent_step(i,2).semitones for i in range(1,8)], [4,3,3,4,4,3,3])
    def test_losho_exact_ranges(self):
        for k in range(1,7):
            observed={m.continent_step(i,k).semitones for i in range(1,8)}
            self.assertEqual(observed,set(m.LO_SHO[k]))
    def test_losho_all_seven_starts(self):
        for start,k in product(range(1,8),range(1,7)):
            s=m.continent_step(start,k)
            label=m.distance_quality(k,s.semitones)
            self.assertIn(label,(f'Sho{k}',f'Lo{k}'))
    def test_losho_six_semitones_two_spellings(self):
        self.assertEqual(m.distance_quality(3,6),'Lo3')
        self.assertEqual(m.distance_quality(4,6),'Sho4')
    def test_losho_is_not_arbitrary_chromatic_parser(self):
        self.assertIsNone(m.distance_quality(2,8))
        self.assertIsNone(m.distance_quality(7,12))
    def test_six_semitones_two_sources(self):
        self.assertEqual(m.continent_step(4,3).semitones,6) # Fa->Ti
        self.assertEqual(m.continent_step(7,4).semitones,6) # Ti->Fa
    def test_repeated_octave_property(self):
        for start,k in product(range(1,8),range(-24,25)):
            self.assertEqual(m.continent_step(start,k+7).semitones,m.continent_step(start,k).semitones+12)
    def test_pitchclass_consistency_for_negative_steps(self):
        for start,k in product(range(1,8),range(-36,37)):
            s=m.continent_step(start,k)
            self.assertEqual((s.origin_address+s.semitones)%12,s.destination_address)
    def test_large_positive_and_negative(self):
        for start in range(1,8):
            self.assertEqual(m.continent_step(start,700).semitones,1200)
            self.assertEqual(m.continent_step(start,-700).semitones,-1200)
    def test_input_validation(self):
        for bad in (0,8,True,'3',3.0):
            with self.subTest(bad=bad),self.assertRaises(ValueError):m.continent_step(bad,2)
    def test_steps_reject_boolean(self):
        with self.assertRaises(ValueError):m.continent_step(3,True)

class OceanOriginArithmetic(unittest.TestCase):
    def test_ocean_positions(self):
        self.assertEqual(m.O5,(1,3,6,8,10))
    def test_zero_stays_on_ocean(self):
        for ocean in range(1,6):
            s=m.ocean_step(ocean,0)
            self.assertEqual(s.destination_address,s.origin_address)
            self.assertEqual(s.semitones,0)
    def test_first_up_is_one_semitone(self):
        for ocean in range(1,6):
            self.assertEqual(m.ocean_step(ocean,1).semitones,1)
    def test_first_down_is_minus_one_semitone(self):
        for ocean in range(1,6):
            self.assertEqual(m.ocean_step(ocean,-1).semitones,-1)
    def test_all_ocean_destinations_follow_seven_point_map(self):
        for ocean,k in product(range(1,6),range(-21,22)):
            s=m.ocean_step(ocean,k)
            self.assertEqual((s.origin_address+s.semitones)%12,s.destination_address)
            if k!=0:self.assertIn(s.destination_address,m.S7)
    def test_ocean_seven_steps_does_not_return_origin(self):
        for ocean in range(1,6):
            self.assertNotEqual(m.ocean_step(ocean,7).destination_address,m.O5[ocean-1])
    def test_li_example(self):
        self.assertEqual(m.ocean_step(5,1).destination_address,11)
        self.assertEqual(m.ocean_step(5,2).destination_address,0)
        self.assertEqual(m.ocean_step(5,2).semitones,2)
    def test_ocean_negative_octave_consistency(self):
        for ocean in range(1,6):
            self.assertEqual(m.ocean_step(ocean,8).semitones,m.ocean_step(ocean,1).semitones+12)
            self.assertEqual(m.ocean_step(ocean,-8).semitones,m.ocean_step(ocean,-1).semitones-12)
    def test_five_ocean_is_independent_scheme(self):
        for ocean in range(1,6):
            self.assertEqual(m.ocean_to_ocean_step(ocean,5).semitones,12)
            self.assertEqual(m.ocean_to_ocean_step(ocean,-5).semitones,-12)
            self.assertEqual(m.ocean_to_ocean_step(ocean,0).semitones,0)
    def test_ocean_scheme_different_from_continent_scheme(self):
        # De +2 continents = Mi; De +2 oceans = Fo.
        self.assertEqual(m.ocean_step(1,2).destination_address,4)
        self.assertEqual(m.ocean_to_ocean_step(1,2).destination_address,6)
    def test_ocean_errors(self):
        for bad in (0,6,False,1.0):
            with self.subTest(bad=bad),self.assertRaises(ValueError):m.ocean_step(bad,1)

class ConstructionSemantics(unittest.TestCase):
    def test_two_views_same_notes(self):
        a=m.PerspectiveConstruction(4,1,1,(0,2,4))
        b=m.PerspectiveConstruction(4,1,3,(5,0,2))
        self.assertNotEqual(a,b)
        self.assertEqual(a.sounds(),b.sounds())
        self.assertEqual(a.sounds(),(0,4,7))
    def test_original_construction_recoverable(self):
        a=m.PerspectiveConstruction(4,1,1,(0,2,4),'chosen Do')
        self.assertEqual(a.as_record()['step_offsets'],[0,2,4])
        self.assertEqual(a.as_record()['start_continent'],1)
        self.assertEqual(a.as_record()['author_tag'],'chosen Do')
    def test_rehome_does_not_change_notes(self):
        for clock,source,home in product(range(1,13),range(1,8),range(1,8)):
            a=m.PerspectiveConstruction(clock,home,source,(0,2,4,7,-1))
            for next_home in (1,3,7):
                self.assertEqual(m.construction_rehome(a,next_home).sounds(),a.sounds())
    def test_transpose_moves_all_notes(self):
        for clock,source,t in product(range(1,13),range(1,8),(-14,-1,0,1,7,12,25)):
            a=m.PerspectiveConstruction(clock,3,source,(-3,0,2,4,7))
            b=m.construction_transpose(a,t)
            self.assertEqual(b.sounds(),tuple((p+t)%12 for p in a.sounds()))
            self.assertEqual(b.step_offsets,a.step_offsets)
            self.assertEqual(b.start_continent,a.start_continent)
    def test_registered_chromatic_distance_not_same_as_viewpoint(self):
        # A3 -> C4 remains +3 semitones even when its addresses change.
        for clock in range(1,13):
            a=m.address(clock,9)
            b=m.address(clock,0)
            self.assertEqual((b-a)%12,3)
        self.assertEqual(m.signed_absolute_distance(57,60),3)
    def test_invalid_construction(self):
        with self.assertRaises(ValueError): m.PerspectiveConstruction(0,1,1,())
        with self.assertRaises(ValueError): m.PerspectiveConstruction(4,8,1,())
        with self.assertRaises(ValueError): m.PerspectiveConstruction(4,1,8,())
        with self.assertRaises(ValueError): m.PerspectiveConstruction(4,1,1,[0,2,4])
    def test_frozen_construction(self):
        x=m.PerspectiveConstruction(4,1,1,(0,2,4))
        with self.assertRaises(FrozenInstanceError):x.start_continent=2
    def test_randomized_1000_relative_interval_roundtrips(self):
        r=random.Random(20261211)
        for i in range(1000):
            clock=r.randint(1,12)
            pc=r.randrange(12)
            self.assertEqual(m.sound(clock,m.address(clock,pc)),pc)
            start=r.randint(1,7)
            steps=r.randint(-10000,10000)
            a=m.continent_step(start,steps)
            self.assertEqual((a.origin_address+a.semitones)%12,a.destination_address)
    def test_report_consistency(self):
        report=m.findings()
        self.assertEqual(report['counts']['absolute_pitch_frame_checks'],144)
        self.assertEqual(report['counts']['frame_pair_reframe_checks'],1728)
        self.assertEqual(report['counts']['losho_checks'],42)
        self.assertEqual(report['mode_letter_mapping']['p'],'Phrygian')
        self.assertEqual(report['mode_letter_mapping']['y'],'Lydian')
        self.assertIn('v not among the seven',report['mode_letter_source'])

if __name__=='__main__':unittest.main()
