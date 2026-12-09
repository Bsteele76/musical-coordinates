"""v0.8 — reproducible expressive coverage, NOT cognition or speed evidence.

Pitch classes: 0=C, ..., 11=B, independent of octave and spelling.
Parent: one of 12 major-parent collection origins. Mode center: 0..6.
A relative 12-bit mask is an explicit guaranteed fallback representation;
not a claim that all natural-language chord instructions are yet formalized.
"""
from __future__ import annotations
from dataclasses import dataclass
from math import comb
import json

ALL_12 = (1 << 12) - 1
S7 = (0, 2, 4, 5, 7, 9, 11)


def check_pc(p: int):
    if not isinstance(p, int) or not 0 <= p < 12:
        raise ValueError(f'Pitch class out of range: {p!r}')


def encode_mask(absolute_mask: int, collection: int) -> int:
    """Relative bit d identifies the absolute sounding pitch (collection+d)%12."""
    check_pc(collection)
    if not isinstance(absolute_mask, int) or not 0 <= absolute_mask <= ALL_12:
        raise ValueError('12-bit pitch-class mask required')
    return ((absolute_mask >> collection) | (absolute_mask << (12-collection))) & ALL_12


def decode_mask(relative_mask: int, collection: int) -> int:
    check_pc(collection)
    if not isinstance(relative_mask, int) or not 0 <= relative_mask <= ALL_12:
        raise ValueError('12-bit relative mask required')
    return ((relative_mask << collection) | (relative_mask >> (12-collection))) & ALL_12


def transpose_mask(absolute_mask: int, semitones: int) -> int:
    """Transpose sounding pitches by an integer semitone count."""
    return decode_mask(absolute_mask, semitones % 12)


def sounding_pitches(mask: int) -> tuple[int, ...]:
    return tuple(p for p in range(12) if mask & (1 << p))


def explicit_distances(root: int, pitches: tuple[int, ...]) -> tuple[int, ...]:
    check_pc(root)
    if any(not 0 <= p < 12 for p in pitches):
        raise ValueError('Pitch class outside 0..11')
    return tuple((p - root) % 12 for p in pitches)


def decode_distances(root: int, distances: tuple[int, ...]) -> tuple[int, ...]:
    check_pc(root)
    return tuple((root + d) % 12 for d in distances)


@dataclass(frozen=True)
class Instruction:
    """Preserved instruction tag; not a complete semantics for every algorithm."""
    kind: str
    steps: int = 0
    source_point: int | None = None  # if a transplanted shape
    distances: tuple[int, ...] = ()

    def __post_init__(self):
        if self.kind not in {'unspecified','regular_stack','transplanted_shape','explicit_distances'}:
            raise ValueError(f'Unknown instruction type: {self.kind}')
        if self.steps < 0:
            raise ValueError('Steps must be nonnegative')
        if self.source_point is not None and not 0 <= self.source_point < 7:
            raise ValueError('Source point must lie in 0..6')


@dataclass(frozen=True)
class PitchMeaning:
    collection: int
    modal_center: int
    mask: int
    root: int
    onset_tick: int = 0
    instruction: Instruction = Instruction('unspecified')

    def __post_init__(self):
        check_pc(self.collection)
        check_pc(self.root)
        if not 0 <= self.modal_center < 7 or not 0 <= self.mask <= ALL_12 or self.onset_tick < 0:
            raise ValueError('Pitch meaning field out of range')


@dataclass(frozen=True)
class RelativePitchMessage:
    collection: int
    modal_center: int
    mask: int
    root_offset: int
    onset_tick: int
    instruction: Instruction


def encode_pitch(m: PitchMeaning) -> RelativePitchMessage:
    return RelativePitchMessage(
        m.collection, m.modal_center, encode_mask(m.mask, m.collection),
        (m.root - m.collection) % 12, m.onset_tick, m.instruction,
    )


def decode_pitch(m: RelativePitchMessage) -> PitchMeaning:
    return PitchMeaning(
        m.collection, m.modal_center, decode_mask(m.mask, m.collection),
        (m.collection + m.root_offset) % 12, m.onset_tick, m.instruction,
    )


def root_is_sounding(m: PitchMeaning) -> bool:
    return bool(m.mask & (1 << m.root))


@dataclass(frozen=True)
class RegisteredMeaning:
    collection: int
    modal_center: int
    anchor_midi: int
    midi_notes: tuple[int, ...]
    onset_tick: int
    duration_ticks: int
    instruction: Instruction

    def __post_init__(self):
        check_pc(self.collection)
        if not 0 <= self.modal_center < 7:
            raise ValueError('Modal center must be in 0..6')
        if not 0 <= self.anchor_midi <= 127 or any(not 0 <= p <= 127 for p in self.midi_notes):
            raise ValueError('MIDI note/anchor must be 0..127')
        if self.onset_tick < 0 or self.duration_ticks < 0:
            raise ValueError('Onset and duration must be nonnegative integer ticks')


@dataclass(frozen=True)
class RegisteredRelativeMessage:
    collection: int
    modal_center: int
    anchor_midi: int
    signed_offsets: tuple[int, ...]
    onset_tick: int
    duration_ticks: int
    instruction: Instruction


def encode_registered(m: RegisteredMeaning) -> RegisteredRelativeMessage:
    return RegisteredRelativeMessage(
        m.collection, m.modal_center, m.anchor_midi,
        tuple(p-m.anchor_midi for p in m.midi_notes),
        m.onset_tick, m.duration_ticks, m.instruction,
    )


def decode_registered(m: RegisteredRelativeMessage) -> RegisteredMeaning:
    return RegisteredMeaning(
        m.collection, m.modal_center, m.anchor_midi,
        tuple(m.anchor_midi + d for d in m.signed_offsets),
        m.onset_tick, m.duration_ticks, m.instruction,
    )


def combinatorial_counts() -> dict[str,int]:
    chromatic_3_to_7 = sum(comb(12, n) for n in range(3, 8))
    diatonic_3_to_7 = sum(comb(7, n) for n in range(3, 8))
    rooted_chromatic = sum(n * comb(12,n) for n in range(3,8))
    return {
      'nonempty_pitch_class_sets': (2**12)-1,
      'chromatic_3_to_7_sets': chromatic_3_to_7,
      'diatonic_3_to_7_sets_per_collection': diatonic_3_to_7,
      'contextual_1_to_12': (2**12-1) * 12 * 7,
      'contextual_3_to_7': chromatic_3_to_7 * 12 * 7,
      'contextual_strict_diatonic_3_to_7': diatonic_3_to_7 * 12 * 7,
      'rooted_contextual_3_to_7': rooted_chromatic * 12 * 7,
    }


def verify_full_domain() -> dict[str,object]:
    """All 4096 masks x 12 parents x 7 centers, including empty masks.

    Also checks an independent relative-mask inverse, a sounding-root example,
    arbitrary offset lists, and an exact registered pitch/time example.
    """
    count = 0
    for absolute_mask in range(1 << 12):
        pitches = sounding_pitches(absolute_mask)
        for k in range(12):
            rel_mask = encode_mask(absolute_mask,k)
            assert decode_mask(rel_mask,k) == absolute_mask
            assert decode_mask(encode_mask(absolute_mask,k),k) == absolute_mask
            for modal in range(7):
                # All event combinations, not a statistically sampled chord corpus.
                # Root 0 is allowed even if not sounding; rooted cases are a subdomain.
                event = PitchMeaning(k, modal, absolute_mask, 0, 123,
                                     Instruction('explicit_distances',distances=(0,2,4)))
                decoded = decode_pitch(encode_pitch(event))
                assert decoded == event
                count += 1
            if pitches:
                root = pitches[0]
                assert decode_distances(root,explicit_distances(root,pitches)) == pitches
                assert root_is_sounding(PitchMeaning(k,0,absolute_mask,root))
    assert count == (1 << 12) * 12 * 7 == 344064

    # Every 3..7-rooted case is included in the arithmetic; verify counts by
    # actual enumeration of possible sounding roots per mask.
    rooted_counter = 0
    for mask in range(1, 1 << 12):
        size = mask.bit_count()
        if 3 <= size <= 7:
            rooted_counter += len(sounding_pitches(mask))*12*7
    assert rooted_counter == 1485792

    instruction_one = Instruction('explicit_distances',distances=(0,4,7))
    instruction_two = Instruction('transplanted_shape',source_point=0,steps=2)
    same_sound_a = PitchMeaning(0,0,(1<<9)|(1<<1)|(1<<4),9,200,instruction_one)
    same_sound_b = PitchMeaning(0,0,(1<<9)|(1<<1)|(1<<4),9,200,instruction_two)
    assert same_sound_a.mask == same_sound_b.mask and same_sound_a != same_sound_b
    assert encode_pitch(same_sound_a) != encode_pitch(same_sound_b)

    registered = RegisteredMeaning(0,5,69,(69,73,76,69),123,48,instruction_one)
    assert decode_registered(encode_registered(registered)) == registered
    assert encode_registered(registered).signed_offsets == (0,4,7,0)

    return {
      'version': 'v0.8 candidate',
      'all_mask_parent_mode_roundtrips_including_empty': count,
      'rooted_3_to_7_cases_counted_by_independent_enumeration': rooted_counter,
      'nonempty_mask_parent_mode_roundtrips': count - 12*7,
      'intent_collision_kept_distinct': True,
      'registered_midi_and_tick_example': True,
      'counts': combinatorial_counts(),
      'claims_not_proved': [
        'all conceivable construction procedures have formally specified syntax and semantics',
        'universal superiority in symbol counts or human cognition',
        'arbitrary registered MIDI voices are constrained consistently with a separately supplied pitch mask',
      ],
    }


if __name__ == '__main__':
    print(json.dumps(verify_full_domain(), indent=2))
