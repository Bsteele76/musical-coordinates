"""v0.19 — exact longer-passage roundtrip, scope separation, fair comparators."""
from __future__ import annotations

import ast
import json
import unittest
from collections import Counter
from dataclasses import replace
from pathlib import Path

from benchmark import long_form_v0_19 as r
from benchmark import registered_events_v0_16 as v16


class LongFormTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = r.corpus()

    def test_source_inventory_and_count_of_notes(self):
        sources=r.source_fixtures()
        self.assertEqual({k:len(x['notes']) for k,x in sources.items()},
                         {'ode_to_joy_16_bars':62,'amazing_grace_16_bars':34,'greensleeves_8_bars':39})
        self.assertEqual({k:len(x['chord_tags']) for k,x in sources.items()},
                         {'ode_to_joy_16_bars':0,'amazing_grace_16_bars':14,'greensleeves_8_bars':9})

    def test_embedded_abc_exactly_matches_v15_source_literal(self):
        """AST comparison needs no unmounted v0.11 Python dependency locally."""
        earlier=Path(__file__).parents[1]/'benchmark'/'real_passages_v0_15.py'
        if not earlier.exists():
            self.skipTest('v0.15 source unavailable in this particular workspace')
        parsed=ast.parse(earlier.read_text())
        entries=[]
        for node in parsed.body:
            if isinstance(node,ast.Assign) and any(isinstance(x,ast.Name) and x.id=='SCORES' for x in node.targets):
                entries.append(ast.literal_eval(node.value))
        self.assertEqual(len(entries),1)
        for key,entry in r.source_fixtures().items():
            self.assertEqual(entry['abc'],entries[0][key]['abc'])
            self.assertEqual(entry['collection'],entries[0][key]['collection'])
            self.assertEqual(entry['modal'],entries[0][key]['modal'])
            self.assertEqual(entry['source_url'],entries[0][key]['source_url'])

    def test_first_source_pitch_class_preserved_in_authored_register(self):
        for key in r.source_fixtures():
            sources=r.source_fixtures()[key]['notes']
            notes=[n for n in self.cases[key] if n.voice==0]
            self.assertEqual(len(notes),len(sources))
            self.assertEqual([(n.onset_tick,n.duration_ticks,n.midi_pitch%12) for n in notes],
                             [tuple(a) for a in sources])

    def test_chord_annotations_determine_harmony_pitch_classes(self):
        for key in ['amazing_grace_16_bars','greensleeves_8_bars']:
            notes=self.cases[key]
            source=r.source_fixtures()[key]
            for j,(tick,tag) in enumerate(source['chord_tags']):
                end=source['chord_tags'][j+1][0] if j+1<len(source['chord_tags']) else max(t+d for t,d in source['bars'])
                root,pcs=r.harmony_pcs(tag)
                voices=[n for n in notes if n.voice>0 and n.onset_tick==tick]
                self.assertEqual(len(voices),len(pcs))
                self.assertEqual({n.midi_pitch%12 for n in voices},set(pcs))
                self.assertTrue(all(n.duration_ticks==end-tick for n in voices))

    def test_chromatic_score_annotation_remains_an_outsider(self):
        # G-sharp from source E7 in the Am/C-parent GreenSleeves setting.
        notes=self.cases['greensleeves_8_bars']
        self.assertTrue(any(n.midi_pitch%12==8 and n.collection==0 for n in notes))

    def test_ode_accompaniment_is_authored_not_chord_tagged(self):
        self.assertFalse(r.source_fixtures()['ode_to_joy_16_bars']['chord_tags'])
        self.assertEqual({n.voice for n in self.cases['ode_to_joy_16_bars']},{0,1,2,3})

    def test_expected_case_sizes_and_full_information(self):
        self.assertEqual(len(self.cases),8)
        self.assertEqual([len(self.cases[f'controlled_repeated_arrangement_{n:04d}']) for n in r.SCALE_SIZES],list(r.SCALE_SIZES))
        for key, notes in self.cases.items():
            with self.subTest(key=key):
                v16.validate_passage(notes)
                self.assertEqual(len({n.note_id for n in notes}),len(notes))

    def test_all_eight_cases_all_seven_codecs(self):
        for key,notes in self.cases.items():
            for codec in r.SCHEME_NAMES:
                with self.subTest(case=key,codec=codec):
                    encoded=r.encode(notes,codec)
                    self.assertEqual(r.decode(encoded,codec),notes)
                    self.assertEqual(r.encode(r.decode(encoded,codec),codec),encoded)

    def test_all_ten_fields_preserved_in_largest_stress_case(self):
        notes=self.cases['controlled_repeated_arrangement_2048']
        for codec in r.SCHEME_NAMES:
            decoded=r.decode(r.encode(notes,codec),codec)
            self.assertEqual([tuple(vars(n).values()) for n in decoded],
                             [tuple(vars(n).values()) for n in notes])

    def test_voice_delta_reset_is_not_global_reset(self):
        notes=self.cases['controlled_repeated_arrangement_0256']
        text=r.encode(notes,'voice_delta_absolute')
        self.assertEqual(r.decode(text,'voice_delta_absolute'),notes)
        toks=[line.rsplit(',',1)[-1] for line in text.splitlines()]
        self.assertTrue(any(tok=='=' or tok.startswith(('+','-')) for tok in toks))
        self.assertEqual(sum(tok=='=' for tok in toks) > 0,True)

    def test_modal_and_collection_changes_are_explicit(self):
        case=r.analyze_case('stress',self.cases['controlled_repeated_arrangement_1024'])
        self.assertGreater(case['frame_changes'].get('both',0),0)
        self.assertGreater(case['frame_changes'].get('modal_only',0),0)
        self.assertGreater(case['frame_changes'].get('unchanged',0),0)
        self.assertEqual(sum(case['frame_changes'].values()),1024)

    def test_repeated_stress_is_not_score_transcription(self):
        base=self.cases['amazing_grace_16_bars']
        cases=self.cases['controlled_repeated_arrangement_1024']
        self.assertEqual(cases[0].midi_pitch,base[0].midi_pitch)
        self.assertGreater(len(cases),len(base))
        self.assertTrue(all(cases[i].onset_tick<=cases[i+1].onset_tick for i in range(len(cases)-1)))
        self.assertGreater(len({(n.collection,n.modal_center) for n in cases}),2)

    def test_json_baseline_is_canonical_and_strict(self):
        notes=self.cases['ode_to_joy_16_bars']
        stream=r.encode_json(notes)
        self.assertEqual(r.decode_json(stream),notes)
        for broken in (stream+'\n','{\"a\":1}', '[]','[[1,2]]','[[0,0,24,0,0,90,true,0,1,1]]'):
            with self.subTest(broken=broken[:60]),self.assertRaises(ValueError):
                r.decode_json(broken)

    def test_bad_fixture_inputs_and_unknown_schemes_rejected(self):
        with self.assertRaises(ValueError): r.harmony_pcs('H7')
        with self.assertRaises(ValueError): r.repeated_transposed_stress(self.cases['ode_to_joy_16_bars'],0)
        n=self.cases['ode_to_joy_16_bars']
        with self.assertRaises(ValueError):r.encode(n,'wrong')
        with self.assertRaises(ValueError):r.decode('bad','wrong')

    def test_source_data_does_not_contain_author_source_point(self):
        for fixture in r.source_fixtures().values():
            self.assertNotIn('source_point',fixture)
            self.assertNotIn('velocity',fixture)
            self.assertNotIn('midi_pitch',fixture)

    def test_scaling_is_numerically_monotone_in_total_encoded_length(self):
        sizes=list(r.SCALE_SIZES)
        chars=[]
        for n in sizes:
            case=r.analyze_case('growth',self.cases[f'controlled_repeated_arrangement_{n:04d}'])
            chars.append(case['char_counts']['voice_delta_coordinate'])
        self.assertEqual(chars,sorted(chars))

    def test_report_counts_and_fair_absolute_delta_comparison(self):
        report=r.report()
        self.assertEqual(report['events_in_three_score_informed_arrangements'],256)
        self.assertEqual(report['events_in_controlled_stress_cases'],sum(r.SCALE_SIZES))
        self.assertEqual(report['total_event_instances'],4224)
        base=report['score_informed_totals']
        self.assertLess(base['voice_delta_coordinate'],base['coordinate'])
        self.assertLess(base['voice_delta_absolute'],base['absolute_midi'])
        self.assertGreaterEqual(base['voice_delta_coordinate'],base['voice_delta_absolute'])
        self.assertGreater(base['compact_json_absolute'],base['voice_delta_absolute'])

    def test_point_reuse_shared_map_conventional_ties(self):
        for key,notes in self.cases.items():
            c=r.analyze_case(key,notes)['point_knowledge_counts']
            self.assertEqual(c['diatonic_point_lookups'],c['optimized_conventional_shared_map_ties'])
            self.assertEqual(c['diatonic_point_lookups']+c.get('chromatic_outsiders',0),len(notes))


if __name__=='__main__': unittest.main()
