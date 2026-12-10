"""v0.17 invariance, candidate elimination, lookup equivalence and work models."""
from __future__ import annotations

import unittest
from itertools import product
from benchmark import modal_address_reuse_v0_17 as m
from benchmark.registered_events_v0_16 import sample_passages, MODE_OFFSETS


class ModalAddressReuseTests(unittest.TestCase):
    def test_one_parent_map_approach_has_all_seven_unique_mode_signatures(self):
        self.assertEqual(len(set(m.MODE_SIGNATURES)), 7)
        self.assertEqual(m.MODE_SIGNATURES[0], m.PARENT)
        self.assertEqual(m.MODE_SIGNATURES[6], (0,1,3,5,6,8,10))

    def test_distance_and_location_roundtrip_all_49(self):
        for p,center in product(range(7),repeat=2):
            d=m.degree_from_point(p,center)
            self.assertEqual(m.point_from_degree(center,d),p)
            self.assertEqual(m.degree_from_point(m.point_from_degree(center,d),center),d)

    def test_ordinal_degree_always_changes_with_any_center_change(self):
        for p,old,new in product(range(7),repeat=3):
            if old!=new:
                self.assertNotEqual(m.degree_from_point(p,old),m.degree_from_point(p,new))
        self.assertEqual(len(m.directed_transitions()),42)
        self.assertEqual(m.relabel_count_if_materialized(),294)

    def test_mode_changes_never_change_permanent_identifiers(self):
        for p,old,new in product(range(7),repeat=3):
            self.assertEqual(m.by_permanent_point(old,p),m.by_permanent_point(new,p))

    def test_complete_tonic_relative_six_or_seven_modes_not_needed_to_locate_chord(self):
        for center,degree in product(range(7),repeat=2):
            expected=m.by_permanent_point(center,m.point_from_degree(center,degree))
            self.assertEqual(m.by_ordinal_table(center,degree),expected)
            self.assertEqual(m.by_major_minor_patch(center,degree),expected)
            self.assertEqual(m.by_optimized_shared_map(center,degree),expected)

    def test_two_template_patches_reconstruct_all_seven_signatures(self):
        self.assertEqual(m.PATCH_FAMILIES.count('major'),3)
        self.assertEqual(m.PATCH_FAMILIES.count('minor'),4)
        self.assertEqual(sum(map(len,m.MODE_PATCHES)),6)
        for center in range(7):
            self.assertEqual(m.patch_signature(center),m.MODE_SIGNATURES[center])

    def test_no_locrian_exclusion_from_minor_family(self):
        minor=m.observed_candidates(((2,3),))
        self.assertEqual(tuple(m.MODE_NAMES[x] for x in minor),
                         ('Dorian','Phrygian','Aeolian','Locrian'))
        self.assertEqual(m.observed_candidates(((2,3),(4,7))), (1,2,5))
        self.assertEqual(m.observed_candidates(((2,3),(4,6))), (6,))
        self.assertEqual(m.observed_candidates(((2,4),)), (0,3,4))

    def test_all_full_distinct_mode_signatures_resolve(self):
        for mode,sig in enumerate(m.MODE_SIGNATURES):
            self.assertEqual(m.observed_candidates(tuple(enumerate(sig))),(mode,))

    def test_unobserved_tonic_or_single_observation_is_ambiguous(self):
        self.assertEqual(len(m.observed_candidates(())),7)
        self.assertGreater(len(m.observed_candidates(((2,4),))),1)
        self.assertEqual(m.observed_candidates(((2,3),(2,4))),())

    def test_patch_quality_matches_every_rotated_triad(self):
        for center,degree in product(range(7),repeat=2):
            got=m.triad_quality_from_offsets(m.patch_signature(center),degree)
            self.assertEqual(got, m.QUALITIES[m.point_from_degree(center,degree)])

    def test_each_scheme_returns_same_information_for_each_input_kind(self):
        for input_kind,center,p in product(('point','degree'),range(7),range(7)):
            ident=p if input_kind=='point' else m.degree_from_point(p,center)
            for architecture in ('permanent','seven_maps','major_minor_patch','optimized_shared'):
                got,_=m.quality_query(center, ident, input_kind, architecture)
                self.assertEqual(got,(p,m.QUALITIES[p]))

    def test_costs_are_symmetric_by_input_representation(self):
        pts=m.workload('point')
        degs=m.workload('degree')
        self.assertEqual(pts['permanent']['conversions'],0)
        self.assertEqual(pts['seven_maps']['conversions'],294)
        self.assertEqual(degs['permanent']['conversions'],294)
        self.assertEqual(degs['seven_maps']['conversions'],0)
        self.assertEqual(pts['optimized_shared']['conversions'],0)
        self.assertEqual(degs['optimized_shared']['conversions'],294)
        for w in (pts,degs):
            self.assertTrue(all(v['lookups']==294 for v in w.values()))

    def test_patch_operation_accounting_defined(self):
        vals=m.workload('point')['major_minor_patch']
        self.assertEqual(vals['conversions'],294)
        self.assertEqual(vals['template_reads'],882)
        self.assertEqual(vals['patch_checks'],882)
        self.assertEqual(vals['interval_calculations'],588)
        self.assertEqual(vals['quality_classifications'],294)

    def test_quality_source_is_parent_not_a_claim_about_composers(self):
        self.assertEqual(m.QUALITIES,('major','minor','minor','major','major','minor','diminished'))
        self.assertEqual(m.by_permanent_point(4,6), (6,'diminished'))
        self.assertEqual(m.by_major_minor_patch(4,2),(6,'diminished'))

    def test_v16_real_melody_in_parent_landscape_as_control(self):
        # This does NOT prove a modal center from audio. v0.16 declares
        # D Ionian; the four-bar note data are converted to matching points.
        notes=sample_passages()['ode_to_joy_4_bars']
        for n in notes:
            self.assertEqual(n.modal_center,1)
            pc_offset=(n.midi_pitch%12-n.collection)%12
            p=m.PARENT.index(pc_offset)
            self.assertEqual(m.by_permanent_point(0,p),m.by_ordinal_table(0,p))

    def test_invalid_user_input_rejected(self):
        for bad in (-1,7,1.0,True):
            with self.assertRaises(ValueError):
                m.degree_from_point(bad,0)
        with self.assertRaises(ValueError):
            m.quality_query(0,0,'unsupported','permanent')
        with self.assertRaises(ValueError):
            m.quality_query(0,0,'point','unsupported')
        with self.assertRaises(ValueError):
            m.observed_candidates(((7,3),))

    def test_report_is_self_consistent(self):
        r=m.report()
        self.assertEqual(r['semantic_checks']['all_mode_degree_lookup_agreement'],49)
        self.assertEqual(r['storage_model']['seven_materialized_maps_records'],49)
        self.assertEqual(r['storage_model']['permanent_quality_map_records'],7)
        self.assertEqual(r['workloads']['materialized_relabel_events'],294)
        self.assertEqual(r['workloads']['stable_point_relabel_events'],0)


if __name__=='__main__':
    unittest.main()
