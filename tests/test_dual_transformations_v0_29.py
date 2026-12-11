"""v0.29 finite checks; not a replacement for Lean kernel verification."""
import unittest
from itertools import product

from benchmark.dual_transformations_v0_29 import (
    VERSION, STAR, S7, MODES, OCEAN_LABELS, REL_LABELS, SYSTEMS, TASKS,
    View, Observation, clock_origin, sound, address, reframe_address,
    point_stack, notes_for_view, observation, view_token, decode_view,
    absolute_label, absolute_decode, roman_label, roman_decode,
    frame_header, encode_label, decode_label, encode_passage, decode_passage,
    check_passage, experiment,
)


class TestDualTransformations(unittest.TestCase):
    def test_version(self): self.assertEqual(VERSION, "0.29")
    def test_seven_continent_offsets(self): self.assertEqual(S7, (0, 2, 4, 5, 7, 9, 11))
    def test_user_letters(self): self.assertEqual(MODES, "idpyxan")
    def test_missing_v(self): self.assertNotIn("v", MODES)
    def test_five_oceans(self): self.assertEqual(set(OCEAN_LABELS), {1, 3, 6, 8, 10})
    def test_every_address_covered(self): self.assertEqual(set(REL_LABELS), set(range(12)))
    def test_all_clocks(self): self.assertEqual([clock_origin(c) for c in range(1,13)], [9,10,11,0,1,2,3,4,5,6,7,8])
    def test_c_origin(self): self.assertEqual(clock_origin(4), 0)
    def test_d_origin(self): self.assertEqual(clock_origin(6), 2)
    def test_g_origin(self): self.assertEqual(clock_origin(11), 7)
    def test_reframe_identity_every_frame_and_pitch(self):
        for c in range(1, 13):
            for p in range(12):
                self.assertEqual(sound(c,address(c,p)),p)
    def test_reframe_all_1728_old_new_pitch(self):
        for c1,c2,p in product(range(1,13),range(1,13),range(12)):
            rel=address(c1,p)
            self.assertEqual(sound(c2,reframe_address(c1,c2,rel)),p)
    def test_reframe_round_trip_all_pairs(self):
        for c1,c2,r in product(range(1,13),range(1,13),range(12)):
            self.assertEqual(reframe_address(c2,c1,reframe_address(c1,c2,r)),r)
    def test_joint_transposition_commutes_all_frames(self):
        for c1,c2,r in product(range(1,13),range(1,13),range(12)):
            for delta in (0,1,2,5,7,11):
                n1=((clock_origin(c1)+delta+3)%12)+1
                n2=((clock_origin(c2)+delta+3)%12)+1
                self.assertEqual(reframe_address(n1,n2,r),reframe_address(c1,c2,r))
    def test_transpose_all_12_p2_frames(self):
        for c in range(1,13):
            e=observation("fixed_construction",c)
            self.assertEqual(e.notes,tuple(sound(c,r) for r in (4,7,11)))
    def test_p2_C_EGB(self): self.assertEqual(point_stack(4,3),(4,7,11))
    def test_p2_D_Fsharp_A_Csharp(self): self.assertEqual(point_stack(6,3),(6,9,1))
    def test_p2_12_same_address(self):
        for c in range(1,13):
            self.assertEqual(view_token(observation("fixed_construction",c).view),"p2")
    def test_fixed_star_12_same_notes(self):
        for c in range(1,13): self.assertEqual(observation("fixed_stars",c).notes,(4,7,11))
    def test_fixed_star_three_regular_frames(self):
        self.assertEqual([c for c in range(1,13) if observation("fixed_stars",c).view.kind=="solfa_stack"],[4,6,11])
    def test_fixed_star_nine_chromatic_fallbacks(self):
        self.assertEqual(sum(observation("fixed_stars",c).view.kind=="chromatic_offsets" for c in range(1,13)),9)
    def test_EGB_p2_in_C(self): self.assertEqual(view_token(observation("fixed_stars",4).view),"p2")
    def test_EGB_d2_in_D(self): self.assertEqual(view_token(observation("fixed_stars",6).view),"d2")
    def test_EGB_a2_in_G(self): self.assertEqual(view_token(observation("fixed_stars",11).view),"a2")
    def test_EGB_Fsharp_from_ocean(self): self.assertEqual(view_token(observation("fixed_stars",10).view),"a.~37")
    def test_EGB_E_collection_is_chromatic_not_p2(self): self.assertEqual(view_token(observation("fixed_stars",8).view),"i~37")
    def test_correct_ocean_notation_fallback(self):
        for c in range(1,13):
            e=observation("fixed_stars",c)
            self.assertEqual(decode_view(c,view_token(e.view)),e.view)
    def test_all_numeric_view_roundtrips(self):
        for op,c in product(("fixed_stars","fixed_construction"),range(1,13)):
            e=observation(op,c)
            self.assertEqual(decode_view(c,view_token(e.view,"numeric"),"numeric"),e.view)
    def test_view_sounds_equal_record(self):
        for op,c in product(("fixed_stars","fixed_construction"),range(1,13)):
            e=observation(op,c)
            self.assertEqual(notes_for_view(c,e.view),e.notes)
    def test_context_shared_once(self):
        e=observation("fixed_construction",4)
        self.assertEqual(encode_passage(e,"coordinates","C",4),"4;p2 p2 p2 p2")
    def test_full_clock_home_shared_once(self):
        e=observation("fixed_construction",4,6)
        self.assertEqual(encode_passage(e,"coordinates","C",2),"4:6;p2 p2")
    def test_absolute_C_label(self):
        e=observation("fixed_stars",4)
        self.assertEqual(encode_passage(e,"absolute","C",1),"4;Em")
    def test_roman_C_label(self):
        e=observation("fixed_stars",4)
        self.assertEqual(encode_passage(e,"roman","C",1),"4;iii")
    def test_numeric_C_label(self):
        e=observation("fixed_stars",4)
        self.assertEqual(encode_passage(e,"numeric","C",1),"4;32")
    def test_P2_unchanged_across_12(self):
        self.assertEqual({encode_label(observation("fixed_construction",c),"coordinates","C") for c in range(1,13)}, {"p2"})
    def test_star_chord_labels_change_for_transpose(self):
        self.assertEqual(len({encode_label(observation("fixed_construction",c),"absolute","C") for c in range(1,13)}),12)
    def test_star_chord_label_fixed_for_reframe(self):
        self.assertEqual({encode_label(observation("fixed_stars",c),"absolute","C") for c in range(1,13)}, {"Em"})
    def test_all_finite_passage_roundtrips(self):
        for op,c,n,t,s in product(("fixed_stars","fixed_construction"),range(1,13),(1,4,16),TASKS,SYSTEMS):
            e=observation(op,c)
            encoding,count=check_passage(e,s,t,n)
            self.assertEqual(count,len(encoding))
    def test_all_seven_home_choices_roundtrip(self):
        for op,c,h,s,t in product(("fixed_stars","fixed_construction"),range(1,13),range(1,8),SYSTEMS,TASKS):
            e=observation(op,c,h)
            self.assertEqual(decode_passage(encode_passage(e,s,t,2),s,t)[1],h)
    def test_home_never_changes_chord(self):
        for op,c in product(("fixed_stars","fixed_construction"),range(1,13)):
            self.assertEqual(len({observation(op,c,h).notes for h in range(1,8)}),1)
    def test_conventional_context_included(self):
        self.assertTrue(encode_passage(observation("fixed_stars",4),"absolute","C",1).startswith("4;"))
    def test_roman_context_included(self):
        self.assertTrue(encode_passage(observation("fixed_stars",4),"roman","C",1).startswith("4;"))
    def test_conventional_V_requires_view(self):
        with self.assertRaises(ValueError): decode_label(4,"Em","absolute","V")
    def test_roman_V_requires_view(self):
        with self.assertRaises(ValueError): decode_label(4,"iii","roman","V")
    def test_conventional_V_explicit(self):
        e=observation("fixed_stars",4)
        self.assertEqual(encode_label(e,"absolute","V"),"Em{p2}")
    def test_roman_V_explicit(self):
        e=observation("fixed_stars",4)
        self.assertEqual(encode_label(e,"roman","V"),"iii{p2}")
    def test_shared_V_context(self):
        e=observation("fixed_stars",4)
        self.assertEqual(encode_passage(e,"absolute","S",3),"4[p2];Em Em Em")
    def test_shared_V_no_repeated_rules(self):
        e=observation("fixed_stars",4)
        self.assertLess(len(encode_passage(e,"absolute","S",16)),len(encode_passage(e,"absolute","V",16)))
    def test_coordinate_metadata_embedded(self):
        e=observation("fixed_stars",4)
        self.assertEqual(encode_label(e,"coordinates","V"),"p2")
    def test_all_roman_roots_roundtrip(self):
        for op,c in product(("fixed_stars","fixed_construction"),range(1,13)):
            e=observation(op,c)
            self.assertEqual(roman_decode(c,roman_label(c,e.notes)),e.notes)
    def test_all_absolute_roots_roundtrip(self):
        for op,c in product(("fixed_stars","fixed_construction"),range(1,13)):
            e=observation(op,c)
            self.assertEqual(absolute_decode(absolute_label(e.notes)),e.notes)
    def test_bad_missing_frame(self):
        with self.assertRaises(ValueError): decode_passage("p2","coordinates","C")
    def test_bad_clock(self):
        with self.assertRaises(ValueError): decode_passage("13;p2","coordinates","C")
    def test_bad_home(self):
        with self.assertRaises(ValueError): decode_passage("4:8;p2","coordinates","C")
    def test_bad_extra_spaces(self):
        with self.assertRaises(ValueError): decode_passage("4;p2  p2","coordinates","C")
    def test_bad_ambiguous_034(self):
        with self.assertRaises(ValueError): decode_view(4,"y034")
    def test_unknown_v_not_interpreted(self):
        with self.assertRaises(ValueError): decode_view(4,"v2")
    def test_bad_ocean_origin_stack(self):
        with self.assertRaises(ValueError): View("solfa_stack",1,(0,2,4))
    def test_bad_semitone_distances(self):
        with self.assertRaises(ValueError): View("chromatic_offsets",1,(0,2,4))
    def test_bad_annotation_conflict(self):
        with self.assertRaises(ValueError): decode_label(4,"Em{i2}","absolute","V")
    def test_bad_shared_view_conflict(self):
        with self.assertRaises(ValueError): decode_passage("4[i2];Em","absolute","S")
    def test_bad_numeric_address(self):
        with self.assertRaises(ValueError): decode_view(4,"@12~37","numeric")
    def test_bad_root_character(self):
        with self.assertRaises(ValueError): absolute_decode("Hm")
    def test_bad_roman(self):
        with self.assertRaises(ValueError): roman_decode(4,"VIII")
    def test_bad_system(self):
        with self.assertRaises(ValueError): encode_label(observation("fixed_stars",4),"wrong","C")
    def test_bad_tier(self):
        with self.assertRaises(ValueError): encode_label(observation("fixed_stars",4),"absolute","wrong")
    def test_bad_passage_length(self):
        with self.assertRaises(ValueError): encode_passage(observation("fixed_stars",4),"absolute","C",0)
    def test_cant_claim_intent_from_only_em(self):
        self.assertIsNone(decode_label(4,"Em","absolute","C")[1])
    def test_no_cost_imposed_for_abs_undecorated(self):
        self.assertEqual(len(encode_passage(observation("fixed_stars",4),"absolute","C",1)),4)
    def test_all_results_admissible(self):
        result,rows=experiment()
        self.assertTrue(all(r["admissible"] for r in rows))
        self.assertEqual(result["rows_verified"],864)
    def test_home_audit_2016(self): self.assertEqual(experiment()[0]["independent_modal_home_checks"],2016)
    def test_fair_c_cost_vs_V(self):
        result,_=experiment()
        for op,n,s in product(("fixed_stars","fixed_construction"),("1","4","16"),SYSTEMS):
            self.assertLessEqual(result["total_characters"][op][n]["C"][s],result["total_characters"][op][n]["V"][s])
    def test_conventional_shared_view_reduces_16_event_cost(self):
        result,_=experiment()
        for op,s in product(("fixed_stars","fixed_construction"),("absolute","roman")):
            self.assertLess(result["total_characters"][op]["16"]["S"][s],result["total_characters"][op]["16"]["V"][s])
    def test_fixed_and_active_are_different(self):
        self.assertNotEqual(observation("fixed_stars",6).notes,observation("fixed_construction",6).notes)
    def test_two_views_one_sound(self):
        # C-E-G viewed from Do vs Mi, retaining distinct perspective records.
        self.assertEqual(point_stack(4,1),(0,4,7))
        other=(sound(4,S7[(2+5)%7]),sound(4,S7[2]),sound(4,S7[(2+2)%7]))
        self.assertEqual(other,(0,4,7))
        self.assertNotEqual((1,(0,2,4)),(3,(5,0,2)))


if __name__=="__main__": unittest.main()
