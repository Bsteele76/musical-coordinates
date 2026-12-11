"""Check partial, evidence-backed author-code translation; no invented meanings."""
from dataclasses import replace
from pathlib import Path
import json
import random
import unittest

from benchmark import chord_grammar_v0_23 as g
from benchmark import legacy_chord_decoding_v0_24 as d


class LegacyChordDecodingV24Tests(unittest.TestCase):
    def test_one_confirmed_grammar_rule(self):
        self.assertEqual(d.CONFIRMED, '62')
        self.assertEqual(d.EVIDENCE['62']['status'], 'confirmed')
        self.assertEqual({k for k in d.ORIGINAL_EXAMPLES if d.analyze_surface(k).status == 'confirmed'}, {'62'})

    def test_confirmed_sixtwo_points(self):
        self.assertEqual(d.six_two_point_numbers(), (6,1,3))
        self.assertEqual(d.six_two_offsets(), (9,0,4))
        self.assertEqual(tuple(g.NAMES[i] for i in d.six_two_offsets()), ('La','Do','Mi'))

    def test_c_collection_la_minor(self):
        c=d.decode_confirmed('62',4,6)
        self.assertEqual(c.chord_pcs(), (9,0,4))
        self.assertEqual(g.propose_chord_symbol(c),'Am')
        self.assertEqual((c.root,c.source,c.home,c.legacy),(9,6,6,'62'))

    def test_distinct_construction_perspectives_for_same_sound(self):
        sixtwo=d.decode_confirmed('62',4,6)
        old=g.example_chords()['Am_authored_minor_third']
        self.assertEqual(sixtwo.chord_pcs(),old.chord_pcs())
        self.assertNotEqual(sixtwo.source,old.source)
        self.assertNotEqual(sixtwo.tones,old.tones)
        self.assertNotEqual(sixtwo.legacy,old.legacy)
        self.assertEqual(sixtwo.notes,())

    def test_twelve_collection_rotations(self):
        for clock in range(1,13):
            c=d.decode_confirmed('62',clock,6)
            self.assertEqual(c.chord_pcs(),d.six_two_pitch_classes(clock))
            self.assertEqual(c.source,6)
            self.assertEqual(c.root,9)
            self.assertEqual(g.decode(g.encode(c)),c)
            self.assertEqual(g.decode(g.encode(c,True)),c)

    def test_home_independent_every_collection(self):
        for clock in range(1,13):
            for home in range(1,8):
                c=d.decode_confirmed('62',clock,home)
                self.assertEqual(c.chord_pcs(),d.decode_confirmed('62',clock,1).chord_pcs())
                self.assertEqual(c.home,home)
                self.assertEqual(c.source,6)

    def test_D_collection_B_minor(self):
        self.assertEqual(d.six_two_pitch_classes(6),(11,2,6))
        self.assertEqual(g.propose_chord_symbol(d.decode_confirmed('62',6,2)), 'Bm')

    def test_unknown_not_interpreted(self):
        for label in d.ORIGINAL_EXAMPLES:
            if label != '62':
                self.assertIsNone(d.decode_confirmed(label))
                self.assertIsNone(d.decode_to_mc23_packet(label))
                self.assertEqual(d.analyze_surface(label).status,'undecoded')

    def test_bass_not_inferred_from_slash(self):
        for label in ('a#/y034','i/v034','i/y034','C/E','a/b/c'):
            self.assertIsNone(d.decode_confirmed(label))
            self.assertEqual(d.analyze_surface(label).segments,tuple(label.split('/')))

    def test_legacy_anatomy_is_only_lexical(self):
        entry=d.analyze_surface('a#/y034')
        self.assertEqual(entry.segments,('a#','y034'))
        self.assertIsNone(entry.confirmed_rule)
        self.assertEqual(d.render_surface(entry),'a#/y034')

    def test_exact_surface_preserves_unicode_and_spaces(self):
        for s in ('', ' ', 'Li · ocean / ♯ ◊', 'De/Ri', 'a#//v034', '62 ', ' 62', 'a#\ny034'):
            self.assertEqual(d.render_surface(d.analyze_surface(s)),s)
            self.assertEqual(d.deserialize_label(d.serialize_label(s)),s)

    def test_unknown_but_looks_similar_is_not_interpreted(self):
        for s in ('61','63','12','062','62 ','6:2','6.2','6.5','Y034','y034','a#/62'):
            self.assertIsNone(d.decode_confirmed(s))

    def test_user_clock_and_point_not_conflated(self):
        self.assertEqual(g.origin(4),0)
        self.assertEqual(g.origin(6),2)
        self.assertEqual(d.decode_confirmed('62',4,1).home,1)
        self.assertEqual(d.decode_confirmed('62',4,1).root,9)

    def test_opaque_annotation_onto_independent_chord(self):
        old=g.example_chords()['C_major_regular']
        for label in d.ORIGINAL_EXAMPLES:
            c=d.preserve_on_known_chord(old,label)
            self.assertEqual(c.legacy,label)
            self.assertEqual(c.chord_pcs(),old.chord_pcs())
            self.assertEqual(c.notes,old.notes)
            self.assertEqual((c.bass,c.source,c.tones),(old.bass,old.source,old.tones))
            self.assertEqual(g.decode(g.encode(c)),c)

    def test_annotation_edit_never_changes_recorded_events(self):
        old=g.example_chords()['Am_authored_minor_third']
        updated=d.preserve_on_known_chord(old,'a#/y034')
        self.assertEqual(updated.notes,old.notes)
        self.assertEqual(updated.chord_pcs(),old.chord_pcs())

    def test_annotation_can_be_empty_but_absence_is_separate(self):
        old=g.example_chords()['C_major_regular']
        self.assertIsNone(old.legacy)
        updated=d.preserve_on_known_chord(old,'')
        self.assertEqual(updated.legacy,'')
        self.assertEqual(g.decode(g.encode(updated)),updated)

    def test_length_boundary(self):
        good='a'*200
        self.assertEqual(d.deserialize_label(d.serialize_label(good)),good)
        with self.assertRaises(ValueError): d.serialize_label('a'*201)
        with self.assertRaises(ValueError): d.decode_confirmed('a'*201)

    def test_types_checked(self):
        for value in (None, 62, b'62', ['62']):
            with self.assertRaises(ValueError):d.analyze_surface(value)
        with self.assertRaises(TypeError): d.render_surface('62')
        with self.assertRaises(TypeError): d.preserve_on_known_chord('Am','62')

    def test_invalid_collection_and_home_rejected(self):
        for clock,home in ((0,6),(13,6),(4,0),(4,8),(True,6),(4,True)):
            with self.assertRaises(ValueError):d.decode_confirmed('62',clock,home)

    def test_unknown_code_does_not_bypass_frame_validation(self):
        with self.assertRaises(ValueError):d.decode_confirmed('y034',0,6)

    def test_versioned_transport_and_lowercase_hex(self):
        self.assertEqual(d.serialize_label('62'),'MC24L:3632')
        self.assertEqual(d.deserialize_label('MC24L:3632'),'62')
        for p in ('MC24L:3','MC24L:GG','MC24L:FF','MC24L:3632AA','MC24L:3632\n','MC24L:3632|', 'MC24:3632'):
            with self.assertRaises(ValueError):d.deserialize_label(p)

    def test_transport_distinguishes_missing_and_present_empty(self):
        self.assertEqual(d.serialize_label(''),'MC24L:')
        self.assertEqual(d.deserialize_label('MC24L:'),'')
        with self.assertRaises(ValueError):d.deserialize_label(None)

    def test_transport_lexical_roundtrip_random_corpus(self):
        rng=random.Random(20261211)
        alphabet='y034av#/:Li Do♯◊- '
        for _ in range(2000):
            text=''.join(rng.choice(alphabet) for _ in range(rng.randint(0,80)))
            self.assertEqual(d.deserialize_label(d.serialize_label(text)),text)
            self.assertEqual(d.render_surface(d.analyze_surface(text)),text)

    def test_label_packet_is_not_invented_performance(self):
        known=d.decode_confirmed('62')
        self.assertEqual(known.notes,())
        self.assertIsNone(known.bass)
        self.assertEqual(known.tones,(g.Instruction(2,0),g.Instruction(4,0)))

    def test_existing_full_chord_survives_label_annotation(self):
        example=g.example_chords()['Am_authored_minor_third']
        self.assertEqual(g.decode(g.encode(d.preserve_on_known_chord(example,'v034'))).notes,example.notes)

    def test_all_sourced_surfaces_preserved_all_frames(self):
        for clock in range(1,13):
            for home in range(1,8):
                for label in d.ORIGINAL_EXAMPLES:
                    analysis=d.analyze_surface(label)
                    self.assertEqual(d.render_surface(analysis),label)
                    self.assertEqual(d.deserialize_label(d.serialize_label(label)),label)
                    chord=d.decode_confirmed(label,clock,home)
                    self.assertEqual(chord is not None,label=='62')

    def test_report_deterministic_and_committed(self):
        r=d.report()
        self.assertEqual(r['code_frame_checks'],588)
        self.assertEqual(r['confirmed_mc23_roundtrips'],168)
        self.assertEqual(r['confirmed_spellings'],1)
        self.assertEqual(r['undecoded_spellings'],6)
        self.assertEqual(r['confirmed_62_C_collection_pitch_classes'],[9,0,4])
        p=Path(d.__file__).resolve().parents[1]/'results'/'legacy_chord_decoding_v0_24.json'
        self.assertEqual(json.loads(p.read_text(encoding='utf-8')),r)


if __name__ == '__main__':
    unittest.main()
