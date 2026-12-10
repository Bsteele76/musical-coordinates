"""Tests for multi-source score pilot. Source transcription is a separate audit."""
from __future__ import annotations
import json
import unittest
from pathlib import Path
from dataclasses import replace
from benchmark import polyphonic_corpus_v0_21 as m
from benchmark import published_polyphony_v0_20 as v20
from benchmark import long_form_v0_19 as v19
from benchmark import registered_events_v0_16 as v16

class IndependentScoreTests(unittest.TestCase):
    def test_three_different_published_score_sources(self):
        info=m.source_manifest()
        src=list(info['new_pilots'].values())
        self.assertEqual(info['source_count'],3)
        self.assertEqual(len({s['source_url'] for s in src}),2)
        self.assertTrue(all('mutopiaproject.org' in s['source_url'] for s in src))
        self.assertTrue(all('NOT independently note-audited' in s['source_kind'] for s in src))
        self.assertNotEqual(src[0]['collection_pc'],src[1]['collection_pc'])

    def test_source_provenance_is_explicit(self):
        for key,info in m.source_manifest()['new_pilots'].items():
            with self.subTest(key=key):
                self.assertIn('Public Domain',info['licence'])
                self.assertIn('excerpt',info)
                self.assertIn('manual',info['source_kind'])
                self.assertTrue(info['source_url'].endswith('.pdf'))

    def test_audio_metadata_does_not_imply_historical_intent(self):
        notes=m.scores()
        for name,events in notes.items():
            self.assertEqual({n.modal_center for n in events},{1})
            self.assertEqual({n.velocity for n in events},{85})
            self.assertEqual({n.source_point for n in events},{1})

    def test_source_separation_and_voices(self):
        corpus=m.scores()
        self.assertEqual(len(corpus),3)
        self.assertEqual(len(corpus['bwv269_four_part_full']),223)
        self.assertEqual(len(corpus['bwv510_two_staff_excerpt']),15)
        self.assertEqual(len(corpus['bwv347_four_part_excerpt']),16)
        self.assertEqual([len({n.voice for n in row}) for row in corpus.values()],[4,2,4])

    def test_excerpts_have_aligned_duration_by_voice(self):
        for name,notes in m.scores().items():
            endpoints={v:max(n.onset_tick+n.duration_ticks for n in notes if n.voice==v)
                       for v in sorted({n.voice for n in notes})}
            self.assertEqual(len(set(endpoints.values())),1,(name,endpoints))

    def test_stable_reproducible_note_ids_and_order(self):
        for key,notes in m.scores().items():
            with self.subTest(score=key):
                v16.validate_passage(notes)
                self.assertEqual([n.note_id for n in notes],list(range(len(notes))))
                self.assertEqual(notes,sorted(notes,key=lambda n:(n.onset_tick,n.note_id)))

    def test_full_ten_field_roundtrip_all_codecs(self):
        for key,notes in m.scores().items():
            for codec in m.CODECS:
                with self.subTest(score=key,codec=codec):
                    encoded=v19.encode(notes,codec)
                    self.assertEqual(v19.decode(encoded,codec),notes)
                    self.assertEqual(v19.encode(v19.decode(encoded,codec),codec),encoded)

    def test_repeated_pitches_and_simultaneity_not_collapsed(self):
        for key,notes in m.scores().items():
            stats=m.stats(notes)
            self.assertGreater(stats['cross_voice_overlap_pairs'],0)
            self.assertEqual(stats['events'],len(notes))

    def test_two_stave_pilot_is_not_called_satb(self):
        info=m.source_manifest()['new_pilots']['bwv510_two_staff_excerpt']
        self.assertEqual(len(info['voices']),2)
        self.assertIn('treble and bass staves only',info['excerpt'].lower())

    def test_analytical_modal_pivots_preserve_sounding_notes(self):
        for name,notes in m.scores().items():
            with self.subTest(score=name):
                shifted=m.change_centers_for_stress(notes)
                self.assertEqual([n.midi_pitch for n in notes],[n.midi_pitch for n in shifted])
                self.assertEqual([n.duration_ticks for n in notes],[n.duration_ticks for n in shifted])
                self.assertGreater(len({n.modal_center for n in shifted}),1)
                for codec in m.CODECS:
                    self.assertEqual(v19.decode(v19.encode(shifted,codec),codec),shifted)

    def test_midi_vs_coordinate_same_information(self):
        for name,notes in m.scores().items():
            with self.subTest(score=name):
                absolute=v19.decode(v19.encode(notes,'voice_delta_absolute'),'voice_delta_absolute')
                coord=v19.decode(v19.encode(notes,'voice_delta_coordinate'),'voice_delta_coordinate')
                self.assertEqual(absolute,coord)
                self.assertEqual(coord,notes)

    def test_bad_inputs_rejected(self):
        with self.assertRaises(ValueError): m.new_pilot_events('missing')
        with self.assertRaises(ValueError): m.stats([])

    def test_results_regeneration(self):
        f=Path(m.__file__).resolve().parents[1]/'results'/'polyphonic_corpus_v0_21.json'
        self.assertEqual(json.loads(f.read_text()),m.report())
        self.assertEqual(m.report()['work_count'],3)

    def test_older_v20_compatibility_not_rewritten(self):
        self.assertEqual(m.scores()['bwv269_four_part_full'],v20.make_notes('full'))

if __name__=='__main__':unittest.main()
