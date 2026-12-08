"""Musical Coordinates v0.2: minimal, explicit reference semantics.

No external dependencies. Pitch classes are integers C=0 through B=11.
Collection clock is 1=A, ..., 12=G#. Auxiliary nodes use structural
(index, inset) pairs; strings such as '3.2' are not decimal numbers.
"""
from __future__ import annotations
from dataclasses import dataclass
from enum import Enum
from typing import Tuple

Z12 = tuple(range(12))
S7 = (0, 2, 4, 5, 7, 9, 11)
P5 = (0, 2, 4, 7, 9)
O7 = tuple(sorted(set(Z12) - set(S7)))  # chromatic offsets not in S7
SAND5 = tuple(sorted(set(Z12) - set(P5)))
S7_AUX = {1: 1, 2: 1, 4: 1, 5: 1, 6: 1}
P5_AUX = {1: 1, 2: 1, 3: 2, 4: 1, 5: 2}
CLOCK_LABELS = ("A", "A#", "B", "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#")

class Frame(Enum):
    STAR = "absolute chromatic"
    SOLFA7 = "seven-point solfa"
    PENT5 = "five-point major pentatonic"

@dataclass(frozen=True)
class Address:
    """An address: 1-based primary point and auxiliary inset.

    `Address(3, 2)` is a pentatonic sand node `3.2`, never float 3.2.
    """
    point: int
    inset: int = 0

    @property
    def label(self) -> str:
        return str(self.point) if self.inset == 0 else f"{self.point}.{self.inset}"

@dataclass(frozen=True)
class Context:
    frame: Frame
    origin: int = 0  # C=0 absolute pitch-class location for point 1
    mode: int | None = None  # independent modal-center metadata

    def __post_init__(self):
        if not 0 <= self.origin < 12:
            raise ValueError("Origin must be a pitch class 0..11")
        if self.frame is Frame.SOLFA7 and self.mode is not None and not 1 <= self.mode <= 7:
            raise ValueError("S7 mode must be 1..7")
        if self.frame is Frame.PENT5 and self.mode is not None and not 1 <= self.mode <= 5:
            raise ValueError("P5 center must be 1..5")
        if self.frame is Frame.STAR and self.mode is not None:
            raise ValueError("A star pitch has no inherited mode center")

    def transpose(self, semitones: int) -> Context:
        return Context(self.frame, (self.origin + semitones) % 12, self.mode)


def clock_to_pc(n: int) -> int:
    if not 1 <= n <= 12:
        raise ValueError("Clock must be 1..12")
    return (n - 4) % 12


def pc_to_clock(pc: int) -> int:
    if not 0 <= pc < 12:
        raise ValueError("Pitch class must be 0..11")
    return (pc + 3) % 12 + 1


def pivot_clock(n: int) -> int:
    """A half-turn in a one-based clock: 4<->10."""
    return ((n - 1 + 6) % 12) + 1


def offsets(frame: Frame) -> Tuple[int, ...]:
    if frame == Frame.SOLFA7:
        return S7
    if frame == Frame.PENT5:
        return P5
    raise ValueError("STAR addresses are pitch classes, not scale points")


def validate_address(frame: Frame, a: Address) -> None:
    if frame == Frame.STAR:
        raise ValueError("Use direct pitch-class integers for STAR")
    scale = offsets(frame)
    aux = S7_AUX if frame == Frame.SOLFA7 else P5_AUX
    if not 1 <= a.point <= len(scale):
        raise ValueError(f"Primary index out of range: {a}")
    if not 0 <= a.inset <= aux.get(a.point, 0):
        raise ValueError(f"Invalid auxiliary address for this frame: {a.label}")


def relative_offset(frame: Frame, a: Address) -> int:
    validate_address(frame, a)
    return offsets(frame)[a.point - 1] + a.inset


def absolute_pc(ctx: Context, a: Address) -> int:
    if ctx.frame == Frame.STAR:
        raise ValueError("STAR is already absolute; no relative address is used")
    return (ctx.origin + relative_offset(ctx.frame, a)) % 12


def decode_all_addresses(ctx: Context) -> dict[str, int]:
    """All 12 distinct addresses in the given contextual frame."""
    if ctx.frame == Frame.STAR:
        raise ValueError("Use integers 0..11 for STAR")
    aux = S7_AUX if ctx.frame == Frame.SOLFA7 else P5_AUX
    return {
        Address(p, i).label: absolute_pc(ctx, Address(p, i))
        for p in range(1, len(offsets(ctx.frame)) + 1)
        for i in range(1 + aux.get(p, 0))
    }


def lifted_offset(frame: Frame, zero_based_step: int) -> int:
    """Registered displacement from point 1, with signed full scale cycles.

    S7: lifted_offset(SOLFA7, 7)=12; P5: lifted_offset(PENT5, 5)=12.
    This is for *primary* points, not sand/ocean roots.
    """
    scale = offsets(frame)
    q, r = divmod(zero_based_step, len(scale))
    return 12*q + scale[r]


def primary_step_semitones(frame: Frame, start_point: int, signed_steps: int) -> int:
    if not 1 <= start_point <= len(offsets(frame)):
        raise ValueError("Start must be a primary point in the declared frame")
    i = start_point - 1
    return lifted_offset(frame, i + signed_steps) - lifted_offset(frame, i)


def registered_primary_midi(origin_midi: int, frame: Frame, primary_point: int, signed_steps: int = 0) -> int:
    """Exact pitch at a primary point; origin_midi fixes point-1 register."""
    if not 1 <= primary_point <= len(offsets(frame)):
        raise ValueError("Invalid primary point")
    return origin_midi + lifted_offset(frame, primary_point-1+signed_steps)


def registered_address_midi(origin_midi: int, frame: Frame, a: Address, cycles: int = 0) -> int:
    """Exact register for any auxiliary address, with explicit octave cycles."""
    return origin_midi + relative_offset(frame, a) + 12*cycles


def solfa_regular_stack(origin_midi: int, root: int, jumps: int, stride: int = 2) -> tuple[int, ...]:
    """One root plus `jumps` regular +/- stride steps in the S7 landscape.

    Thus root La (6) + two +2 jumps gives MIDI [A4,C5,E5] when
    the origin of point Do is C4 (60). A separate voiced-chord grammar
    is needed to represent inversions and arbitrary per-tone registers.
    """
    if not 1 <= root <= 7 or jumps < 0 or stride == 0:
        raise ValueError("Invalid root/jumps/stride")
    return tuple(60 + (origin_midi-60) + lifted_offset(Frame.SOLFA7, root-1+j*stride)
                 for j in range(jumps+1))


def ocean_pivot_pitches(solfa_origin_pc: int) -> frozenset[int]:
    """Select the five oceans after rotating the seven-note *reference* +6."""
    ocean_origin = (solfa_origin_pc + 6) % 12
    return frozenset((ocean_origin + o) % 12 for o in O7)


def pent_pitches(solfa_origin_pc: int) -> frozenset[int]:
    return frozenset((solfa_origin_pc + p) % 12 for p in P5)


def pent_to_pivot_ocean(solfa_origin_pc: int) -> dict[str, str]:
    """P5 point index -> matching ocean label under reference +6.

    The ocean list is not ordered the same way as the pentatonic list.
    """
    dest = Context(Frame.SOLFA7, (solfa_origin_pc+6) % 12)
    ocean_names = [Address(1,1),Address(2,1),Address(4,1),Address(5,1),Address(6,1)]
    reverse = {absolute_pc(dest,a): f"{a.point}." for a in ocean_names}
    return {str(j): reverse[(solfa_origin_pc+p) % 12] for j,p in enumerate(P5,start=1)}


def star_hue(clock_label: int) -> int:
    """12-hue wheel consistent with the user's workbook. 1=A red 0 deg."""
    if not 1 <= clock_label <= 12:
        raise ValueError("Clock 1..12")
    return (clock_label-1) * 30
