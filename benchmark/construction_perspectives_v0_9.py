"""v0.9: constructive source-perspective semantics and information loss.

This module is not a human-cognition study or a demonstration of general
notation superiority. The 7 source points are the primary notes of a single
12-semitone major-parent collection. Target root is independently chosen.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import product
import json

S7 = (0, 2, 4, 5, 7, 9, 11)


def borrowed_triad(target_root: int, source_point: int) -> tuple[int, ...]:
    """Take +2 point steps in source shape; transplant offsets to target root."""
    if not 0 <= target_root < 12 or not 0 <= source_point < 7:
        raise ValueError('root must be 0..11 and source_point 0..6')
    base = S7[source_point]
    return tuple((target_root + S7[(source_point+step)%7] - base) % 12
                 for step in (0, 2, 4))


def conventional_major(target_root: int) -> tuple[int, ...]:
    if not 0 <= target_root < 12:
        raise ValueError('root must be 0..11')
    return (target_root, (target_root + 4) % 12, (target_root + 7) % 12)


@dataclass(frozen=True)
class PerspectiveMeaning:
    collection: int
    modal_center: int
    root: int
    source_point: int
    onset_tick: int = 120

    def __post_init__(self):
        if not (0 <= self.collection < 12 and 0 <= self.modal_center < 7
                and 0 <= self.root < 12 and 0 <= self.source_point < 7
                and self.onset_tick >= 0):
            raise ValueError('PerspectiveMeaning field is outside domain')


@dataclass(frozen=True)
class PerspectiveMessage:
    collection: int
    modal_center: int
    root_offset: int
    source_point: int
    onset_tick: int


def encode(m: PerspectiveMeaning) -> PerspectiveMessage:
    return PerspectiveMessage(m.collection, m.modal_center,
                              (m.root-m.collection)%12,
                              m.source_point, m.onset_tick)


def decode(c: PerspectiveMessage) -> PerspectiveMeaning:
    return PerspectiveMeaning(c.collection, c.modal_center,
                              (c.root_offset+c.collection)%12,
                              c.source_point, c.onset_tick)


def contextual_pitch_key(m: PerspectiveMeaning):
    """Same declared context, pitch classes and time; OMIT source instruction."""
    return (m.collection, m.modal_center, m.root, m.onset_tick,
            borrowed_triad(m.root, m.source_point))


def bare_note_key(m: PerspectiveMeaning):
    """Conventional-note-only content model, not a universal chord grammar."""
    return (m.root, borrowed_triad(m.root, m.source_point))


def fixed_bits_for_choice(count: int) -> int:
    """Minimum width of a distinct fixed-size binary tag with count values."""
    if count < 1:
        raise ValueError('Positive choice count required')
    return (count - 1).bit_length()


def verify_all() -> dict:
    # True semantics of the 7 construction sources: three chromatic templates.
    sources_by_shape = defaultdict(list)
    for source_point in range(7):
        sources_by_shape[borrowed_triad(0, source_point)].append(source_point)
    expected = {
        (0, 4, 7): [0, 3, 4],
        (0, 3, 7): [1, 2, 5],
        (0, 3, 6): [6],
    }
    assert dict(sources_by_shape) == expected
    for root in range(12):
        assert borrowed_triad(root, 0) == conventional_major(root)
        assert borrowed_triad(root, 3) == conventional_major(root)
        assert borrowed_triad(root, 4) == conventional_major(root)

    # Every context, sounding root, and source perspective is represented.
    full_words = set()
    contextual_pitch_words = Counter()
    bare_words = set()
    for origin, modal, root, source in product(range(12), range(7), range(12), range(7)):
        m = PerspectiveMeaning(origin, modal, root, source)
        full_word = encode(m)
        assert decode(full_word) == m
        full_words.add(full_word)
        contextual_pitch_words[contextual_pitch_key(m)] += 1
        bare_words.add(bare_note_key(m))
    assert len(full_words) == 12*7*12*7 == 7056
    assert len(contextual_pitch_words) == 12*7*12*3 == 3024
    assert sorted(Counter(contextual_pitch_words.values()).items()) == [
        (1, 1008), (3, 2016)
    ]
    assert len(bare_words) == 12*3 == 36

    # Two actual, different authored constructions with exactly same sound.
    ionian = PerspectiveMeaning(0,5,9,0,120)
    lydian = PerspectiveMeaning(0,5,9,3,120)
    assert ionian != lydian
    assert contextual_pitch_key(ionian) == contextual_pitch_key(lydian)
    assert encode(ionian) != encode(lydian)

    return {
        'version': 'v0.9 candidate',
        'information_domain': 'collection, modal, sounding root, source point, onset tick',
        'sound_domain': 'root-ordered pitch classes only (triads)',
        'source_templates': {','.join(map(str,k)): v for k,v in expected.items()},
        'full_source_context_meanings': len(full_words),
        'contextual_note_time_labels': len(contextual_pitch_words),
        'excess_full_meanings_over_contextual_note_labels':
          len(full_words) - len(contextual_pitch_words),
        'full_meanings_in_ambiguous_contextual_note_groups':
          sum(size * groups for size, groups in Counter(contextual_pitch_words.values()).items() if size > 1),
        'contextual_label_multiplicities': {
          str(k): v for k,v in Counter(contextual_pitch_words.values()).items()
        },
        'bare_root_and_sound_labels': len(bare_words),
        'all_full_meaning_roundtrips': len(full_words),
        'major_source_count': 3,
        'minimum_fixed_bits_to_identify_one_of_three_equal_sound_major_sources':
          fixed_bits_for_choice(3),
        'minimum_fixed_bits_to_identify_one_of_two_equal_sound_sources':
          fixed_bits_for_choice(2),
        'claim_not_made': 'universally shorter notation or exhaustive construction grammar',
    }


if __name__ == '__main__':
    print(json.dumps(verify_all(), indent=2))
