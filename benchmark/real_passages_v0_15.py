"""v0.15: real-public-domain-melody reductions + published chord-tag tests.

IMPORTANT: The source ABC fragments are *monophonic score excerpts*, not audio.
Melody windows discard note ordering, register, duplication, articulation and
individual-note timing. The v0.14 Meaning round-trip is exact only for the
REDUCED event message, not for the original ABC tune. Source-point choices are
explicit analytical defaults and NOT claims about composers' intent.

Three inspectable note/chord sequences are sampled from cited published sources.
No source download or new external dependency is necessary to rerun results.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from fractions import Fraction
from collections import Counter

from benchmark.general_chord_construction_v0_11 import (
    Meaning, canonical_from_notes, transpose, set_sound,
)
from benchmark.compact_construction_v0_12 import SCHEMES
from benchmark.passage_stream_v0_13 import (
    encode_passage as encode_v13, full_packets as full_v12,
)
from benchmark.independent_frames_v0_14 import (
    encode_passage as encode_v14, decode_passage as decode_v14,
    transition_counts,
)

# The music is pre-existing. Each source URL identifies a specific setting,
# not an authoritative version of the composition as a whole. ABC bodies are
# short selected passages, not external MIDI audio files or composer analyses.
SCORES = {
    'ode_to_joy_16_bars': {
        'title': 'Ode to Joy, opening melody',
        'composer': 'Ludwig van Beethoven',
        'source_url': 'https://smile-pi.github.io/smilepi_music/',
        'source_note': 'Edify Music ABC sample, key D, 4/4; 16 notated bars; repeated section written once.',
        'collection': 2, 'modal': 1,  # D Ionian: 6:1 in user clock.
        'key': 'D', 'unit_ticks': 24, 'expected_full_bar_ticks': 96,
        'pickup_bars': 0,
        'abc': 'F F G A | A G F E | D D E F | F>E E2 | F F G A | A G F E | D D E F | E>D D2 | E E F D | E F/2G/2 F D | E F/2G/2 F E | D E A,2 | F F G A | A G F E | D D E F | E>D D2',
    },
    'amazing_grace_16_bars': {
        'title': 'Amazing Grace, selected hymn melody with chord tags',
        'composer': 'Traditional tune New Britain; Josh Larios ABC transcription',
        'source_url': 'https://github.com/rjl20/abc-tunebook/blob/master/Combined_Tunebook.abc#L2522-L2538',
        'source_note': 'Josh Larios ABC tune X:16, K:C, 3/4; has pickup and shorter final bar. Published chord annotations are arrangement-specific.',
        'collection': 0, 'modal': 1,  # Score K:C (analytical modal choice)
        'key': 'C', 'unit_ticks': 24, 'expected_full_bar_ticks': 72,
        'pickup_bars': 1,
        'abc': 'D | "G"G2B/G/ | "G7"B2A | "C"G2 E | "G"D2D | G2 B/G/ | "Em"B2A | "D"d3- | d2B | "G"d2 B/G/ | "G7"B2A | "C"G2E | "G"D2D | "Em"G2B/G/ | "D"B2A | "C"G3- | "G"G2',
    },
    'greensleeves_8_bars': {
        'title': 'Greensleeves, opening tune with chord tags',
        'composer': 'Traditional English tune; modern ABC chord-annotated setting',
        'source_url': 'https://abcnotation.com/tunePage?a=trillian.mit.edu%2F~jc%2Fmusic%2Fabc%2Fprogram%2FGreenSleeves%2F0002',
        'source_note': '8-bar Am tune excerpt with chord tags, including E7 and its G-sharp alteration; pickup and partial last bar.',
        'collection': 0, 'modal': 6,  # C parent collection, Aeolian center on A.
        'key': 'Am', 'unit_ticks': 12, 'expected_full_bar_ticks': 72,
        'pickup_bars': 1,
        'abc': 'A/B/ | "Am"c2c c>de | "G"dBG G>AB | "Am"c2A A>Bc | "E7"B2^G E2B | "Am"c2c c>de | "G"dBG G>AB | "F"c>BA "E7"B^G2 | "Am"A3 z',
    },
}

NOTE_PATTERN = re.compile(r'(?P<acc>[\^_=]?)(?P<note>[A-Ga-gzZ])(?P<oct>[,\x27]*)(?P<length>[1-9]\d*(?:/[1-9]\d*)?|/(?:[1-9]\d*)?)?')
CHORD_PATTERN = re.compile(r'"([^"\n]+)"')
PC_BASE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
KEY_ALTERATIONS = {'D': {'F': 1, 'C': 1}, 'C': {}, 'Am': {}}
CHORD_NAME = re.compile(r'([A-G])([#b]?)(m7|maj7|m|7)?')


@dataclass(frozen=True)
class Tone:
    pitch_class: int
    onset: int
    duration: int


@dataclass(frozen=True)
class HarmonyTag:
    name: str
    onset: int


@dataclass(frozen=True)
class Measure:
    bar_number: int
    onset: int
    duration: int
    tones: tuple[Tone, ...]
    tags: tuple[HarmonyTag, ...]


def _length(spec: str | None) -> Fraction:
    if not spec:
        return Fraction(1)
    if spec.startswith('/'):
        return Fraction(1, int(spec[1:] or '2'))
    if '/' in spec:
        a, b = spec.split('/')
        return Fraction(int(a), int(b))
    return Fraction(int(spec))


def parse_abc_excerpt(score: dict) -> list[Measure]:
    """Strict supported ABC subset: notes, rests, accidentals, ties, ratios,
    > rhythmic shift, barlines, pickup, and one/more quoted chord changes.
    Unsupported tokens are errors, never silently skipped.
    """
    cursor = Fraction(0)
    measures = []
    raw_bars = score['abc'].split('|')
    for bar_index, raw in enumerate(raw_bars, start=1):
        # Skip only explicit empty bars; avoid treating repeated ornaments etc.
        raw = raw.strip()
        if not raw:
            continue
        notes: list[tuple[int | None, Fraction, Fraction]] = []
        tags: list[tuple[str, Fraction]] = []
        pos = Fraction(0)
        i = 0
        carry = Fraction(1)
        accidental_state = {}
        while i < len(raw):
            if raw[i].isspace() or raw[i] in '()-':
                i += 1
                continue
            if raw[i] in '><':
                if not notes:
                    raise ValueError('rhythmic shift without preceding note')
                pc, old_onset, old_duration = notes[-1]
                if raw[i] == '>':
                    delta = old_duration / 2
                    carry = Fraction(1, 2)
                else:
                    delta = -old_duration / 2
                    carry = Fraction(3, 2)
                notes[-1] = (pc, old_onset, old_duration + delta)
                pos += delta
                i += 1
                continue
            if raw[i] == '"':
                match = CHORD_PATTERN.match(raw, i)
                if match is None:
                    raise ValueError('unterminated chord tag')
                tags.append((match.group(1), pos))
                i = match.end()
                continue
            match = NOTE_PATTERN.match(raw, i)
            if match is None:
                raise ValueError(f'unsupported ABC token {raw[i:]!r}')
            symbol = match.group('note')
            duration = _length(match.group('length')) * carry
            carry = Fraction(1)
            pc = None
            if symbol.lower() != 'z':
                letter = symbol.upper()
                accidental = match.group('acc')
                if accidental:
                    accidental_state[letter] = {'^': 1, '_': -1, '=': 0}[accidental]
                accidental_step = accidental_state.get(letter, KEY_ALTERATIONS[score['key']].get(letter, 0))
                pc = (PC_BASE[letter] + accidental_step) % 12
            notes.append((pc, pos, duration))
            pos += duration
            i = match.end()
        if not notes:
            raise ValueError('measure without timed material')
        scale = score['unit_ticks']
        def tick(v):
            v = v * scale
            if v.denominator != 1:
                raise ValueError('time grid does not divide 24 ticks per quarter')
            return int(v)
        onset = tick(cursor)
        measures.append(Measure(
            len(measures) + 1, onset, tick(pos),
            tuple(Tone(pc, onset + tick(start), tick(dur))
                  for pc, start, dur in notes if pc is not None),
            tuple(HarmonyTag(name, onset + tick(offset)) for name, offset in tags),
        ))
        cursor += pos
    return measures


def harmonic_pcs(label: str) -> tuple[int, frozenset[int]]:
    match = CHORD_NAME.fullmatch(label)
    if match is None:
        raise ValueError(f'unsupported chord label {label!r}')
    letter, sign, qual = match.groups()
    root = (PC_BASE[letter] + {'#': 1, 'b': -1, '': 0}[sign]) % 12
    intervals = {
        None: (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 7, 10),
        'm7': (0, 3, 7, 10), 'maj7': (0, 4, 7, 11),
    }[qual]
    return root, frozenset((root + n) % 12 for n in intervals)


def melody_reduction(score: dict) -> list[Meaning]:
    """Consecutive notated-bar windows, starting after the written pickup.
    Grow windows to >=3 unique pitch classes, stop at 7; no claim that each
    is a chord. The first sounding pitch becomes an *analytical* root.
    """
    ms = parse_abc_excerpt(score)[score['pickup_bars']:]
    groups = []
    current = []
    for m in ms:
        combined = {tone.pitch_class for bar in current + [m] for tone in bar.tones}
        if current and len(combined) > 7:
            if len({n.pitch_class for b in current for n in b.tones}) < 3:
                raise ValueError('not enough pitch classes before maximum')
            groups.append(current)
            current = []
        current.append(m)
        if len(current) >= 2 and len({n.pitch_class for b in current for n in b.tones}) >= 3:
            groups.append(current)
            current = []
    if current:
        remaining = {n.pitch_class for b in current for n in b.tones}
        if len(remaining) < 3:
            if not groups:
                raise ValueError('entire score lacks three pitch classes')
            if len(remaining | {n.pitch_class for b in groups[-1] for n in b.tones}) > 7:
                raise ValueError('cannot safely merge short final phrase')
            groups[-1].extend(current)
        else:
            groups.append(current)
    out = []
    for group in groups:
        pitches = {n.pitch_class for b in group for n in b.tones}
        root = group[0].tones[0].pitch_class
        assert 3 <= len(pitches) <= 7
        out.append(canonical_from_notes(score['collection'], score['modal'], root, pitches,
                                        source=1, onset=group[0].onset,
                                        duration=sum(b.duration for b in group)))
    return out


def chord_annotation_reduction(score: dict) -> list[Meaning]:
    """Translate literal annotated triad/seventh labels to pitch-class sets.
    Durations are spans until the next chord *annotation*, so an inherited
    chart symbol stays active. Accompaniment is not present in this score.
    """
    ms = parse_abc_excerpt(score)
    tagged = [tag for bar in ms for tag in bar.tags]
    if not tagged:
        return []
    end = ms[-1].onset + ms[-1].duration
    out = []
    for i, tag in enumerate(tagged):
        next_time = tagged[i + 1].onset if i + 1 < len(tagged) else end
        if next_time <= tag.onset:
            raise ValueError('non-positive chord annotation span')
        root, pitches = harmonic_pcs(tag.name)
        out.append(canonical_from_notes(score['collection'], score['modal'], root, pitches,
                                        source=1, onset=tag.onset,
                                        duration=next_time-tag.onset))
    return out


def body_without_frame(m: Meaning, scheme: str) -> str:
    serial = encode_v14([m], scheme)
    return serial.partition('|')[2]


def score_report(score: dict) -> dict:
    measures = parse_abc_excerpt(score)
    # Source timings validated from ABC token parsing and explicit pickup.
    melodic = melody_reduction(score)
    harmonic = chord_annotation_reduction(score)
    analyses = {}
    for kind, events in [('melody_bar_windows', melodic), ('score_chord_tags', harmonic)]:
        if not events:
            continue
        metrics = {}
        for scheme in SCHEMES:
            prior = encode_v13(events, scheme)
            new = encode_v14(events, scheme)
            v12 = full_v12(events, scheme)
            assert decode_v14(new, scheme) == events
            assert len(new) <= len(prior) <= len(v12)
            unchanged_body = 0
            tested = 0
            for distance in range(1, 12):
                for e in events:
                    shifted = transpose(e, distance)
                    checked = decode_v14(encode_v14([shifted], scheme), scheme)
                    assert checked == [shifted]
                    tested += 1
                    unchanged_body += body_without_frame(e, scheme) == body_without_frame(shifted, scheme)
            metrics[scheme] = {
                'v0_12_full_event_chars': len(v12),
                'v0_13_chars': len(prior),
                'v0_14_chars': len(new),
                'savings_vs_v0_12_chars': len(v12) - len(new),
                'savings_vs_v0_13_chars': len(prior) - len(new),
                'transposition_invariant_bodies': unchanged_body,
                'transposition_checks': tested,
                'v0_14_roundtrip': True,
            }
        analyses[kind] = {
            'events': len(events),
            'frame_changes': transition_counts(events),
            'written_events': [
                {'onset': e.onset_tick, 'duration': e.duration_ticks,
                 'root_pc': e.root, 'sound_pcs': sorted(set_sound(e)),
                 'source_point': e.source_point,
                 'encoded_coordinate': encode_v14([e])[0:100]}
                for e in events[:4]
            ],
            'comparators': metrics,
        }
    all_pcs = {t.pitch_class for m in measures for t in m.tones}
    scale = {
        (score['collection'] + o) % 12 for o in (0, 2, 4, 5, 7, 9, 11)
    }
    tag_pcs = {pc for b in measures for tag in b.tags for pc in harmonic_pcs(tag.name)[1]}
    return {
        'title': score['title'], 'source': score['source_url'],
        'written_bars_including_pickup': len(measures),
        'pitched_note_attacks': sum(len(m.tones) for m in measures),
        'score_chord_tag_count': sum(len(m.tags) for m in measures),
        'observed_pitch_classes': sorted(all_pcs),
        'chromatic_outside_declared_collection': sorted(all_pcs - scale),
        'chord_tag_pitches_outside_declared_collection': sorted(tag_pcs - scale),
        'declared_parent_collection_pc': score['collection'],
        'declared_modal_center': score['modal'],
        'analyses': analyses,
    }


def report() -> dict:
    pieces = {name: score_report(score) for name, score in SCORES.items()}
    result = {
        'version': 'v0.15 research candidate',
        'project': 'Musical Coordinates',
        'scope': 'Reproducible REAL-score excerpts; lossless only relative to analytical pitch-class reductions, NOT full scores',
        'input_type': 'published ABC monophonic scores and printed chord-label annotations; no audio analysis',
        'source_reference_dates': 'accessed 2026-12-09',
        'source_points_are': 'deterministic analyst-specified Ionian source (1), not composer intent',
        'modal_centers_are': 'declared analytical context, not proven perceptual tonic',
        'three_competing_strong_schemes': list(SCHEMES),
        'important_boundaries': [
            'Melody windows are sets of distinct pitch classes, NOT complete melodies or simultaneous chords.',
            'Chord tags describe the published setting, not an actual sounding accompaniment or original compositional instructions.',
            'Durations and event onsets are derived from the limited scored ABC data; each window loses internal note timing.',
            'v0.14 relative and custom star schemes all preserve the SAME reduced Meaning object.',
            'Our optimized relative_sparse comparator is a distinct strong encoding, NOT conventional Roman numeral nomenclature.',
            'Scores do not establish a modal change within a work merely because a chromatic tone occurs.',
            'A uniform frame through a single work means v0.14 should tie v0.13.',
            'Lean source formalizes typed stream properties, not ABC transcription fidelity, Python parser, or character counts.',
        ],
        'scores': pieces,
        'total_reduced_events': sum(a['events'] for p in pieces.values() for a in p['analyses'].values()),
    }
    return result


if __name__ == '__main__':
    print(json.dumps(report(), indent=2))
