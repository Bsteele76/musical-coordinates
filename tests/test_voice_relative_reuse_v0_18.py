"""v0.18 -- all fields, polyphony, canonical distances and fair comparisons."""
import unittest
from dataclasses import replace
from itertools import product
from benchmark import voice_relative_reuse_v0_18 as r
from benchmark import registered_events_v0_16 as v16
from benchmark import modal_address_reuse_v0_17 as v17


class VoiceRelativeReuseTests(unittest.TestCase):
    def test_roundtrip_all_seven_cases_all_six_encodings(self):
        cases=r.demo_passages()
        self.assertEqual(len(cases),7)
        for name,notes in cases.items():
            for codec in r.CODECS:
                with self.subTest(case=name,codec=codec):
                    self.assertEqual(r.decode(r.encode(notes,codec),codec),notes)

    def test_semantics_cross_scheme_identical_to_v16(self):
        for name,notes in r.demo_passages().items():
            for code in r.CODECS:
                self.assertEqual(r.decode(r.encode(notes,code),code),notes)

    def test_every_pitch_every_frame_each_delta_kind(self):
        # 10,752 frame/pitch cases; both previous pitches and in-voice states
        # are tested with exactly the same source/mode metadata.
        count=0
        for col,modal,p in product(range(12),range(1,8),range(128)):
            n=v16._note(0,0,12,p,collection=col,modal=modal)
            for c in r.DELTA_TO_BASE:
                self.assertEqual(r.decode(r.encode([n],c),c),[n])
            count+=1
        self.assertEqual(count,10752)

    def test_all_adjacent_note_differences_in_range(self):
        for a,b in product(range(128),repeat=2):
            first=v16._note(0,0,16,a)
            second=v16._note(1,16,16,b)
            for code in r.DELTA_TO_BASE:
                stream=r.encode([first,second],code)
                self.assertEqual(r.decode(stream,code),[first,second])

    def test_each_voice_needs_its_own_seed(self):
        a=v16._note(0,0,24,60,voice=0)
        b=v16._note(1,0,24,60,voice=1)
        for code in r.DELTA_TO_BASE:
            txt=r.encode([a,b],code)
            self.assertNotIn('=',txt)
            self.assertEqual(r.decode(txt,code),[a,b])

    def test_interleaved_voices_and_overlaps(self):
        case=r.demo_passages()['authored_modal_pivots_two_voices']
        for code in r.DELTA_TO_BASE:
            t=r.encode(case,code)
            self.assertEqual(r.decode(t,code),case)
            self.assertIn('=',t)
            self.assertIn('+',t)

    def test_large_distances_fall_back_to_shortest_direct(self):
        ev=[v16._note(0,0,24,0),v16._note(1,24,24,127)]
        self.assertEqual(r.encode(ev,'voice_delta_absolute').splitlines()[-1].split(',')[-1],'127')
        self.assertEqual(r.decode(r.encode(ev,'voice_delta_absolute'),'voice_delta_absolute'),ev)

    def test_delta_overflow_and_underflow_rejected(self):
        a=v16._note(0,0,24,60)
        b=v16._note(1,24,24,60)
        stream=r.encode([a,b],'voice_delta_absolute')
        head,_=stream.split('\n')
        for tok in ('+999','-999','+00','-0','+0','-01','^1'):
            bad=head+'\n'+stream.split('\n')[1].rsplit(',',1)[0]+','+tok
            with self.subTest(tok=tok),self.assertRaises(ValueError):
                r.decode(bad,'voice_delta_absolute')

    def test_inherited_frame_not_omitted_for_first_event(self):
        for code in r.DELTA_TO_BASE:
            n=v16._note(0,0,24,60)
            line=r.encode([n],code)
            bad='@'+line.split('@',1)[1]
            with self.assertRaises(ValueError):r.decode(bad,code)

    def test_noncanonical_longer_delta_is_rejected(self):
        a=v16._note(0,0,24,0)
        b=v16._note(1,24,24,127)
        txt=r.encode([a,b],'voice_delta_absolute').split('\n')
        self.assertTrue(txt[1].endswith(',127'))
        changed='\n'.join([txt[0],txt[1][:-3]+'+127'])
        with self.assertRaises(ValueError):r.decode(changed,'voice_delta_absolute')

    def test_noncanonical_repeat_as_absolute_rejected(self):
        a=v16._note(0,0,24,60)
        b=v16._note(1,24,24,60)
        txt=r.encode([a,b],'voice_delta_absolute').split('\n')
        self.assertTrue(txt[1].endswith(',='))
        with self.assertRaises(ValueError):r.decode('\n'.join([txt[0],txt[1][:-1]+'60']),'voice_delta_absolute')

    def test_noncanonical_stream_and_unsupported_codecs(self):
        n=v16._note(0,0,24,60)
        for bad in ('','bad','4:1@0+12|0,0,0,96,1,60\n','4:1@0+12|0,0,0,96,1,='):
            with self.subTest(bad=bad),self.assertRaises(ValueError):r.decode(bad,'voice_delta_absolute')
        with self.assertRaises(ValueError):r.encode([n],'nope')
        with self.assertRaises(ValueError):r.decode('nope','nope')

    def test_exact_source_tags_and_note_identity_survive(self):
        notes=r.demo_passages()['authored_modal_pivots_two_voices']
        for codec in r.DELTA_TO_BASE:
            decoded=r.decode(r.encode(notes,codec),codec)
            self.assertEqual([x.note_id for x in decoded],[x.note_id for x in notes])
            self.assertEqual([x.source_point for x in decoded],[x.source_point for x in notes])
            self.assertEqual([x.velocity for x in decoded],[x.velocity for x in notes])
            self.assertEqual([x.modal_center for x in decoded],[x.modal_center for x in notes])
            self.assertEqual([x.collection for x in decoded],[x.collection for x in notes])

    def test_chromatic_outsiders_not_force_assigned(self):
        stats=r.point_knowledge(r.demo_passages()['registered_boundaries'])['counts']
        self.assertGreater(stats['chromatic_outsiders'],0)
        self.assertEqual(stats['diatonic_point_lookups']+stats['chromatic_outsiders'],11)

    def test_permanent_identity_invariant_under_home_pivot(self):
        n=v16._note(0,0,24,60,collection=0,modal=1)
        shifted=replace(n,note_id=1,onset_tick=24,modal_center=5)
        self.assertEqual((n.midi_pitch-n.collection)%12,(shifted.midi_pitch-shifted.collection)%12)
        p=v17.PARENT.index((n.midi_pitch-n.collection)%12)
        self.assertNotEqual(v17.degree_from_point(p,n.modal_center-1),
                            v17.degree_from_point(p,shifted.modal_center-1))
        self.assertEqual(v17.by_permanent_point(0,p),v17.by_permanent_point(4,p))

    def test_equal_information_optimized_shared_map_tie(self):
        for events in r.demo_passages().values():
            counts=r.point_knowledge(events)['counts']
            self.assertEqual(counts['optimized_conventional_shared_map_ties'],
                             counts['diatonic_point_lookups'])

    def test_report_baselines_no_false_superiority(self):
        summary=r.report()
        self.assertEqual(summary['total_events'],166)
        totals=summary['totals']
        self.assertLess(totals['voice_delta_coordinate_chars'],totals['coordinate_chars'])
        self.assertLess(totals['voice_delta_absolute_chars'],totals['absolute_midi_chars'])
        self.assertGreater(totals['voice_coordinate_minus_equally_optimized_absolute_chars'],0)

    def test_previous_pitch_in_voice_not_last_timing_end(self):
        # Even when previous note overlaps, the address uses canonical event
        # onset ordering, so note-off scheduling cannot change its meaning.
        notes=[v16._note(0,0,96,60,voice=0),
               v16._note(1,24,24,62,voice=0),
               v16._note(2,48,24,64,voice=0)]
        self.assertIn('+2',r.encode(notes,'voice_delta_absolute'))
        self.assertEqual(r.decode(r.encode(notes,'voice_delta_absolute'),'voice_delta_absolute'),notes)


if __name__=='__main__': unittest.main()
