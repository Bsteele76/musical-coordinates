"""Source-limited semantic bridge: no inference from unknown chord spellings."""
import json
import random
import unittest
from dataclasses import replace
from pathlib import Path

from benchmark import chord_grammar_v0_23 as g
from benchmark import legacy_chord_decoding_v0_24 as v24
from benchmark import legacy_surface_grammar_v0_25 as v25
from benchmark import semantic_rules_v0_26 as v


class SemanticRulesV26Tests(unittest.TestCase):
    def test_rule_whitelist_is_exact(self):
        self.assertEqual(tuple(v.RULES),('62','63','53','6/12','6/42'))

    def test_confirmed_code_is_not_promoted_from_v24(self):
        self.assertEqual(tuple(x for x in v.RULES if v.RULES[x].evidence==v.CONFIRMED_EXAMPLE),('62',))
        self.assertEqual(v24.CONFIRMED,'62')

    def test_documented_but_not_confirmed_examples(self):
        self.assertEqual({x for x,r in v.RULES.items() if r.evidence==v.DOCUMENTED_BLUEPRINT},{'63','53'})

    def test_experimental_template_evidence(self):
        self.assertEqual({x for x,r in v.RULES.items() if r.evidence==v.EXPERIMENTAL_BLUEPRINT},{'6/12','6/42'})

    def test_six_two_c_notes(self):
        self.assertEqual(v.to_typed_chord('62').chord_pcs(),(9,0,4))

    def test_six_three_c_notes(self):
        self.assertEqual(v.to_typed_chord('63').chord_pcs(),(9,0,4,7))

    def test_five_three_c_notes(self):
        self.assertEqual(v.to_typed_chord('53').chord_pcs(),(7,11,2,5))

    def test_six_two_d_notes(self):
        self.assertEqual(v.to_typed_chord('62',6,2).chord_pcs(),(11,2,6))

    def test_experimental_sources_same_sound(self):
        self.assertEqual(v.to_typed_chord('6/12').chord_pcs(),v.to_typed_chord('6/42').chord_pcs())
        self.assertEqual(v.to_typed_chord('6/12').chord_pcs(),(9,1,4))

    def test_experimental_sources_different_authored_instructions(self):
        a=v.to_typed_chord('6/12')
        b=v.to_typed_chord('6/42')
        self.assertNotEqual(a.source,b.source)
        self.assertEqual((a.source,b.source),(1,4))
        self.assertNotEqual(a,b)

    def test_template_source_not_sounding_point_labels(self):
        r=v.RULES['6/12']
        self.assertEqual(v.source_template_points(r),('Do','Mi','Sol'))
        self.assertEqual(v.sounding_location_names(v.to_typed_chord('6/12')),('La','De','Mi'))

    def test_second_template_source_point_names(self):
        self.assertEqual(v.source_template_points(v.RULES['6/42']),('Fa','La','Do'))
        self.assertEqual(v.sounding_location_names(v.to_typed_chord('6/42')),('La','De','Mi'))

    def test_documented_stack_point_names(self):
        self.assertEqual(v.sounding_location_names(v.to_typed_chord('63')),('La','Do','Mi','Sol'))
        self.assertEqual(v.sounding_location_names(v.to_typed_chord('53')),('Sol','Ti','Re','Fa'))

    def test_unknown_y_v_i_codes_are_not_decoded(self):
        for x in v.UNRESOLVED_SPELLINGS:
            self.assertIsNone(v.get_rule(x),x)
            self.assertIsNone(v.to_typed_chord(x),x)
            self.assertEqual(v.review(x).evidence,v.UNRESOLVED)

    def test_unknown_slash_never_auto_bass(self):
        for x in ('a#/y034','i/v034','i/y034','6/11','6/62','C/E'):
            self.assertIsNone(v.to_typed_chord(x))

    def test_baseline_slash_bass_distinct_from_template_code(self):
        for x in ('6/12','6/42'):
            self.assertIsNone(v.to_typed_chord(x).bass)

    def test_colon_frame_not_chord(self):
        self.assertIsNone(v.to_typed_chord('4:6'))
        self.assertIsNone(v.to_typed_chord('4:4034'))
        self.assertEqual(v25.parse_frame('4:6'),v25.Frame(4,6))

    def test_legacy_text_exact(self):
        for x in v.RULES:
            self.assertEqual(v.to_typed_chord(x).legacy,x)

    def test_no_invented_registered_notes(self):
        for x in v.RULES:
            self.assertEqual(v.to_typed_chord(x).notes,())

    def test_no_invented_bass(self):
        for x in v.RULES:
            self.assertIsNone(v.to_typed_chord(x).bass)

    def test_root_semitone_address_not_point_number(self):
        self.assertEqual(v.to_typed_chord('62').root,9)
        self.assertEqual(v.to_typed_chord('53').root,7)

    def test_home_independence_all_valid_frames(self):
        for code in v.RULES:
            for c in range(1,13):
                original=v.to_typed_chord(code,c,1)
                for h in range(1,8):
                    updated=v.to_typed_chord(code,c,h)
                    self.assertEqual(updated.chord_pcs(),original.chord_pcs())
                    self.assertEqual(updated.tones,original.tones)
                    self.assertEqual(updated.source,original.source)

    def test_transposition_twelve_collections(self):
        for raw in v.RULES:
            template=v.to_typed_chord(raw,4,6)
            for delta in range(12):
                moved=g.transpose(template,delta)
                expected=tuple((p+delta)%12 for p in template.chord_pcs())
                self.assertEqual(moved.chord_pcs(),expected)
                self.assertEqual(moved.legacy,raw)
                self.assertEqual(moved.source,template.source)

    def test_reframe_without_renaming_instructions(self):
        for raw in v.RULES:
            before=v.to_typed_chord(raw,4,6)
            after=g.reframe_collection(before,9)
            self.assertEqual(after.chord_pcs(),before.chord_pcs())
            self.assertEqual(after.legacy,raw)
            self.assertEqual(after.tones,before.tones)

    def test_mc23_typed_roundtrip_each_evidence_kind(self):
        for code in v.RULES:
            a=v.to_typed_chord(code)
            self.assertEqual(g.decode(g.encode(a)),a)
            self.assertEqual(g.decode(g.encode(a,True)),a)

    def test_semantic_packet_roundtrip_source_cases(self):
        for code in (*v.RULES,*v.UNRESOLVED_SPELLINGS):
            for clock,home in ((4,6),(6,2),(9,4)):
                item=v.review(code,clock,home)
                self.assertEqual(v.decode(v.encode(item)),item)

    def test_semantic_packet_reject_modified_evidence(self):
        packet=v.encode(v.review('6/42'))
        x=json.loads(packet)
        x[4]=v.CONFIRMED_EXAMPLE
        with self.assertRaises(ValueError):v.decode(json.dumps(x,separators=(',',':')))

    def test_semantic_packet_reject_forged_chord(self):
        x=json.loads(v.encode(v.review('y034')))
        x[6]=g.encode(v.to_typed_chord('62'))
        with self.assertRaises(ValueError):v.decode(json.dumps(x,separators=(',',':')))

    def test_semantic_packet_reject_modified_rule_name(self):
        x=json.loads(v.encode(v.review('63')))
        x[5]='62'
        with self.assertRaises(ValueError):v.decode(json.dumps(x,separators=(',',':')))

    def test_semantic_packet_reject_wrong_lexical_field(self):
        x=json.loads(v.encode(v.review('62')))
        x[1]=v25.encode(v25.review('62',v25.FRAME_FIELD))
        with self.assertRaises(ValueError):v.decode(json.dumps(x,separators=(',',':')))

    def test_semantic_packet_reject_noncanonical_json(self):
        packet=v.encode(v.review('62'))
        with self.assertRaises(ValueError):v.decode(' '+packet)
        with self.assertRaises(ValueError):v.decode(packet+' ')

    def test_semantic_packet_reject_wrong_types(self):
        packet=v.encode(v.review('62'))
        for index,bad in ((2,True),(3,3.0),(1,None)):
            x=json.loads(packet);x[index]=bad
            with self.assertRaises(ValueError):v.decode(json.dumps(x,separators=(',',':')))

    def test_missing_and_malformed_packets(self):
        for source in ('','[]','null','{}','["MC26R"]','[1,2,3]', 'not-json'):
            with self.assertRaises(ValueError):v.decode(source)

    def test_source_rule_validation(self):
        with self.assertRaises(ValueError):
            v.Rule('test',8,1,(2,),v.CONFIRMED_EXAMPLE,'source')
        with self.assertRaises(ValueError):
            v.Rule('test',6,0,(2,),v.CONFIRMED_EXAMPLE,'source')
        with self.assertRaises(ValueError):
            v.Rule('test',6,6,(2,5),v.CONFIRMED_EXAMPLE,'source')
        with self.assertRaises(ValueError):
            v.Rule('test',6,6,(2,4),'unsupported','source')

    def test_cannot_upgrade_unknown_review(self):
        item=v.review('y034')
        with self.assertRaises(ValueError):replace(item,evidence=v.CONFIRMED_EXAMPLE)
        with self.assertRaises(ValueError):replace(item,rule=v.RULES['62'])

    def test_source_labels_preserved_in_unknown_unicode(self):
        for raw in ('⚡ / ♯', 'á', 'Li・De', 'g#-6', ''):
            item=v.review(raw)
            self.assertEqual(item.evidence,v.UNRESOLVED)
            self.assertEqual(v.decode(v.encode(item)).raw,raw)

    def test_registered_note_fields_preserved_by_annotation(self):
        original=g.example_chords()['Am_authored_minor_third']
        for code in v.RULES:
            edited=v24.preserve_on_known_chord(original,code)
            self.assertEqual(edited.notes,original.notes)
            self.assertEqual(edited.bass,original.bass)
            self.assertEqual(edited.chord_pcs(),original.chord_pcs())

    def test_full_grid_context_packet_roundtrip(self):
        for clock in range(1,13):
            for home in range(1,8):
                for code in v.RULES:
                    self.assertEqual(v.decode(v.encode(v.review(code,clock,home))),v.review(code,clock,home))

    def test_random_unknown_spellings_do_not_gain_semantics(self):
        rng=random.Random(20261211)
        symbols='a#y0v/34i:Li.♯'
        for _ in range(3000):
            raw=''.join(rng.choice(symbols) for _ in range(rng.randrange(0,35)))
            if raw in v.RULES:continue
            self.assertIsNone(v.to_typed_chord(raw))
            self.assertEqual(v.decode(v.encode(v.review(raw))).raw,raw)

    def test_report_matches_fixture(self):
        actual=v.report()
        file=Path(__file__).resolve().parents[1]/'results'/'semantic_rules_v0_26.json'
        self.assertEqual(actual,json.loads(file.read_text(encoding='utf-8')))

    def test_source_categories_are_not_autocomplete_grammar(self):
        for raw in ('64','54','6/52','6/13','7/42','6/42.','6/420'):
            self.assertIsNone(v.to_typed_chord(raw),raw)

    def test_no_v23_typed_chord_for_unresolved(self):
        for raw in v.UNRESOLVED_SPELLINGS:
            self.assertIsNone(v.review(raw).constructed)

    def test_old_v25_gate_remains_conservative(self):
        for raw in ('63','53','6/12','6/42'):
            self.assertIsNone(v25.get_confirmed_typed_chord(v25.review(raw),4,6))

if __name__=='__main__':unittest.main()
