"""Research v0.24: evidence-gated decoding of author-authored compact chord codes.

ONLY `62` has a directly documented semantic rule: La (point 6), then
2 repeated +2-solfa-point jumps, yielding La-Do-Mi. Other historical
spellings remain uninterpreted, even when one was paired with an Am
example in prior illustrative research. A slash in a historical code is
just a lexical separator here, never inferred to be a bass instruction.

The MC24L packet is a canonical, lossless UTF-8 transport for ALL legacy
labels, whether interpreted or not. A confirmed `62` may additionally be
translated into the existing MC23C typed construction grammar. Neither the
Python parser nor its finite tests are certified by the separate Lean proofs.
"""
from __future__ import annotations
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Optional
import json
import re

from benchmark import chord_grammar_v0_23 as g

VERSION = '0.24'
CONFIRMED = '62'
ORIGINAL_EXAMPLES = (
    '62', 'y034', 'a#/y034', 'v034', 'i/v034', 'i/y034', '4:4034',
)
EVIDENCE = {
  '62': {
    'status': 'confirmed',
    'rule': 'root point 6 (La) followed by exactly two +2-point jumps',
    'source': 'Earlier user-confirmed Musical Coordinates chord construction example',
  },
  'y034': {'status': 'undecoded', 'source': 'User spreadsheet / prior examples'},
  'a#/y034': {'status': 'undecoded', 'source': 'User spreadsheet / prior examples'},
  'v034': {'status': 'undecoded', 'source': 'User spreadsheet / prior examples'},
  'i/v034': {'status': 'undecoded', 'source': 'User spreadsheet / prior examples'},
  'i/y034': {'status': 'undecoded', 'source': 'User spreadsheet / prior examples'},
  '4:4034': {'status': 'undecoded', 'source': 'User spreadsheet / prior examples'},
}

@dataclass(frozen=True)
class SurfaceAnalysis:
    raw: str
    segments: tuple[str, ...]
    status: str
    confirmed_rule: Optional[str]
    def __post_init__(self):
        validate_label(self.raw)
        if self.segments != tuple(self.raw.split('/')):
            raise ValueError('surface segments must reconstruct the original string')
        if self.status not in ('confirmed', 'undecoded'):
            raise ValueError('invalid interpretation status')
        if self.confirmed_rule is not None and self.raw != CONFIRMED:
            raise ValueError('no semantic rule is documented for this code')


def validate_label(label: str) -> None:
    if type(label) is not str or len(label) > 200:
        raise ValueError('legacy code must be text with at most 200 characters')


def analyze_surface(label: str) -> SurfaceAnalysis:
    validate_label(label)
    # Splitting is *only* lexical; no semantics attached to slash or its sides.
    if label == CONFIRMED:
        return SurfaceAnalysis(label, (label,), 'confirmed', EVIDENCE[label]['rule'])
    return SurfaceAnalysis(label, tuple(label.split('/')), 'undecoded', None)


def render_surface(analysis: SurfaceAnalysis) -> str:
    """Never normalize case, whitespace, Unicode, separators, or symbols."""
    if type(analysis) is not SurfaceAnalysis:
        raise TypeError('expected a SurfaceAnalysis')
    return analysis.raw


def serialize_label(label: str) -> str:
    """Versioned and delimiter-safe; distinguish empty text from missing text."""
    validate_label(label)
    return 'MC24L:' + label.encode('utf-8').hex()


def deserialize_label(packet: str) -> str:
    if type(packet) is not str or not packet.startswith('MC24L:'):
        raise ValueError('not an MC24L label packet')
    hex_text = packet[6:]
    if len(hex_text) % 2 or re.fullmatch(r'[0-9a-f]*', hex_text) is None:
        raise ValueError('noncanonical UTF-8 hex')
    try:
        label = bytes.fromhex(hex_text).decode('utf-8')
    except UnicodeDecodeError as ex:
        raise ValueError('invalid UTF-8') from ex
    validate_label(label)
    if serialize_label(label) != packet:
        raise ValueError('noncanonical packet')
    return label


def six_two_point_numbers() -> tuple[int, int, int]:
    """Fixed one-based continent points: La, Do, Mi."""
    return tuple(((6 - 1 + 2 * jump) % 7) + 1 for jump in range(3))


def six_two_offsets() -> tuple[int, int, int]:
    return tuple(g.S7[point-1] for point in six_two_point_numbers())


def decode_confirmed(label: str, clock: int = 4, home: int = 6) -> Optional[g.Chord]:
    """Unknown labels DO NOT acquire speculative chord semantics."""
    validate_label(label)
    g.require_int(clock, 1, 12, 'collection clock')
    g.require_int(home, 1, 7, 'modal home')
    if label != CONFIRMED:
        return None
    # Source is the root's fixed point (La/6), NOT necessarily modal home.
    # The rest of the record is not invented: no bass, note IDs, or durations.
    return g.Chord(clock=clock, home=home, root=g.S7[5], source=6,
                   tones=(g.Instruction(2, 0), g.Instruction(4, 0)),
                   bass=None, notes=(), legacy=label)


def decode_to_mc23_packet(label: str, clock: int = 4, home: int = 6) -> Optional[str]:
    chord = decode_confirmed(label, clock, home)
    return None if chord is None else g.encode(chord)


def preserve_on_known_chord(known_chord: g.Chord, raw_label: str) -> g.Chord:
    """Attach an opaque string to independently established chord meaning.

    This DOES NOT infer chord meaning from the label, and it cannot change
    sound, performance notes, source, bass, or collection.
    """
    validate_label(raw_label)
    if type(known_chord) is not g.Chord:
        raise TypeError('requires independently established typed chord')
    return replace(known_chord, legacy=raw_label)


def six_two_pitch_classes(clock: int) -> tuple[int, int, int]:
    g.require_int(clock, 1, 12, 'collection clock')
    return tuple((g.origin(clock) + off) % 12 for off in six_two_offsets())


def report() -> dict:
    sample=[]
    for raw in ORIGINAL_EXAMPLES:
        entry=analyze_surface(raw)
        decoded=decode_confirmed(raw)
        packet=decode_to_mc23_packet(raw)
        if deserialize_label(serialize_label(raw)) != raw or render_surface(entry) != raw:
            raise AssertionError(f'lossless label failure: {raw!r}')
        if packet is not None and g.decode(packet) != decoded:
            raise AssertionError(f'known semantic roundtrip failure: {raw!r}')
        sample.append({
            'raw':raw, 'lexical_segments_only':list(entry.segments),
            'interpretation_status':entry.status,
            'documented_rule':entry.confirmed_rule,
            'typed_mc23_packet_available':packet is not None,
            'confirmed_constructed_pitch_classes_C_collection':(
                list(decoded.chord_pcs()) if decoded is not None else None),
        })
    cases=0
    confirmed_packets=0
    for clock in range(1,13):
        for home in range(1,8):
            for raw in ORIGINAL_EXAMPLES:
                cases+=1
                label=deserialize_label(serialize_label(raw))
                chord=decode_confirmed(label,clock,home)
                if raw == CONFIRMED:
                    if chord is None or g.decode(g.encode(chord)) != chord or g.decode(g.encode(chord,True)) != chord:
                        raise AssertionError('confirmed chord did not roundtrip')
                    if chord.chord_pcs() != six_two_pitch_classes(clock):
                        raise AssertionError('inconsistent regular-stack meaning')
                    confirmed_packets += 2
                elif chord is not None:
                    raise AssertionError('undocumented code was interpreted')
    return {
       'research_version':VERSION,
       'boundary':'Partial evidence-backed decoding, not a complete historical-code grammar',
       'distinct_sourced_example_spellings':len(ORIGINAL_EXAMPLES),
       'confirmed_spellings':1,
       'undecoded_spellings':len(ORIGINAL_EXAMPLES)-1,
       'frame_contexts':12*7,
       'code_frame_checks':cases,
       'confirmed_mc23_roundtrips':confirmed_packets,
       'confirmed_62_point_numbers':list(six_two_point_numbers()),
       'confirmed_62_names':[g.NAMES[g.S7[p-1]] for p in six_two_point_numbers()],
       'confirmed_62_C_collection_pitch_classes':list(six_two_pitch_classes(4)),
       'confirmed_62_D_collection_pitch_classes':list(six_two_pitch_classes(6)),
       'historical_examples':sample,
       'important_boundaries':[
         'The spelling `62` is a chord-construction code; `4:6` denotes collection and modal home.',
         'A slash in `a#/y034` is not assumed to mean slash bass.',
         'No meanings are guessed for y, v, i, a#, 034, or 4:4034.',
         'The illustrative Am label paired with y034 in v0.23 does not establish a general y034 decoder.',
         'Neither UTF-8 transport encoding nor lexical tokenization measures musical efficiency.',
         'No registered MIDI performance, note identity, timing, or guitar voicing is inferred from `62`.',
         'Python text decoding is finite-tested; Lean proves corresponding typed invariants only.'
       ]
    }


if __name__ == '__main__':
    print(json.dumps(report(),ensure_ascii=False,indent=2))
