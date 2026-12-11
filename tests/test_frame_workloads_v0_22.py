"""v0.22: unbiased primitive-operation workloads across 12 musical addresses."""
from __future__ import annotations
import json
import unittest
from pathlib import Path
from dataclasses import replace
from benchmark import frame_workloads_v0_22 as m
from benchmark import polyphonic_corpus_v0_21 as prev

class FrameWorkloadsTests(unittest.TestCase):
    def test_all_twelve_fixed_names(self):
        self.assertEqual(m.CHROMATIC_NAMES,
                         ('Do','De','Re','Ri','Mi','Fa','Fo','Sol','Sa','La','Li','Ti'))
        self.assertEqual(set(m.TRIAD_BY_OFFSET),{0,2,4,5,7,9,11})
        self.assertEqual(len(m.CHROMATIC_NAMES),12)

    def test_every_home_and_every_address_roundtrips(self):
        for h in range(7):
            for a in range(12):
                d=(a-m.HOME_OFFSETS[h])%12
                self.assertEqual((d+m.HOME_OFFSETS[h])%12,a)

    def test_distinct_homes_change_every_relative_address(self):
        for h in range(7):
            for g in range(7):
                if h!=g:
                    for a in range(12):
                        self.assertNotEqual((a-m.HOME_OFFSETS[h])%12,
                                            (a-m.HOME_OFFSETS[g])%12)

    def test_conversion_back_and_composition(self):
        for a in range(12):
            for x in range(7):
                for y in range(7):
                    distance=(a-m.HOME_OFFSETS[x])%12
                    y_dist=(distance+m.HOME_OFFSETS[x]-m.HOME_OFFSETS[y])%12
                    self.assertEqual((y_dist+m.HOME_OFFSETS[y]-m.HOME_OFFSETS[x])%12,distance)
                    for z in range(7):
                        z_dist=(y_dist+m.HOME_OFFSETS[y]-m.HOME_OFFSETS[z])%12
                        direct=(distance+m.HOME_OFFSETS[x]-m.HOME_OFFSETS[z])%12
                        self.assertEqual(z_dist,direct)

    def test_optimized_and_permanent_output_parity_on_scores(self):
        for name,notes in prev.scores().items():
            q=m.event_queries(notes)
            for note in q:
                with self.subTest(score=name,id=note.note_id):
                    self.assertEqual(m.from_permanent(note),m.from_relative(note))
                    self.assertEqual(m.from_permanent(note),m.from_shared_optimized(note))

    def test_all_254_events_have_reversible_both_labels(self):
        scores=prev.scores()
        self.assertEqual(sum(map(len,scores.values())),254)
        for events in scores.values():
            q=m.event_queries(events)
            for e in q:
                a,rel,qual=m.from_relative(e)
                self.assertEqual(a,e.address)
                self.assertEqual(rel,e.relative)
                self.assertEqual(qual,e.quality)

    def test_ocean_distinction_is_not_forced_chord_quality(self):
        for offset in (1,3,6,8,10):
            self.assertIsNone(m.TRIAD_BY_OFFSET.get(offset))
        for offset in (0,2,4,5,7,9,11):
            self.assertIsNotNone(m.TRIAD_BY_OFFSET.get(offset))

    def test_modal_home_change_keeps_all_sounding_fields(self):
        for notes in prev.scores().values():
            pivot=prev.change_centers_for_stress(notes)
            self.assertEqual([n.midi_pitch for n in notes],[n.midi_pitch for n in pivot])
            self.assertEqual([n.onset_tick for n in notes],[n.onset_tick for n in pivot])
            self.assertEqual([n.duration_ticks for n in notes],[n.duration_ticks for n in pivot])
            self.assertEqual([n.voice for n in notes],[n.voice for n in pivot])
            self.assertEqual([q.address for q in m.event_queries(notes)],
                             [q.address for q in m.event_queries(pivot)])

    def test_center_change_preserves_parent_quality_even_chromatic_oceans(self):
        for notes in prev.scores().values():
            for n in notes:
                base=m.FrameQuery(n.midi_pitch,n.collection,0,n.note_id,n.voice)
                for h in range(7):
                    alternate=replace(base,home=h)
                    self.assertEqual(base.quality,alternate.quality)
                    self.assertEqual(base.address,alternate.address)

    def test_joint_transpositions_keep_local_address_and_quality(self):
        for name,notes in prev.scores().items():
            for shift in (-2,-1,0,1,2,5,7):
                self.assertTrue(m.transposition_check(notes,shift),(name,shift))

    def test_out_of_range_transposition_is_rejected(self):
        with self.assertRaises(ValueError):
            m.transposition_check(prev.scores()['bwv269_four_part_full'],200)
        with self.assertRaises(ValueError):
            m.FrameQuery(128,0,0,1,1)

    def test_real_score_query_count_and_eager_work(self):
        for work,notes in prev.scores().items():
            qs=m.event_queries(notes)
            perf=m.eager_relative_trace(qs)
            self.assertEqual(perf['queries'],len(notes))
            self.assertEqual(perf['materialized_label_writes'],12*perf['frame_loads'])
            self.assertEqual(perf['outputs'],list(map(m.from_permanent,qs)))

    def test_experimental_pivots_not_called_authored(self):
        result=m.report()
        self.assertIn('per_work_analyst_modal_pivots',result)
        self.assertEqual(result['source_modeled_events'],254)
        self.assertIn('not three new works',result['source_provenance'])

    def test_eager_crossover_for_42_home_changes(self):
        small=m.synthetic_transition_workload(1)
        tied=m.synthetic_transition_workload(12)
        large=m.synthetic_transition_workload(24)
        self.assertEqual(small['ordered_distinct_modal_transitions'],42)
        self.assertEqual(small['eager_relative_precomputations'],504)
        self.assertEqual(small['eager_relative_table_writes'],504)
        self.assertLess(small['lazy_relative_modular_conversions'],504)
        self.assertEqual(tied['lazy_relative_modular_conversions'],504)
        self.assertGreater(large['lazy_relative_modular_conversions'],504)

    def test_validating_invalid_synthetic_query_count(self):
        for x in (-1,2.5,'4'):
            with self.assertRaises(ValueError):m.synthetic_transition_workload(x)

    def test_optimized_conventional_is_valid_negative_control(self):
        all_scores=prev.scores()
        for events in all_scores.values():
            for q in m.event_queries(events):
                self.assertEqual(m.from_permanent(q),m.from_shared_optimized(q))
        report=m.report()['fair_cost_symmetry']
        self.assertTrue(report['optimized_shared_stable_backing_map_can_tie_permanent'])
        self.assertEqual(report['show_both_label_types_native_permanent_modular_conversions_per_event'],
                         report['show_both_label_types_native_relative_modular_conversions_per_event'])

    def test_results_regeneration(self):
        expected=Path(m.__file__).resolve().parents[1]/'results'/'frame_workloads_v0_22.json'
        self.assertEqual(json.loads(expected.read_text(encoding='utf-8')),m.report())

if __name__=='__main__':unittest.main()
