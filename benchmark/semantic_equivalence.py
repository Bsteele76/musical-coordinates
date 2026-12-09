"""Reproducible, restricted semantic-equivalence model (v0.7).

No external dependencies, no appeal to empirical learning results.
Two independently written decoders:
  coordinates: 7-point +2 stack traversal;
  conventional: root plus a quality interval template.

The information tier in the positive result is: declared major-parent
collection, primary point and two or three regular +2 steps.
The output is root-ordered pitch CLASSES, NOT registered MIDI voicing.
"""
from __future__ import annotations
from dataclasses import dataclass
from itertools import product

S7 = (0, 2, 4, 5, 7, 9, 11)
QUALITY_BY_POINT = (
    ("maj", "maj7"),
    ("min", "min7"),
    ("min", "min7"),
    ("maj", "maj7"),
    ("maj", "dom7"),
    ("min", "min7"),
    ("dim", "m7b5"),
)
QUALITY_INTERVALS = {
    "maj": (0, 4, 7), "min": (0, 3, 7), "dim": (0, 3, 6),
    "maj7": (0, 4, 7, 11), "min7": (0, 3, 7, 10),
    "dom7": (0, 4, 7, 10), "m7b5": (0, 3, 6, 10),
}

@dataclass(frozen=True)
class StandardMeaning:
    collection_pc: int  # C=0
    root_index: int     # zero-based parent primary point, 0=Do, 5=La
    is_seventh: bool

    def __post_init__(self):
        if not (0 <= self.collection_pc < 12 and 0 <= self.root_index < 7):
            raise ValueError('Expected collection 0..11 and point 0..6')


def standard_cases():
    return [StandardMeaning(k, r, e)
            for k, r, e in product(range(12), range(7), (False, True))]


def coordinate_pitches(m: StandardMeaning) -> tuple[int, ...]:
    """Root plus regular +2 primary-point jumps; octave reduced only for P tier."""
    return tuple((m.collection_pc + S7[(m.root_index + 2*j) % 7]) % 12
                 for j in range(4 if m.is_seventh else 3))


def quality_for(m: StandardMeaning) -> str:
    return QUALITY_BY_POINT[m.root_index][int(m.is_seventh)]


def conventional_pitches(m: StandardMeaning) -> tuple[int, ...]:
    """An independent root+quality-template decoder, not diatonic traversal."""
    root = (m.collection_pc + S7[m.root_index]) % 12
    return tuple((root + step) % 12 for step in QUALITY_INTERVALS[quality_for(m)])


def contextual_quality_label(m: StandardMeaning) -> tuple[int, int, str]:
    """Full S-tier encoding: shared parent header, sounding root, quality."""
    return m.collection_pc, (m.collection_pc + S7[m.root_index]) % 12, quality_for(m)


def bare_quality_label(m: StandardMeaning) -> tuple[int, str]:
    """Common chord shorthand; NOT an encoding of its original parent collection."""
    _, root, quality = contextual_quality_label(m)
    return root, quality


def decode_full_standard_family(label: tuple[int, int, str]) -> StandardMeaning:
    """Inverse of contextual encoding ON the restricted standard family only.

    Unrecognized and non-diatonic labels must fail rather than be guessed.
    """
    parent, absolute_root, quality = label
    if not (0 <= parent < 12 and 0 <= absolute_root < 12):
        raise ValueError('Invalid pitch-class header')
    matches = [m for m in standard_cases() if contextual_quality_label(m) == label]
    if len(matches) != 1:
        raise ValueError(f'Not exactly one matching standard meaning: {label!r}')
    return matches[0]


def two_constructions_same_sound() -> tuple[tuple[int, ...], tuple[int, ...]]:
    """C-parent La stack, raised middle vs major template transplanted to La."""
    altered = (S7[5], (S7[0] + 1) % 12, S7[2])
    transplanted = tuple((S7[5] + t) % 12 for t in QUALITY_INTERVALS['maj'])
    return altered, transplanted


def verify():
    cases = standard_cases()
    parity = [(m, coordinate_pitches(m), conventional_pitches(m)) for m in cases]
    bad = [x for x in parity if x[1] != x[2]]
    assert not bad, bad[:3]
    codewords = [contextual_quality_label(m) for m in cases]
    assert len(set(codewords)) == len(cases) == 168
    assert all(decode_full_standard_family(code) == m
               for m, code in zip(cases, codewords))
    assert coordinate_pitches(StandardMeaning(0, 5, False)) == (9, 0, 4)  # 62
    assert coordinate_pitches(StandardMeaning(0, 4, True)) == (7, 11, 2, 5)  # 53
    c_dm = StandardMeaning(0, 1, False)
    f_dm = StandardMeaning(5, 5, False)
    assert c_dm != f_dm and bare_quality_label(c_dm) == bare_quality_label(f_dm)
    assert two_constructions_same_sound() == ((9, 1, 4), (9, 1, 4))
    # Main conceptual distinction: neither parser preserves arbitrary construction
    # intent or voice leading, only the specified standard-family meaning.
    return {
        'standard_cases': len(cases),
        'pitch_sequence_equal': len(parity),
        'contextual_codewords_unique': len(set(codewords)),
        'contextual_round_trips': len(cases),
        'bare_Dm_collection_collision': True,
        'different_intent_same_pitch_sequence': True,
        'meaning_tier': 'parent collection + root + regular stack size',
        'output_tier': 'root-ordered pitch classes, no register/timing',
    }


if __name__ == '__main__':
    import json
    print(json.dumps(verify(), indent=2))
