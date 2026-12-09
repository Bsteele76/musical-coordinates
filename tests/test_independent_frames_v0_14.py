"""v0.14 exact Python textual-stream checks and fair compression arithmetic."""
import random
import unittest
from dataclasses import replace
from itertools import product

from benchmark.independent_frames_v0_14 import (
    encode_passage, decode_passage, transition_counts,
    sample_passages, passage_report, report,
)
from benchmark.passage_stream_v0_13 import encode_passage as encode_v13
from benchmark.compact_construction_v0_12 import SCHEMES, encode as encode_v12
from benchmark.general_chord_construction_v0_11 import (
    Meaning, StepPitch, canonical_from_notes, transpose,
)
from benchmark.equal_information_cost_v0_10 import clock_from_pc


class IndependentFramesV14Test(unittest.TestCase):
    def test_all_constructed_passages_roundtrip_all_comparators(self):
        for name,events in sample_passages().items():
            for scheme in SCHEMES:
                with self.subTest(name=name,scheme=scheme):
                    enc=encode_passage(events,scheme)
                    self.assertEqual(decode_passage(enc,scheme),events)
                    self.assertEqual(encode_passage(decode_passage(enc,scheme),scheme),enc)

    def test_four_transition_types_have_exact_expected_prefixes(self):
        template=sample_passages()['steady_frame_16'][0]
        ev=[replace(template,collection=0,modal_center=6,onset_tick=0),
            replace(template,collection=0,modal_center=6,onset_tick=24),
            replace(template,collection=0,modal_center=2,onset_tick=48),
            replace(template,collection=1,modal_center=2,onset_tick=72),
            replace(template,collection=2,modal_center=3,onset_tick=96)]
        lines=encode_passage(ev).split('\n')
        self.assertEqual([line.split('@')[0] for line in lines],
                         ['4:6','',':2','5:','6:3'])
        self.assertEqual(decode_passage('\n'.join(lines)),ev)
        self.assertEqual(transition_counts(ev),{
            'first_full':1,'same_both':1,'modal_only':1,
            'collection_only':1,'both_changed':1})

    def test_first_full_and_single_event_matches_v12(self):
        event=sample_passages()['steady_frame_16'][0]
        for scheme in SCHEMES:
            self.assertEqual(encode_passage([event],scheme),encode_v12(event,scheme))
            self.assertEqual(decode_passage(encode_passage([event],scheme),scheme),[event])
        with self.assertRaises(ValueError): encode_passage([])
        with self.assertRaises(ValueError): decode_passage('')
        with self.assertRaises(ValueError): encode_passage([event], 'unsupported')
        with self.assertRaises(ValueError): decode_passage('4:6@0+24|6/12', 'unsupported')

    def test_noncanonical_headers_and_corruption_rejected(self):
        ex=sample_passages()['steady_frame_16'][:2]
        full=encode_v12(ex[0])
        second=encode_v12(ex[1])
        second_without_frame=second[second.index('@'):]
        valid=full+'\n'+second_without_frame
        self.assertEqual(decode_passage(valid),ex)
        rejects=[
            '@0+24|6/12',':6@0+24|6/12','4:@0+24|6/12',
            '4:6@0+24|6/12\n',valid+'\n', '\n'+valid,
            valid.replace('\n','\r\n'),valid.replace('\n','\n\n'),
            full+'\n'+second, # unnecessarily redeclared, same context
            full+'\n'+':6'+second_without_frame, # unchanged modal
            full+'\n'+'4:'+second_without_frame, # unchanged collection
            full+'\n'+'04:'+second_without_frame,
            full+'\n'+'4:06'+second_without_frame,
            full+'\n'+'13:6'+second_without_frame,
            full+'\n'+second_without_frame.replace('@','@@'),
            full+'\n'+'4:2:3'+second_without_frame,
            full+'\n'+second_without_frame.replace('+24','+024'),
            full+'\n'+second_without_frame+'junk',
        ]
        for serial in rejects:
            with self.subTest(serial=serial[:80]), self.assertRaises(ValueError):
                decode_passage(serial)

    def test_changed_modal_must_be_declared_and_only_it(self):
        ev=sample_passages()['modal_changes_16']
        serial=encode_passage(ev)
        for i,line in enumerate(serial.split('\n')):
            if i==0: self.assertTrue(line.startswith('4:6@'))
            elif ev[i].modal_center!=ev[i-1].modal_center:
                self.assertTrue(line.startswith(':'+str(ev[i].modal_center)+'@'))
            else: self.assertTrue(line.startswith('@'))
        self.assertLess(len(serial),len(encode_v13(ev)))

    def test_changed_collection_must_be_declared_and_only_it(self):
        ev=sample_passages()['collection_changes_16']
        serial=encode_passage(ev)
        for i,line in enumerate(serial.split('\n')):
            if i>0 and ev[i].collection!=ev[i-1].collection:
                self.assertTrue(line.startswith(str(clock_from_pc(ev[i].collection))+':@'))
        self.assertLess(len(serial),len(encode_v13(ev)))

    def test_all_changed_both_and_all_unchanged_tie_v13(self):
        for name in ('steady_frame_16','every_event_changes_12','alternating_both_18'):
            ev=sample_passages()[name]
            for scheme in SCHEMES:
                self.assertEqual(encode_passage(ev,scheme),encode_v13(ev,scheme))

    def test_measured_savings_equal_omitted_component_lengths(self):
        for name,events in sample_passages().items():
            info=passage_report(events)
            self.assertEqual(info['events'],len(events))
            self.assertEqual(sum(info['frame_transitions'].values()),len(events))
            expected=0
            for a,b in zip(events,events[1:]):
                if a.collection==b.collection and a.modal_center!=b.modal_center:
                    expected+=len(str(clock_from_pc(a.collection)))
                elif a.collection!=b.collection and a.modal_center==b.modal_center:
                    expected+=len(str(a.modal_center))
            for scheme in SCHEMES:
                cur=info['comparators'][scheme]
                self.assertEqual(cur['v0_13_chars']-cur['v0_14_chars'],expected)
                self.assertEqual(cur['saved_vs_v0_13'],expected)
                self.assertLessEqual(cur['v0_14_chars'],cur['v0_13_chars'])
            self.assertTrue(info['same_savings_for_all_three_comparators'])

    def test_all_ordered_frame_pairs_all_comparators(self):
        """84*84=7056 ordered frame transitions, each for all three grammars."""
        prototypes=[canonical_from_notes(c,mode,9,{9,0,4},source=4,onset=0,duration=24)
                    for c,mode in product(range(12),range(1,8))]
        for a in prototypes:
            for b in prototypes:
                second=replace(b,onset_tick=24)
                for scheme in SCHEMES:
                    serial=encode_passage((a,second),scheme)
                    self.assertEqual(decode_passage(serial,scheme),[a,second])

    def test_high_clock_two_digit_savings(self):
        # Collection 12 has a two-digit clock, so modal-only inheritance saves
        # two codepoints, unlike most single-digit collection clocks.
        e=sample_passages()['two_digit_clock_collection_only_8'][0]
        a=replace(e,collection=8,modal_center=4,onset_tick=0)
        b=replace(e,collection=8,modal_center=2,onset_tick=24)
        for scheme in SCHEMES:
            old=encode_v13([a,b],scheme)
            new=encode_passage([a,b],scheme)
            self.assertEqual(len(old)-len(new),2)
            self.assertIn('\n:2@',new)
            self.assertEqual(decode_passage(new,scheme),[a,b])

    def test_authored_steps_and_timing_survive_pure_context_changes(self):
        base=sample_passages()['mixed_frames_24'][2]
        ev=[replace(base,collection=0,modal_center=6,onset_tick=10,duration_ticks=12),
            replace(base,collection=0,modal_center=2,onset_tick=70,duration_ticks=48,
                    source_point=1),
            replace(base,collection=5,modal_center=2,onset_tick=80,duration_ticks=96,
                    extra=(StepPitch(7,base.extra[0].pitch),)+base.extra[1:])]
        for scheme in SCHEMES:
            self.assertEqual(decode_passage(encode_passage(ev,scheme),scheme),ev)

    def test_transposition_produces_still_lossless_passage(self):
        for name,events in sample_passages().items():
            for semitones in (1,5,11,12):
                shifted=[transpose(e,semitones) for e in events]
                for scheme in SCHEMES:
                    self.assertEqual(decode_passage(encode_passage(shifted,scheme),scheme),shifted)
                    self.assertEqual(transition_counts(shifted),transition_counts(events))

    def test_seeded_random_contexts_authored_steps_and_timing(self):
        rng=random.Random(140014)
        for trial in range(80):
            events=[]
            collection=rng.randrange(12)
            modal=rng.randrange(1,8)
            for i in range(rng.randrange(1,40)):
                move=rng.randrange(4)
                if move in (1,3): collection=rng.randrange(12)
                if move in (2,3): modal=rng.randrange(1,8)
                root=rng.randrange(12)
                pitches={root}
                while len(pitches)<rng.randrange(3,8):
                    pitches.add(rng.randrange(12))
                e=canonical_from_notes(collection,modal,root,pitches,
                                       source=rng.randrange(1,8),onset=i*24,
                                       duration=rng.choice([12,24,48]))
                if i%3==0:
                    extra=list(e.extra)
                    extra[0]=StepPitch(rng.randrange(-10,11),extra[0].pitch)
                    e=replace(e,extra=tuple(extra))
                events.append(e)
            for scheme in SCHEMES:
                self.assertEqual(decode_passage(encode_passage(events,scheme),scheme),events)

    def test_report_schema_is_honest(self):
        r=report()
        self.assertEqual(r['case_count'],11)
        self.assertEqual(len(r['cases']),11)
        self.assertTrue(all(c['comparators']['coordinate_sparse']['equal_information_roundtrip']
                            for c in r['cases'].values()))
        self.assertIn('not real recordings',r['corpus'])


if __name__=='__main__':
    unittest.main()
