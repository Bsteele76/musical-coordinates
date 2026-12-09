"""v0.13 Python checks: exact, canonical multi-event frame-change streams."""
import random
import unittest
from dataclasses import replace
from itertools import product
from benchmark.passage_stream_v0_13 import (
    encode_passage, decode_passage, full_packets, sample_passages,
    passage_report, transposition_report, report,
    segmented_v12_stream, decode_segmented_v12_stream,
)
from benchmark.compact_construction_v0_12 import SCHEMES, encode as encode_v12
from benchmark.general_chord_construction_v0_11 import (
    Meaning, StepPitch, canonical_from_notes, transpose,
)
from benchmark.equal_information_cost_v0_10 import clock_from_pc


class PassageFramesTest(unittest.TestCase):
    def test_all_examples_roundtrip_all_schemes(self):
        for name, events in sample_passages().items():
            for scheme in SCHEMES:
                with self.subTest(name=name, scheme=scheme):
                    t = encode_passage(events,scheme)
                    self.assertEqual(decode_passage(t,scheme),events)
                    self.assertEqual(encode_passage(decode_passage(t,scheme),scheme),t)

    def test_first_event_is_full_and_same_frame_reuses(self):
        events = sample_passages()['steady_frame_16']
        encoded = encode_passage(events)
        lines = encoded.split('\n')
        self.assertEqual(lines[0],encode_v12(events[0]))
        self.assertTrue(all(line.startswith('@') for line in lines[1:]))
        self.assertEqual(len(lines),len(events))

    def test_changes_require_full_header(self):
        events = sample_passages()['mixed_frames_24']
        lines = encode_passage(events).split('\n')
        for i,line in enumerate(lines):
            changed = i==0 or (events[i].collection,events[i].modal_center)!=(events[i-1].collection,events[i-1].modal_center)
            self.assertEqual(not line.startswith('@'),changed)

    def test_one_changed_event_has_no_elision_gain(self):
        events = sample_passages()['every_event_changes_12']
        for scheme in SCHEMES:
            self.assertEqual(encode_passage(events,scheme),full_packets(events,scheme))

    def test_author_chosen_steps_survive_context_switch(self):
        a = Meaning(0,6,0,48,9,4,(StepPitch(-1,1),StepPitch(5,4)))
        b = Meaning(1,3,48,48,9,1,(StepPitch(9,1),StepPitch(-3,4)))
        c = replace(b, onset_tick=96, source_point=4)
        for scheme in SCHEMES:
            self.assertEqual(decode_passage(encode_passage([a,b,c],scheme),scheme),[a,b,c])

    def test_reject_noncanonical_or_broken_input(self):
        a,b = sample_passages()['steady_frame_16'][:2]
        good=encode_passage([a,b]); lines=good.split('\n')
        bad=[ '', '@0+24|6/12', good+'\n', '\n'+good,
              good.replace('\n','\n\n'),good.replace('\n','\r\n'),
              lines[0]+'\n'+encode_v12(b),
              lines[0]+'\n@0+24|6/12garbage',
              lines[0]+'\n'+lines[1].replace('+24','+024')]
        for s in bad:
            with self.subTest(serial=s), self.assertRaises(ValueError):
                decode_passage(s)

    def test_shifted_passages_preserve_meanings_and_relative_bodies(self):
        for name, events in sample_passages().items():
            for n in (1,5,11,12):
                shifted=[transpose(m,n) for m in events]
                self.assertEqual(decode_passage(encode_passage(shifted)),shifted)
                res=transposition_report(events,n)
                self.assertEqual(res['coordinate_chord_bodies_rewritten'],0)
                self.assertEqual(res['absolute_star_chord_bodies_rewritten'],len(events) if n%12 else 0)

    def test_comparison_is_equal_information_and_numerically_consistent(self):
        samples=sample_passages()
        for name, events in samples.items():
            r=passage_report(events)
            self.assertEqual(r['events'],len(events))
            self.assertEqual(r['frame_runs']+r['frame_reuses'],len(events))
            for scheme in SCHEMES:
                v=r['comparators'][scheme]
                self.assertEqual(v['chars_saved'],v['v0_12_full_packets_chars']-v['v0_13_frame_change_chars'])
                self.assertGreaterEqual(v['chars_saved'],0)
                self.assertEqual(decode_segmented_v12_stream(segmented_v12_stream(events,scheme),scheme),events)
                self.assertEqual(v['v0_12_best_available_chars'],min(v['v0_12_full_packets_chars'],v['v0_12_segmented_shared_frame_chars']))
                self.assertGreaterEqual(v['chars_saved_vs_best_v0_12'],0)
                # Every elided declaration saves the exact length of its frame,
                # not a conveniently assumed fixed number of characters.
                expected = sum(len(f'{clock_from_pc(m.collection)}:{m.modal_center}')
                    for i,m in enumerate(events) if i and
                    (m.collection,m.modal_center)==(events[i-1].collection,events[i-1].modal_center))
                self.assertEqual(v['chars_saved'],expected)
        self.assertEqual(len(report()['cases']),5)

    def test_single_event_supported(self):
        m=sample_passages()['steady_frame_16'][0]
        for scheme in SCHEMES:
            self.assertEqual(encode_passage([m],scheme),encode_v12(m,scheme))
            self.assertEqual(decode_passage(encode_passage([m],scheme),scheme),[m])
        with self.assertRaises(ValueError): encode_passage([])
        with self.assertRaises(ValueError): full_packets([])
        with self.assertRaises(ValueError): encode_passage([m],'bad')
        with self.assertRaises(ValueError): decode_passage('junk','bad')

    def test_exhaustive_independent_frame_transitions(self):
        """12*7 initial and 12*7 subsequent frames; all three encodings."""
        prototypes=[]
        for c,mode in product(range(12),range(1,8)):
            prototypes.append(canonical_from_notes(c,mode,9,{9,0,4},4,onset=0,duration=24))
        for a in prototypes:
            for b in prototypes:
                # Keep a change of onset without changing sounding construction.
                b2=replace(b,onset_tick=24)
                for scheme in SCHEMES:
                    serialized=encode_passage((a,b2),scheme)
                    self.assertEqual(decode_passage(serialized,scheme),[a,b2])

    def test_seeded_random_mixed_passages(self):
        """Independent contexts, authored source and overrides, and time fields."""
        rng=random.Random(130013)
        for trial in range(60):
            events=[]
            for i in range(rng.randrange(1,25)):
                c=rng.randrange(12);mode=rng.randrange(1,8)
                root=rng.randrange(12);source=rng.randrange(1,8)
                pitches={root}
                goal=rng.randrange(3,8)
                while len(pitches)<goal:
                    pitches.add(rng.randrange(12))
                m=canonical_from_notes(c,mode,root,pitches,source,onset=i*24,duration=rng.choice((12,24,48)))
                # Vary authored diatonic step independent of sounding pitch.
                if i%4==0:
                    steps=list(m.extra)
                    steps[0]=StepPitch(rng.randrange(-10,11),steps[0].pitch)
                    m=replace(m,extra=tuple(steps))
                events.append(m)
            for scheme in SCHEMES:
                self.assertEqual(decode_passage(encode_passage(events,scheme),scheme),events)


if __name__ == '__main__':
    unittest.main()
