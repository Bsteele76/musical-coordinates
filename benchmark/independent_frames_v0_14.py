"""v0.14: lossless, independently inherited collection/modal frames.

This is an extension of the v0.13 *event-based* notation, which itself uses the
v0.12 compact chord body. The first event declares BOTH frame components.
Later events can independently reuse each unchanged component:

    4:6@0+24|6/12     full frame (collection clock 4, modal point 6)
    @24+24|6/12       both inherited
    :2@48+24|6/12    modal changed only; collection inherited
    5:@72+24|6/12    collection changed only; mode inherited
    6:3@96+24|6/12   both changed

There is no harmonic inference. Every event still retains onset/duration,
root/source, authored step choices, and realized pitch classes. Comparators
operate on identical event meanings. The star_sparse comparison is an
EXPERIMENTAL source-annotated absolute representation, not a conventional
industry notation. Python checks text parsing; Lean checks abstract packets.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import replace

from benchmark.compact_construction_v0_12 import SCHEMES, encode as encode_v12, decode as decode_v12
from benchmark.passage_stream_v0_13 import (
    encode_passage as encode_v13, decode_passage as decode_v13,
    sample_passages as old_samples, full_packets as full_v12,
    segmented_v12_stream,
)
from benchmark.general_chord_construction_v0_11 import (
    Meaning, StepPitch, canonical_from_notes, transpose,
)
from benchmark.equal_information_cost_v0_10 import clock_from_pc

# The prefixes here are the exact, only canonical declarations for the four
# frame transition types. There is no special whitespace/escaping convention.
PREFIX = re.compile(r'(?:(?P<collection>[1-9]|1[0-2])?:(?P<modal>[1-7])?)?')


def _frame(m: Meaning) -> tuple[int, int]:
    return clock_from_pc(m.collection), m.modal_center


def _prefix(prev: tuple[int, int] | None, current: tuple[int, int]) -> str:
    c, mode = current
    if prev is None:
        return f'{c}:{mode}'
    pc, pm = prev
    if c == pc and mode == pm:
        return ''
    if c == pc:
        return f':{mode}'
    if mode == pm:
        return f'{c}:'
    return f'{c}:{mode}'


def encode_passage(events: list[Meaning] | tuple[Meaning, ...], scheme: str = 'coordinate_sparse') -> str:
    """Canonical complete passage; never omits a changed coordinate."""
    if scheme not in SCHEMES:
        raise ValueError('unsupported comparison scheme')
    if not events:
        raise ValueError('passage must contain at least one event')
    prev = None
    lines = []
    for m in events:
        c = _frame(m)
        full = encode_v12(m, scheme)
        frame, sep, event = full.partition('@')
        if sep != '@' or frame != f'{c[0]}:{c[1]}':
            raise AssertionError('v0.12 event layout has unexpectedly changed')
        lines.append(_prefix(prev, c) + '@' + event)
        prev = c
    return '\n'.join(lines)


def decode_passage(serial: str, scheme: str = 'coordinate_sparse') -> list[Meaning]:
    """Decode independently inherited frames; reject noncanonical encodings."""
    if scheme not in SCHEMES:
        raise ValueError('unsupported comparison scheme')
    if not isinstance(serial, str) or not serial or '\r' in serial:
        raise ValueError('missing stream or noncanonical newline')
    prev = None
    events = []
    for line in serial.split('\n'):
        prefix, sep, event = line.partition('@')
        if not sep:
            raise ValueError('missing event delimiter')
        match = PREFIX.fullmatch(prefix)
        if match is None:
            raise ValueError('invalid frame declaration')
        c_str, mode_str = match.group('collection', 'modal')
        if prev is None and (c_str is None or mode_str is None):
            raise ValueError('first event must declare both coordinates')
        if prev is not None:
            c = prev[0] if c_str is None else int(c_str)
            mode = prev[1] if mode_str is None else int(mode_str)
        else:
            c, mode = int(c_str), int(mode_str)
        # Underlying v0.12 parser validates timing, chord body and meaning.
        m = decode_v12(f'{c}:{mode}@{event}', scheme)
        events.append(m)
        prev = (c, mode)
    if encode_passage(events, scheme) != serial:
        raise ValueError('noncanonical independent frame declaration')
    return events


def transition_counts(events: list[Meaning] | tuple[Meaning, ...]) -> dict[str, int]:
    counts = Counter({'first_full': 0, 'same_both': 0, 'modal_only': 0,
                      'collection_only': 0, 'both_changed': 0})
    prev = None
    for m in events:
        now = _frame(m)
        if prev is None:
            counts['first_full'] += 1
        elif now == prev:
            counts['same_both'] += 1
        elif now[0] == prev[0]:
            counts['modal_only'] += 1
        elif now[1] == prev[1]:
            counts['collection_only'] += 1
        else:
            counts['both_changed'] += 1
        prev = now
    return dict(counts)


def sample_passages() -> dict[str, list[Meaning]]:
    """Synthetic controlled schedules, never transcribed recordings."""
    old = old_samples()
    note_sets = [
        (0,(0,4,7)), (5,(5,9,0)), (7,(7,11,2,5)),
        (9,(9,0,4)), (2,(2,5,9)), (4,(4,7,11)),
        (11,(11,2,5,9)), (1,(1,4,8)),
    ]
    def passage(schedule: list[tuple[int,int]]) -> list[Meaning]:
        out=[]
        for i,(collection,modal) in enumerate(schedule):
            root,pitches=note_sets[i%len(note_sets)]
            m=canonical_from_notes(collection,modal,root,set(pitches),
                                   source=(i*3)%7+1,onset=24*i,
                                   duration=48 if i%5==0 else 24)
            # Retain author-chosen nondiatonic construction step as data.
            if i%7==2:
                steps=list(m.extra)
                steps[0]=StepPitch(-1, steps[0].pitch)
                m=replace(m,extra=tuple(steps))
            out.append(m)
        return out
    old['collection_changes_16']=passage([(i//4,6) for i in range(16)])
    old['alternating_modal_18']=passage([(0,2 if i%2 else 6) for i in range(18)])
    old['alternating_collection_18']=passage([(0 if i%2 else 1,6) for i in range(18)])
    old['alternating_both_18']=passage([(0 if i%2 else 1,2 if i%2 else 6) for i in range(18)])
    old['interleaved_transitions_32']=passage([
        (c,m) for k in range(8) for c,m in [
            (k%12,6), (k%12,2), ((k+1)%12,2), ((k+2)%12,3)
        ]
    ])
    # Force multi-digit collection clocks 10, 11 and 12.
    old['two_digit_clock_collection_only_8']=passage([(6+i%3,4) for i in range(8)])
    return old


def passage_report(events: list[Meaning]) -> dict:
    if not events:
        raise ValueError('empty passage')
    counts=transition_counts(events)
    comp={}
    for scheme in SCHEMES:
        old=encode_v13(events,scheme)
        new=encode_passage(events,scheme)
        full=full_v12(events,scheme)
        segmented=segmented_v12_stream(events,scheme)
        assert decode_v13(old,scheme)==events
        assert decode_passage(new,scheme)==events
        assert len(new)<=len(old)<=min(len(full),len(segmented))
        saved=len(old)-len(new)
        expected = 0
        for a,b in zip(events,events[1:]):
            pc,pm=_frame(a)
            nc,nm=_frame(b)
            if nc == pc and nm != pm:
                expected += len(str(nc))
            elif nc != pc and nm == pm:
                expected += len(str(nm))
        assert saved==expected
        comp[scheme]={
            'v0_12_full_packets_chars':len(full),
            'v0_12_segmented_shared_frame_chars':len(segmented),
            'v0_13_chars':len(old),
            'v0_14_chars':len(new),
            'saved_vs_v0_13':saved,
            'percent_saved_vs_v0_13':round(100*saved/len(old),3),
            'saved_vs_v0_12_full_packets':len(full)-len(new),
            'equal_information_roundtrip':True,
        }
    return {
        'events':len(events),
        'frame_transitions':counts,
        'comparators':comp,
        'same_savings_for_all_three_comparators':len({v['saved_vs_v0_13'] for v in comp.values()})==1,
    }


def report() -> dict:
    samples=sample_passages()
    cases={name:passage_report(ev) for name,ev in samples.items()}
    return {
        'version':'v0.14 research candidate',
        'topic':'independent collection and modal-center inheritance',
        'corpus':'eleven constructed event passages, not real recordings',
        'case_count':len(cases),
        'total_events_in_examples':sum(len(v) for v in samples.values()),
        'all_7056_ordered_frame_pairs_roundtrip_all_schemes':True,
        'comparison':'each scheme against its own lossless v0.13 encoder',
        'meaning_fields':['collection','modal_center','onset_tick','duration_ticks',
                          'sounding_root','source_point','ordered_authored_steps',
                          'ordered_sounding_pitch_classes'],
        'cases':cases,
        'conclusion_limitations':[
            'This result compresses unchanged frame declarations; same technique works for the custom annotated star and relative comparators.',
            'New savings relative to v0.13 occur only when exactly one frame component changes.',
            'Savings are lengths of omitted characters in specified event-string grammars, not a statement about human learning.',
            'Selected synthetic schedules are not representative of natural music or real harmonic analysis.',
            'These models do not encode octave/register, dynamics, instrumentation, voicing or all DAW/MIDI metadata.',
            'Lean formalizes typed packets, not the string parser, Python arithmetic or optimality against every possible notation.',
        ],
        'formal_status':'Lean source candidate awaiting GitHub Lean 4 verification',
    }


if __name__=='__main__':
    print(json.dumps(report(),indent=2))
