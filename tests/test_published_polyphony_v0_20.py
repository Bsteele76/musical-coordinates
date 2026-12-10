"""v0.20 source-derived SATB pilot tests; no invented historical backing voices."""
from __future__ import annotations
import unittest
from collections import Counter
from dataclasses import replace
from benchmark import published_polyphony_v0_20 as m
from benchmark import registered_events_v0_16 as v16
from benchmark import long_form_v0_19 as v19

class PublishedPolyphonyTests(unittest.TestCase):
    def test_source_is_one_named_independent_published_work(self):
        fixture=m.source()
        self.assertIn('BWV 269',fixture['work'])
        self.assertIn('commons.wikimedia.org',fixture['source'])
        self.assertEqual(len(fixture['voices']),4)
        self.assertEqual(fixture['sections'],['A','B'])
        self.assertIn('Public Domain',fixture['source_licence'])

    def test_normalized_sections_have_aligned_voice_durations(self):
        sections=m.source_sections()
        self.assertEqual(set(sections),{'A','B'})
        for section,voices in sections.items():
            self.assertEqual(set(voices),set(m.VOICE_ORDER))
            durations={v:max(t+d for t,d,p in arr) for v,arr in voices.items()}
            self.assertEqual(len(set(durations.values())),1,(section,durations))
            self.assertGreater(next(iter(durations.values())),0)

    def test_first_chord_is_exact_registered_sounding_pitches(self):
        events=m.make_notes('A')
        self.assertEqual({n.voice:n.midi_pitch for n in events if n.onset_tick==0},
                         {0:67,1:62,2:59,3:43})
        self.assertEqual({n.channel for n in events},{0,1,2,3})
        self.assertTrue(all(n.collection==7 and n.modal_center==1 for n in events))

    def test_source_counts_are_polyphonic_and_not_v19_arrangements(self):
        cases={s:m.make_notes(s) for s in ('A','B','full')}
        self.assertEqual(len(cases['A']),77)
        self.assertEqual(len(cases['B']),146)
        self.assertEqual(len(cases['full']),223)
        self.assertTrue(all(len({n.voice for n in events})==4 for events in cases.values()))
        self.assertEqual(sum(len(m.source_sections()['A'][v]) for v in m.VOICE_ORDER),77)
        self.assertNotIn('generated_accompaniment',m.source())

    def test_ties_are_merged_for_sounding_note_events(self):
        b=m.source_sections()['B']
        self.assertEqual(b['Alto'][0],(0,72,67))
        self.assertTrue(any(d>96 for t,d,p in b['Bass']) or any(d==96 for t,d,p in b['Bass']))

    def test_four_part_independence_and_simultaneity(self):
        notes=m.make_notes('full')
        s=m.stats(notes)
        self.assertEqual(s['voices'],4)
        self.assertGreater(s['simultaneous_cross_voice_overlap_events'],0)
        self.assertGreater(len({n.midi_pitch for n in notes}),12)
        for voice in range(4):
            self.assertGreater(sum(n.voice==voice for n in notes),10)

    def test_each_source_event_has_unambiguous_identity(self):
        notes=m.make_notes('full')
        self.assertEqual(set(n.note_id for n in notes),set(range(len(notes))))
        self.assertEqual(notes,sorted(notes,key=lambda n:(n.onset_tick,n.note_id)))
        v16.validate_passage(notes)

    def test_all_seven_equal_information_codecs_roundtrip(self):
        for section in ('A','B','full'):
            events=m.make_notes(section)
            for codec in m.SCHEMES:
                with self.subTest(section=section,codec=codec):
                    raw=v19.encode(events,codec)
                    self.assertEqual(v19.decode(raw,codec),events)
                    self.assertEqual(v19.encode(v19.decode(raw,codec),codec),raw)

    def test_modal_pivots_clearly_marked_analyst_only(self):
        base=m.make_notes('full')
        shifted=m.with_analyst_mode_pivots(base)
        self.assertEqual([n.midi_pitch for n in base],[n.midi_pitch for n in shifted])
        self.assertEqual([n.onset_tick for n in base],[n.onset_tick for n in shifted])
        self.assertGreater(len({n.modal_center for n in shifted}),1)
        self.assertTrue(all(n.collection==7 for n in shifted))
        for codec in m.SCHEMES:
            self.assertEqual(v19.decode(v19.encode(shifted,codec),codec),shifted)

    def test_unknown_token_tie_and_section_rejected(self):
        for txt in ['bad',"sol'4~ re'4",'do-1',"fad'0"]:
            with self.subTest(txt=txt),self.assertRaises(ValueError):m.normalize_voice(txt,'test')
        with self.assertRaises(ValueError):m.make_notes('C')

    def test_optimized_absolute_baseline_has_same_fields(self):
        n=m.make_notes('full')
        a=v19.decode(v19.encode(n,'voice_delta_absolute'),'voice_delta_absolute')
        c=v19.decode(v19.encode(n,'voice_delta_coordinate'),'voice_delta_coordinate')
        self.assertEqual(a,c)
        self.assertEqual(c,n)
        self.assertTrue(all(vars(a[i])==vars(c[i]) for i in range(len(n))))

    def test_results_match_saved_report(self):
        from pathlib import Path
        import json
        saved=Path(m.__file__).resolve().parents[1]/'results'/'published_polyphony_v0_20.json'
        self.assertEqual(json.loads(saved.read_text()),m.report())
        self.assertEqual(m.report()['source_work_count'],1)
        self.assertEqual(len(m.report()['cases']),4)

if __name__=='__main__': unittest.main()
