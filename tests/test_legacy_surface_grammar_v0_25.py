"""v0.25: no assumed meanings for unresolved user-supplied chord symbols."""
from dataclasses import replace
from pathlib import Path
import json
import random
import unittest

from benchmark import chord_grammar_v0_23 as g
from benchmark import legacy_chord_decoding_v0_24 as old
from benchmark import legacy_surface_grammar_v0_25 as s


class LegacySurfaceGrammarV25Tests(unittest.TestCase):
    def test_62_stays_only_confirmed_chord(self):
        known=[c for c in old.ORIGINAL_EXAMPLES if s.review(c).documented_chord]
        self.assertEqual(known,['62'])

    def test_original_code_spans(self):
        r=s.review('a#/y034')
        self.assertEqual([(t.kind,t.raw,t.start,t.end) for t in r.lexemes],
                         [('letters','a',0,1),('sharp','#',1,2),('slash','/',2,3),
                          ('letters','y',3,4),('digits','034',4,7)])
        self.assertEqual(s.render(r),'a#/y034')

    def test_y_v_i_not_promoted(self):
        for text in ('y034','v034','i/v034','i/y034','a#/y034','4:4034'):
            self.assertFalse(s.review(text).documented_chord)
            self.assertIsNone(s.get_confirmed_typed_chord(s.review(text),4,6))

    def test_ascii_digits_are_not_split_into_degrees(self):
        tokens=s.tokenize('y034')
        self.assertEqual([(x.kind,x.raw) for x in tokens],[('letters','y'),('digits','034')])
        self.assertEqual(s.reassemble(tokens),'y034')

    def test_colon_in_misleading_code_is_not_frame(self):
        self.assertIsNone(s.parse_frame('4:4034'))
        self.assertIsNone(s.review('4:4034',s.FRAME_FIELD).frame)
        self.assertIsNone(s.review('4:4034',s.CHORD_FIELD).frame)

    def test_valid_frame_is_context_dependent(self):
        r=s.review('4:6',s.FRAME_FIELD)
        self.assertEqual(r.frame,s.Frame(4,6))
        self.assertFalse(r.documented_chord)
        c=s.review('4:6',s.CHORD_FIELD)
        self.assertIsNone(c.frame)
        self.assertFalse(c.documented_chord)

    def test_62_not_6_colon_2(self):
        self.assertTrue(s.review('62').documented_chord)
        self.assertIsNone(s.parse_frame('62'))
        self.assertEqual(s.parse_frame('6:2'),s.Frame(6,2))
        self.assertIsNone(s.get_confirmed_typed_chord(s.review('6:2'),6,2))

    def test_all_84_frame_codes_strict(self):
        for c in range(1,13):
            for h in range(1,8):
                t=f'{c}:{h}'
                obj=s.review(t,s.FRAME_FIELD)
                self.assertEqual(obj.frame,s.Frame(c,h))
                self.assertEqual(obj.frame.display(),t)
                self.assertEqual(s.decode(s.encode(obj)),obj)

    def test_invalid_frame_ranges_and_alternative_syntax(self):
        for t in ('0:1','13:2','12:8','4:0','04:6','4:06','4 :6','4:6 ','4-6',
                  '4:4034','62','6.2','C:6','٤:٦','1:7:2','',':','4:',':6'):
            self.assertIsNone(s.parse_frame(t),t)

    def test_surface_binary_and_unicode_lossless(self):
        for t in ('',' ', 'y034','a#//y034','⚡ / ♯ / 6.5', 'Do\nRe\tMi','Li・De',
                  'abc:2','\u0000\uffff', 'a'+ '\u0301'):
            for field in (s.CHORD_FIELD,s.FRAME_FIELD):
                r=s.review(t,field)
                self.assertEqual(s.render(r),t)
                self.assertEqual(s.decode(s.encode(r)),r)
                self.assertEqual(s.reassemble(s.tokenize(t)),t)

    def test_tokenization_is_contiguous_and_exact(self):
        for original in old.ORIGINAL_EXAMPLES:
            r=s.review(original)
            pos=0
            for token in r.lexemes:
                self.assertEqual(token.start,pos)
                self.assertEqual(token.raw,original[token.start:token.end])
                pos=token.end
            self.assertEqual(pos,len(original))

    def test_empty_text_has_no_tokens(self):
        self.assertEqual(s.tokenize(''),())
        self.assertEqual(s.reassemble(()),'')
        self.assertEqual(s.review('').lexemes,())

    def test_case_and_punctuation_not_normalized(self):
        a=s.review('a#/y034'); b=s.review('A♯/Y034')
        self.assertNotEqual(s.encode(a),s.encode(b))
        self.assertEqual(s.render(a),'a#/y034')
        self.assertEqual(s.render(b),'A♯/Y034')

    def test_per_codepoint_indices_documented(self):
        r=s.review('♯a\u0301')
        self.assertEqual(r.lexemes[0].start,0)
        self.assertEqual(r.lexemes[-1].end,len('♯a\u0301'))

    def test_label_length_limit(self):
        self.assertEqual(s.reassemble(s.tokenize('a'*200)),'a'*200)
        with self.assertRaises(ValueError):s.tokenize('a'*201)
        with self.assertRaises(ValueError):s.review('a'*201)

    def test_surface_canonical_schema(self):
        r=s.review('a#/y034')
        p=s.encode(r)
        self.assertTrue(p.startswith('["MC25S","chord",'))
        self.assertEqual(s.decode(p),r)

    def test_packet_corruption_detected(self):
        source=s.encode(s.review('y034'))
        bad_packets=[
            source.replace('"MC25S"','"BAD"'),
            source.replace('"letters"','"digits"'),
            source.replace('"y"','"Y"',1)+' ',
            '{"something":true}',
            'null','42', '[]', '""',
            ' ["MC25S","chord",[["letters","y"],["digits","034"]]]',
            '["MC25S","chord",[["letters","y"],["digits","034"]],{}]',
            '["MC25S","chord",[["letters","y"],["bogus","034"]]]',
            '["MC25S","chord",[["letters","y"],["digits",""]]]',
            '["MC25S","chord",[["letters","y"],["letters","y"]]]'
        ]
        for p in bad_packets:
            with self.subTest(packet=p):
                with self.assertRaises(ValueError):s.decode(p)

    def test_noncanonical_runs_and_separators_rejected(self):
        with self.assertRaises(ValueError):
            s.reassemble((s.Lexeme('letters','y',0,1),s.Lexeme('letters','x',1,2)))
        with self.assertRaises(ValueError):
            s.reassemble((s.Lexeme('slash','//',0,2),))
        with self.assertRaises(ValueError):
            s.reassemble((s.Lexeme('digits','2',1,2),))

    def test_known_chord_semantics_v24_consistent(self):
        for c in range(1,13):
            for h in range(1,8):
                reviewed=s.review('62')
                chord=s.get_confirmed_typed_chord(reviewed,c,h)
                self.assertIsNotNone(chord)
                self.assertEqual(chord.chord_pcs(),old.six_two_pitch_classes(c))
                self.assertEqual(chord.home,h)
                self.assertEqual(g.decode(g.encode(chord)),chord)

    def test_unknown_surfaces_no_bass_or_chord_inference(self):
        for raw in ('a#/y034','i/v034','i/y034','C/E','y034'):
            self.assertIsNone(s.get_confirmed_typed_chord(s.review(raw),4,6))

    def test_lexical_metadata_must_not_change_typed_note_events(self):
        chord=g.example_chords()['Am_authored_minor_third']
        for raw in old.ORIGINAL_EXAMPLES:
            edited=old.preserve_on_known_chord(chord,s.render(s.review(raw)))
            self.assertEqual(edited.notes,chord.notes)
            self.assertEqual(edited.bass,chord.bass)
            self.assertEqual(edited.source,chord.source)
            self.assertEqual(edited.tones,chord.tones)
            self.assertEqual(edited.chord_pcs(),chord.chord_pcs())

    def test_surface_field_validation(self):
        for f in ('', 'music', 'unknown', None, True):
            with self.assertRaises(ValueError):s.review('62',f)
        with self.assertRaises(ValueError):s.get_confirmed_typed_chord(s.review('4:6',s.FRAME_FIELD),4,6)

    def test_surface_review_forgery_rejected(self):
        r=s.review('y034')
        with self.assertRaises(ValueError):replace(r,documented_chord=True)
        with self.assertRaises(ValueError):replace(r,raw='Y034')
        with self.assertRaises(ValueError):replace(r,frame=s.Frame(4,6))

    def test_generated_random_lexical_roundtrips(self):
        rng=random.Random(20261211)
        alphabet='y034av#/:Li Do♯◊-\t\nα' + '🜁'
        for _ in range(4000):
            t=''.join(rng.choice(alphabet) for _ in range(rng.randrange(0,120)))
            r=s.review(t, rng.choice((s.CHORD_FIELD,s.FRAME_FIELD)))
            self.assertEqual(s.reassemble(r.lexemes),t)
            self.assertEqual(s.decode(s.encode(r)),r)

    def test_report_saved_results_match(self):
        path=Path(__file__).resolve().parents[1]/'results'/'legacy_surface_grammar_v0_25.json'
        self.assertEqual(json.loads(path.read_text(encoding='utf-8')),s.report())

    def test_sourced_example_count(self):
        self.assertEqual(len(old.ORIGINAL_EXAMPLES),7)
        self.assertEqual(sum(s.review(x).documented_chord for x in old.ORIGINAL_EXAMPLES),1)


if __name__=='__main__': unittest.main()
