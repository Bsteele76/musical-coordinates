"""v0.23 formal-meaning boundary: canonical text parsing, equal-information parity.

The Lean typed proofs and this Python text parser are independently checked.
These tests do not claim that spreadsheet legacy codes have been deciphered.
"""
from dataclasses import replace
from pathlib import Path
import json
import unittest
from benchmark import chord_grammar_v0_23 as g


class ChordGrammarTests(unittest.TestCase):
    def test_permanent_twelve_names(self):
        self.assertEqual(g.NAMES,('Do','De','Re','Ri','Mi','Fa','Fo','Sol','Sa','La','Li','Ti'))
        self.assertEqual(g.NAMES[9],'La')
        self.assertEqual(g.NAMES[10],'Li')
        self.assertEqual(g.NAMES[11],'Ti')

    def test_clock_orientation(self):
        self.assertEqual(g.origin(1),9)
        self.assertEqual(g.origin(4),0)
        self.assertEqual(g.origin(9),5)
        self.assertEqual(g.origin(12),8)

    def test_every_generated_packet_roundtrips_both_equal_information_formats(self):
        self.assertEqual(sum(1 for _ in g.generated_corpus()),7056)
        for e in g.generated_corpus():
            self.assertEqual(g.decode(g.encode(e)),e)
            self.assertEqual(g.decode(g.encode(e,True)),e)

    def test_user_authored_chord_examples_roundtrip(self):
        for label,e in g.example_chords().items():
            with self.subTest(label=label):
                self.assertEqual(g.decode(g.encode(e)),e)
                self.assertEqual(g.decode(g.encode(e,True)),e)

    def test_am_construction_is_not_confused_with_home(self):
        am=g.example_chords()['Am_authored_minor_third']
        self.assertEqual(am.root_pc(),9)
        self.assertEqual(am.chord_pcs(),(9,0,4))
        self.assertEqual(g.propose_chord_symbol(am),'Am')
        self.assertEqual(am.home,6)
        self.assertEqual(am.source,1)
        self.assertEqual(am.legacy,'y034')

    def test_root_and_ocean_names_are_not_solfa_ordinals(self):
        c=g.example_chords()['C_sharp_ocean_root']
        self.assertEqual(c.root,1)
        self.assertEqual(g.NAMES[c.root],'De')
        self.assertEqual(c.root_pc(),1)

    def test_legacy_label_preserves_unverified_code_and_unicode(self):
        for e in g.example_chords().values():
            self.assertEqual(g.decode(g.encode(e)).legacy,e.legacy)
        c=g.example_chords()['altered_authored_steps']
        self.assertEqual(c.legacy,'a#/y034')
        self.assertEqual(c.tones,(g.Instruction(-1,3),g.Instruction(5,-6)))
        self.assertEqual(g.decode(g.encode(c,True)).legacy,'a#/y034')

    def test_legacy_changes_cannot_change_sound(self):
        c=g.example_chords()['Am_authored_minor_third']
        changed=replace(c,legacy='user-defined-only')
        self.assertEqual(c.chord_pcs(),changed.chord_pcs())
        self.assertEqual(c.notes,changed.notes)
        self.assertEqual(c.root_pc(),changed.root_pc())

    def test_rehome_changes_only_analytical_home(self):
        c=g.example_chords()['Am_authored_minor_third']
        new=g.rehome(c,1)
        self.assertEqual(new.home,1)
        self.assertEqual(c.chord_pcs(),new.chord_pcs())
        self.assertEqual(c.notes,new.notes)
        self.assertEqual(c.legacy,new.legacy)
        self.assertEqual(c.source,new.source)

    def test_all_collection_reframes_preserve_absolute_chord_sound(self):
        for c in g.example_chords().values():
            for clock in range(1,13):
                reframed=g.reframe_collection(c,clock)
                self.assertEqual(reframed.chord_pcs(),c.chord_pcs())
                self.assertEqual(reframed.bass_pc(),c.bass_pc())
                self.assertEqual(reframed.notes,c.notes)
                self.assertEqual(g.reframe_collection(reframed,c.clock),c)

    def test_canonical_transposition_preserves_internal_addresses(self):
        for c in g.example_chords().values():
            for shift in (-3,-2,-1,0,1,2,3):
                # sample with low and high registered pitches is in legal range
                moved=g.transpose(c,shift)
                self.assertEqual(moved.root,c.root)
                self.assertEqual(moved.bass,c.bass)
                self.assertEqual(moved.home,c.home)
                self.assertEqual(moved.source,c.source)
                self.assertEqual(moved.tones,c.tones)
                self.assertEqual(moved.legacy,c.legacy)
                self.assertEqual(moved.chord_pcs(),tuple((p+shift)%12 for p in c.chord_pcs()))
                self.assertEqual(moved.notes,tuple(replace(n,midi_pitch=n.midi_pitch+shift) for n in c.notes))

    def test_unsafe_registered_pitch_transposition_rejected(self):
        c=g.example_chords()['Am_authored_minor_third']
        with self.assertRaises(ValueError):g.transpose(c,-70)
        with self.assertRaises(ValueError):g.transpose(c,100)
        with self.assertRaises(ValueError):g.transpose(c,1.5)

    def test_registered_voices_preserve_all_eight_fields(self):
        c=g.example_chords()['Am_authored_minor_third']
        self.assertEqual(len(c.notes),3)
        for mode in (False,True):
            restored=g.decode(g.encode(c,mode))
            self.assertEqual(restored.notes,c.notes)
            self.assertEqual(len({n.note_id for n in restored.notes}),3)
            self.assertEqual(len({n.voice for n in restored.notes}),3)

    def test_slash_bass_is_explicit_and_separate_from_recorded_midi(self):
        c=g.example_chords()['C_slash_E_explicit']
        self.assertEqual(g.propose_chord_symbol(c),'C/E')
        self.assertEqual(c.bass_pc(),4)
        self.assertEqual(c.notes,())
        self.assertEqual(g.decode(g.encode(c)).bass,c.bass)

    def test_voicing_mismatches_are_reported_not_silently_changed(self):
        c=g.example_chords()['C_major_regular']
        c=replace(c,notes=(g.RegisteredNote(41,60,0,48,1,0,100,1),
                           g.RegisteredNote(42,61,0,48,2,0,100,1)))
        report=g.chord_vs_registered(c)
        self.assertEqual(report['recorded_nonchord_pitch_classes'],[1])
        self.assertEqual(report['not_sounded_label_pitch_classes'],[4,7])
        self.assertEqual(g.decode(g.encode(c)).notes,c.notes)

    def test_duplicate_midi_ids_are_rejected_without_merging(self):
        note=g.RegisteredNote(9,60,0,48,1,0,100,1)
        with self.assertRaises(ValueError):
            replace(g.example_chords()['C_major_regular'],notes=(note,note))

    def test_same_midi_pitch_distinct_id_and_voice_survive(self):
        c=g.example_chords()['C_major_regular']
        notes=(g.RegisteredNote(7,60,0,48,1,0,90,1),
               g.RegisteredNote(8,60,0,48,2,0,90,1))
        c=replace(c,notes=notes)
        self.assertEqual(g.decode(g.encode(c)).notes,notes)
        self.assertEqual([x.midi_pitch for x in notes],[60,60])

    def test_chord_quality_is_conservative(self):
        c=g.example_chords()['C_major_regular']
        self.assertEqual(g.propose_chord_symbol(c),'C')
        self.assertEqual(g.propose_chord_symbol(g.example_chords()['altered_authored_steps']),None)
        self.assertEqual(g.propose_chord_symbol(g.example_chords()['raw_unicode_label']),None)
        self.assertEqual(g.propose_chord_symbol(g.example_chords()['C_slash_E_explicit']),'C/E')

    def test_invalid_packet_fields_fail_loudly(self):
        c=g.example_chords()['C_major_regular']
        s=g.encode(c)
        bad=[s.replace('MC23C','MC23X'),s.replace('c=4','c=04'),s.replace('h=1','h=0'),
             s.replace('s=1','s=8'),s.replace('t=2:0','t=2:+0'),
             s.replace('r=0','r=12'),s.replace('b=0','b=12'),
             s.replace('t=2:0,4:0','t=2:0,4:0,4:0,1:0,2:0,3:0,4:0,5:0,6:0,7:0,8:0,9:0')]
        for item in bad:
            with self.subTest(packet=item):
                with self.assertRaises(ValueError):g.decode(item)

    def test_field_order_is_not_optional(self):
        c=g.example_chords()['C_major_regular']
        p=g.encode(c)
        toks=p.split('|');toks[1],toks[2]=toks[2],toks[1]
        with self.assertRaises(ValueError):g.decode('|'.join(toks))

    def test_noncanonical_unicode_legacy_rejected(self):
        c=g.example_chords()['raw_unicode_label']
        p=g.encode(c)
        with self.assertRaises(ValueError):g.decode(p.replace('l=','l=FF'))
        with self.assertRaises(ValueError):g.decode(p[:-1])

    def test_empty_chord_and_empty_legacy_differ_from_absent_label(self):
        c=g.Chord(4,1,0,1,(),None,(),None)
        d=replace(c,legacy='')
        self.assertNotEqual(g.encode(c),g.encode(d))
        self.assertEqual(g.decode(g.encode(c)),c)
        self.assertEqual(g.decode(g.encode(d)),d)

    def test_int_validation_rejects_boolean(self):
        with self.assertRaises(ValueError):g.Chord(True,1,0,1,())
        with self.assertRaises(ValueError):g.Instruction(True,0)

    def test_bounded_corpus_has_symmetric_length_outcomes(self):
        r=g.report()
        self.assertEqual(r['generated_cases'],7056)
        self.assertEqual(r['roundtrips_verified'],14112)
        self.assertEqual(r['total_coordinate_characters'],r['total_absolute_characters'])
        self.assertEqual(r['coordinate_shorter_cases'],r['absolute_shorter_cases'])
        self.assertEqual(r['coordinate_shorter_cases']+r['absolute_shorter_cases']+
                         r['equal_length_cases'],7056)

    def test_report_matches_committed_results(self):
        path=Path(g.__file__).resolve().parents[1]/'results'/'chord_grammar_v0_23.json'
        self.assertEqual(json.loads(path.read_text(encoding='utf-8')),g.report())


if __name__=='__main__': unittest.main()
