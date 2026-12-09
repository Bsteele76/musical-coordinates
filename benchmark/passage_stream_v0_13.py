"""v0.13: deterministic, reversible context-change streams for v0.12 chord packets.

The first event declares a full context; subsequent events omit the clock/modal
prefix IFF both collection and modal center match the immediately preceding
one. A change repeats the full context. Every event keeps onset, duration,
chosen root, source, authored steps, and sounding pitches. Never infer musical
modulations or construction intent from the notes.

This module compares three PROTOTYPE equal-information grammars, including a
custom source-annotated star representation, not an established conventional
chord-symbol standard. The test passages are hand-designed, NOT empirical
transcriptions or estimates of human cognitive costs.
"""
from __future__ import annotations
import json
from collections import Counter
from dataclasses import replace

from benchmark.compact_construction_v0_12 import (
    SCHEMES, encode as encode_v12, decode as decode_v12,
    body as chord_body, sparse_stream, decode_stream,
)
from benchmark.general_chord_construction_v0_11 import (
    Meaning, StepPitch, canonical_from_notes, transpose,
)
from benchmark.equal_information_cost_v0_10 import clock_from_pc


def _context(message: Meaning) -> str:
    return f'{clock_from_pc(message.collection)}:{message.modal_center}'


def encode_passage(events: list[Meaning] | tuple[Meaning, ...], scheme: str = 'coordinate_sparse') -> str:
    """Encode a nonempty ordered passage, preserving each event's exact meaning."""
    if scheme not in SCHEMES:
        raise ValueError('unsupported comparison scheme')
    if not events:
        raise ValueError('passage must have at least one event')
    previous = None
    lines = []
    for event in events:
        frame = _context(event)
        full = encode_v12(event, scheme)
        # Guaranteed by v0.12's canonical event encoder.
        assert full.startswith(frame+'@')
        if previous == frame:
            lines.append(full[len(frame):])
        else:
            lines.append(full)
        previous = frame
    return '\n'.join(lines)


def decode_passage(text: str, scheme: str = 'coordinate_sparse') -> list[Meaning]:
    """Round-trip decoder; rejects absent first frames and noncanonical text."""
    if scheme not in SCHEMES:
        raise ValueError('unsupported comparison scheme')
    if not isinstance(text, str) or not text or '\r' in text:
        raise ValueError('missing passage or noncanonical newline')
    frame = None
    events = []
    for line in text.split('\n'):
        if not line:
            raise ValueError('blank passage event')
        if line.startswith('@'):
            if frame is None:
                raise ValueError('first event must declare a frame')
            event = decode_v12(frame + line, scheme)
        else:
            event = decode_v12(line, scheme)
        events.append(event)
        frame = _context(event)
    if encode_passage(events, scheme) != text:
        raise ValueError('noncanonical context-change stream')
    return events


def full_packets(events: list[Meaning], scheme: str = 'coordinate_sparse') -> str:
    """Equal-information baseline: a complete v0.12 packet for each event."""
    if not events:
        raise ValueError('passage must have at least one event')
    return '\n'.join(encode_v12(event, scheme) for event in events)



def segmented_v12_stream(events: list[Meaning], scheme: str = 'coordinate_sparse') -> str:
    """Fair older-grammar comparator: contiguous single-frame v0.12 streams.

    Each independent v0.12 block uses its original common-frame syntax.
    Blocks are separated by a blank line; none can silently inherit another
    block's context. This is a proposed composition of existing v0.12 streams.
    """
    if not events:
        raise ValueError('passage must have at least one event')
    runs=[]
    active=[]
    previous=None
    for event in events:
        current=(event.collection,event.modal_center)
        if active and current!=previous:
            runs.append(active)
            active=[]
        active.append(event)
        previous=current
    if active:
        runs.append(active)
    return '\n\n'.join(sparse_stream(run,scheme) for run in runs)


def decode_segmented_v12_stream(text: str, scheme: str = 'coordinate_sparse') -> list[Meaning]:
    if not text:
        raise ValueError('missing stream')
    events=[m for block in text.split('\n\n') for m in decode_stream(block,scheme)]
    if segmented_v12_stream(events,scheme)!=text:
        raise ValueError('noncanonical segmented v0.12 stream')
    return events

def sample_passages() -> dict[str, list[Meaning]]:
    """Controlled musical-event sequences; not empirical music transcriptions.

    Common pitch classes use C=0, C#=1, ..., A=9; collection and mode are
    independent. Extra notes carry author-chosen steps (some nondefaults).
    """
    # The same chord templates are deliberately used across different frame
    # schedules, isolating header-reuse effects rather than musical style.
    note_sets = [
        (0,(0,4,7)), (5,(5,9,0)), (7,(7,11,2,5)),
        (9,(9,0,4)), (2,(2,5,9)), (4,(4,7,11)),
        (11,(11,2,5,9)), (1,(1,4,8)),
    ]
    def event(i: int, collection: int, mode: int) -> Meaning:
        root, pitches = note_sets[i % len(note_sets)]
        source = (i*3)%7 + 1
        original = canonical_from_notes(collection, mode, root, set(pitches),
                                        source, onset=i*24, duration=24 if i%4 else 48)
        if i % 5 == 2:
            # Preserve exactly the same sounding pitch, but change the authored
            # construction step independently of its source-template default.
            extras = list(original.extra)
            extras[0] = StepPitch(-1, extras[0].pitch)
            return replace(original, extra=tuple(extras))
        return original

    specs = {
        'steady_frame_16':[(0,6)]*16,
        'modal_changes_16':[(0, [6,2,4,1][i//4]) for i in range(16)],
        'mixed_frames_24':[(0,6)]*8+[(5,2)]*5+[(7,4)]*6+[(2,1)]*5,
        'every_event_changes_12':[(i%12, i%7+1) for i in range(12)],
        'returning_frames_18':([(0,6)]*3+[(5,2)]*3)*3,
    }
    return {name: [event(i,collection,mode) for i,(collection,mode) in enumerate(spec)]
            for name, spec in specs.items()}


def passage_report(events: list[Meaning]) -> dict:
    if not events:
        raise ValueError('empty passage')
    totals = {}
    for scheme in SCHEMES:
        full = full_packets(events, scheme)
        packed = encode_passage(events, scheme)
        assert decode_passage(packed, scheme) == events
        segmented = segmented_v12_stream(events,scheme)
        assert decode_segmented_v12_stream(segmented,scheme) == events
        assert len(packed) <= len(full)
        assert len(packed) <= len(segmented)
        best_previous=min(len(full),len(segmented))
        totals[scheme] = {
            'v0_12_full_packets_chars': len(full),
            'v0_12_segmented_shared_frame_chars': len(segmented),
            'v0_12_best_available_chars': best_previous,
            'v0_13_frame_change_chars': len(packed),
            'chars_saved_vs_best_v0_12': best_previous-len(packed),
            'percent_saved_vs_best_v0_12': round(100*(best_previous-len(packed))/best_previous,3),
            'chars_saved': len(full)-len(packed),
            'percent_saved_vs_full_packets': round(100*(len(full)-len(packed))/len(full), 3)
        }
    contexts = [(_context(m)) for m in events]
    changes = sum(a!=b for a,b in zip(contexts, contexts[1:]))
    return {
        'events':len(events),
        'frame_runs':1+changes,
        'frame_reuses':len(events)-1-changes,
        'comparators':totals,
        'all_schemes_exact_roundtrip':True,
        'coordinate_vs_optimized_star': (
            'tie' if totals['coordinate_sparse']['v0_13_frame_change_chars'] == totals['star_sparse']['v0_13_frame_change_chars']
            else 'coordinate_shorter' if totals['coordinate_sparse']['v0_13_frame_change_chars'] < totals['star_sparse']['v0_13_frame_change_chars']
            else 'star_shorter'
        ),
    }


def transposition_report(events: list[Meaning], semitones: int = 1) -> dict:
    shifted = [transpose(m, semitones) for m in events]
    assert len(shifted) == len(events)
    for scheme in SCHEMES:
        assert decode_passage(encode_passage(shifted,scheme),scheme)==shifted
    # Root/source/count/alterations from collection coordinates remain fixed
    # even when collection/star identity shifts. The packet header will change.
    return {
        'semitones':semitones,
        'events':len(events),
        'coordinate_chord_bodies_rewritten':sum(chord_body(a) != chord_body(b) for a,b in zip(events,shifted)),
        'absolute_star_chord_bodies_rewritten':sum(
            chord_body(a,'star_sparse') != chord_body(b,'star_sparse') for a,b in zip(events,shifted)),
        'coordinate_packet_headers_change':any(_context(a)!=_context(b) for a,b in zip(events,shifted)),
        'meaning_preserved_under_decode_for_shifted_passage':True,
    }


def report() -> dict:
    samples=sample_passages()
    cases={name:passage_report(events) for name,events in samples.items()}
    return {
        'version':'v0.13 research candidate',
        'corpus':'five constructed passages; not a transcription or representative population sample',
        'cases':cases,
        'transposition':transposition_report(samples['mixed_frames_24'],1),
        'meaning_fields':['collection','modal_center','onset_tick','duration_ticks',
                          'sounding_root','source_point','ordered_authored_steps',
                          'ordered_sounding_pitches'],
        'conclusion_limitations':[
            'all three optimized encodings can use the same frame-change elision',
            'v0.12 already had a shared-frame stream, so full-packet savings are not wholly new',
            'star_sparse is a custom annotated comparator, not established chord-symbol shorthand',
            'no registered pitch, per-voice articulation, dynamics, DAW channel or note-off information',
            'character counts are Python measurements, not Lean proofs or human cognition measurements',
            'controlled examples are not naturalistic music statistics',
        ],
        'formal_status':'Lean file is a candidate; no local Lean compiler confirmation',
    }


if __name__ == '__main__':
    print(json.dumps(report(),indent=2))
