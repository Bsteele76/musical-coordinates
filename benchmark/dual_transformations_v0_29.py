"""v0.29: passive reframing versus active transposition.

The user's seven modal letters i,d,p,y,x,a,n and compact regular triad
construction 'p2' are used as established. The `~37` fallback used for
nondiatonic/pitch-ocean cases is an EXPLICITLY NEW BENCHMARK SYNTAX:
relative chromatic anchor + offsets 3 and 7 semitones. This does NOT
purport to decode the historical codes y034, v034, or a#/y034.

A frame is declared ONCE per passage for ALL four systems. Conventional
Roman labels here are a carefully scoped lower-case minor-triad comparator,
not a universal parser of conventional Roman harmonic analysis.

Tasks:
 C = recover exact ordered sounding pitch classes and collection (optional
     independently chosen modal home), NOT a chosen construction origin;
 V = additionally recover the BENCHMARK-DECLARED measuring origin, method,
     and relative instruction. Absolute and Roman labels carry metadata.
 S = V but absolute/Roman can share a single construction annotation per
     homogeneous passage; never count redundant frame declarations.

Per-frame repeated-chord passages test amortization, not repertoire frequencies.
No version claims unique cognitive/notation supremacy or original intention.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import csv
import json
import re

VERSION = "0.29"
STAR = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")
STARP = {x: i for i, x in enumerate(STAR)}
S7 = (0, 2, 4, 5, 7, 9, 11)
MODES = "idpyxan"
OCEAN_LABELS = {1: "i.", 3: "d.", 6: "y.", 8: "x.", 10: "a."}
REL_LABELS = {v: MODES[i] for i, v in enumerate(S7)} | OCEAN_LABELS
REL_LOOKUP = {v: k for k, v in REL_LABELS.items()}
ROMAN = ("i", "ii", "iii", "iv", "v", "vi", "vii")
ROMAN_LOOKUP = {v: i for i, v in enumerate(ROMAN)}
SYSTEMS = ("absolute", "roman", "coordinates", "numeric")
TASKS = ("C", "V", "S")
CHORD_RE = re.compile(r"^(C#|D#|F#|G#|A#|C|D|E|F|G|A|B)m$")
ROMAN_RE = re.compile(r"^(#)?(vii|iii|vi|iv|ii|v|i)$")
FRAME_RE = re.compile(r"^(1[0-2]|[1-9])(?::([1-7]))?(?:\[([^\[\]]+)\])?$")
COORD_STACK_RE = re.compile(r"^([idpyxan])2$")
COORD_FALLBACK_RE = re.compile(r"^([idpyxan](?:\.)?)~37$")
NUM_STACK_RE = re.compile(r"^([1-7])2$")
NUM_FALLBACK_RE = re.compile(r"^@(1[01]|[0-9])~37$")
ANNO_RE = re.compile(r"^(.+)\{([^{}]+)\}$")


def clock_origin(clock: int) -> int:
    if type(clock) is not int or clock not in range(1, 13):
        raise ValueError("clock must be an integer 1..12")
    return (clock - 4) % 12


def address(clock: int, pitch: int) -> int:
    return (pitch - clock_origin(clock)) % 12


def sound(clock: int, relative_address: int) -> int:
    return (clock_origin(clock) + relative_address) % 12


def reframe_address(old: int, new: int, relative: int) -> int:
    return address(new, sound(old, relative))


def point_stack(clock: int, point: int, jump_count: int = 2) -> tuple[int, ...]:
    if point not in range(1, 8) or jump_count < 0:
        raise ValueError("bad continent or jump count")
    return tuple(sound(clock, S7[(point - 1 + 2 * j) % 7])
                 for j in range(jump_count + 1))


@dataclass(frozen=True)
class View:
    """One declared analysis perspective, not inferred authorial intention."""
    kind: str                       # 'solfa_stack' or 'chromatic_offsets'
    root_relative: int              # 0..11; permits oceans
    offsets: tuple[int, ...]        # 0,2,4 in continent steps OR 0,3,7 semitones

    def __post_init__(self):
        if self.kind not in ("solfa_stack", "chromatic_offsets"):
            raise ValueError("unknown measurement kind")
        if self.root_relative not in range(12):
            raise ValueError("root address out of range")
        allowed = ((0, 2, 4) if self.kind == "solfa_stack" else (0, 3, 7))
        if self.offsets != allowed:
            raise ValueError("invalid instruction for this finite benchmark")
        if self.kind == "solfa_stack" and self.root_relative not in S7:
            raise ValueError("continent stack may not start at an ocean")


def notes_for_view(clock: int, view: View) -> tuple[int, ...]:
    if view.kind == "solfa_stack":
        return point_stack(clock, S7.index(view.root_relative) + 1)
    root = sound(clock, view.root_relative)
    return tuple((root + d) % 12 for d in view.offsets)


@dataclass(frozen=True)
class Observation:
    operation: str                 # 'fixed_stars' or 'fixed_construction'
    clock: int
    notes: tuple[int, int, int]
    view: View
    home: int | None = None

    def __post_init__(self):
        clock_origin(self.clock)
        if self.home is not None and (type(self.home) is not int or self.home not in range(1, 8)):
            raise ValueError("home must be 1..7")
        if len(self.notes) != 3 or any(n not in range(12) for n in self.notes):
            raise ValueError("bad sounding pitches")
        if notes_for_view(self.clock, self.view) != self.notes:
            raise ValueError("view does not reproduce the sounding pitches")


def observation(operation: str, clock: int, home: int | None = None) -> Observation:
    clock_origin(clock)
    if operation == "fixed_stars":
        notes = (4, 7, 11)  # E-G-B as pitches, regardless of the view
    elif operation == "fixed_construction":
        notes = point_stack(clock, 3)  # Phrygian p2, always
    else:
        raise ValueError("unsupported operation")
    root_rel = address(clock, notes[0])
    if root_rel in S7 and point_stack(clock, S7.index(root_rel) + 1) == notes:
        view = View("solfa_stack", root_rel, (0, 2, 4))
    else:
        view = View("chromatic_offsets", root_rel, (0, 3, 7))
    return Observation(operation, clock, notes, view, home)


def view_token(view: View, system: str = "coordinates") -> str:
    if system == "coordinates":
        root = REL_LABELS[view.root_relative]
        return root + ("2" if view.kind == "solfa_stack" else "~37")
    if system == "numeric":
        return (str(S7.index(view.root_relative) + 1) + "2" if view.kind == "solfa_stack"
                else "@" + str(view.root_relative) + "~37")
    raise ValueError("unknown view vocabulary")


def decode_view(clock: int, token: str, system: str = "coordinates") -> View:
    clock_origin(clock)
    if system == "coordinates":
        match = COORD_STACK_RE.fullmatch(token)
        if match:
            rel = S7[MODES.index(match.group(1))]
            return View("solfa_stack", rel, (0, 2, 4))
        match = COORD_FALLBACK_RE.fullmatch(token)
        if match and match.group(1) in REL_LOOKUP:
            return View("chromatic_offsets", REL_LOOKUP[match.group(1)], (0, 3, 7))
    elif system == "numeric":
        match = NUM_STACK_RE.fullmatch(token)
        if match:
            return View("solfa_stack", S7[int(match.group(1)) - 1], (0, 2, 4))
        match = NUM_FALLBACK_RE.fullmatch(token)
        if match:
            return View("chromatic_offsets", int(match.group(1)), (0, 3, 7))
    else:
        raise ValueError("unknown view vocabulary")
    raise ValueError(f"invalid {system} construction {token!r}")


def absolute_label(notes: tuple[int, ...]) -> str:
    if notes[1:] != ((notes[0] + 3) % 12, (notes[0] + 7) % 12):
        raise ValueError("not a root-position minor triad")
    return STAR[notes[0]] + "m"


def absolute_decode(label: str) -> tuple[int, ...]:
    match = CHORD_RE.fullmatch(label)
    if not match:
        raise ValueError("unsupported absolute label")
    root = STARP[match.group(1)]
    return root, (root + 3) % 12, (root + 7) % 12


def roman_label(clock: int, notes: tuple[int, ...]) -> str:
    absolute_label(notes)
    r = address(clock, notes[0])
    if r in S7:
        return ROMAN[S7.index(r)]
    # Every ocean is immediately after a uniquely selected continent in
    # this benchmark. # is chromatic alteration of that degree, not a mode.
    below = r - 1
    if below not in S7:
        raise ValueError("unsupported Roman chromatic degree")
    return "#" + ROMAN[S7.index(below)]


def roman_decode(clock: int, label: str) -> tuple[int, ...]:
    match = ROMAN_RE.fullmatch(label)
    if not match:
        raise ValueError("unsupported Roman comparator")
    r = S7[ROMAN_LOOKUP[match.group(2)]] + (1 if match.group(1) else 0)
    root = sound(clock, r)
    return root, (root + 3) % 12, (root + 7) % 12


def encode_label(event: Observation, system: str, tier: str) -> str:
    if tier not in TASKS or system not in SYSTEMS:
        raise ValueError("unknown tier or system")
    if system == "absolute":
        label = absolute_label(event.notes)
    elif system == "roman":
        label = roman_label(event.clock, event.notes)
    else:
        label = view_token(event.view, system)
    if tier == "V" and system in ("absolute", "roman"):
        label += "{" + view_token(event.view) + "}"
    return label


def decode_label(clock: int, label: str, system: str,
                 tier: str, shared_view: View | None = None) -> tuple[tuple[int, ...], View | None]:
    if tier not in TASKS or system not in SYSTEMS:
        raise ValueError("unknown tier or system")
    view = None
    if system in ("absolute", "roman"):
        if tier == "V":
            match = ANNO_RE.fullmatch(label)
            if not match:
                raise ValueError("required view annotation is absent")
            label, tagged_view = match.groups()
            view = decode_view(clock, tagged_view)
        elif tier == "S":
            if shared_view is None:
                raise ValueError("missing shared construction context")
            view = shared_view
        notes = absolute_decode(label) if system == "absolute" else roman_decode(clock, label)
        if view is not None and notes_for_view(clock, view) != notes:
            raise ValueError("construction metadata conflicts with sounding pitches")
    else:
        view = decode_view(clock, label, system)
        notes = notes_for_view(clock, view)
    return notes, view


def frame_header(event: Observation, system: str, tier: str) -> str:
    hdr = str(event.clock)
    if event.home is not None:
        hdr += ":" + str(event.home)
    if tier == "S" and system in ("absolute", "roman"):
        hdr += "[" + view_token(event.view) + "]"
    return hdr + ";"


def encode_passage(event: Observation, system: str, tier: str, length: int) -> str:
    if length < 1 or type(length) is not int:
        raise ValueError("passage length must be positive")
    return frame_header(event, system, tier) + " ".join(
        encode_label(event, system, tier) for _ in range(length))


def decode_passage(text: str, system: str, tier: str) -> tuple[int, int | None,
                                                                 tuple[tuple[int, ...], ...],
                                                                 tuple[View | None, ...]]:
    if ";" not in text:
        raise ValueError("missing frame separator")
    header, body = text.split(";", 1)
    match = FRAME_RE.fullmatch(header)
    if not match:
        raise ValueError("bad shared frame")
    clock = int(match.group(1))
    clock_origin(clock)
    home = int(match.group(2)) if match.group(2) else None
    embedded_view = match.group(3)
    if (tier == "S" and system in ("absolute", "roman")) != (embedded_view is not None):
        raise ValueError("unexpected or missing shared construction rule")
    shared_view = decode_view(clock, embedded_view) if embedded_view is not None else None
    if not body or "  " in body or body.strip() != body:
        raise ValueError("noncanonical passage")
    decoded = tuple(decode_label(clock, tok, system, tier, shared_view)
                    for tok in body.split(" "))
    return clock, home, tuple(d[0] for d in decoded), tuple(d[1] for d in decoded)


def check_passage(event: Observation, system: str, tier: str, n: int) -> tuple[str, int]:
    encoding = encode_passage(event, system, tier, n)
    clock, home, notes, views = decode_passage(encoding, system, tier)
    if clock != event.clock or home != event.home:
        raise AssertionError("frame was not preserved")
    if notes != (event.notes,) * n:
        raise AssertionError("sounding pitches changed")
    if tier != "C" and views != (event.view,) * n:
        raise AssertionError("measurement perspective lost")
    return encoding, len(encoding)


def experiment() -> tuple[dict, list[dict]]:
    rows = []
    for op in ("fixed_stars", "fixed_construction"):
        for n in (1, 4, 16):
            for clock in range(1, 13):
                event = observation(op, clock)
                for tier in TASKS:
                    for system in SYSTEMS:
                        encoded, cost = check_passage(event, system, tier, n)
                        rows.append(dict(operation=op, events_per_frame=n,
                                         clock=clock, frame=STAR[clock_origin(clock)],
                                         notes="-".join(STAR[p] for p in event.notes),
                                         view=view_token(event.view), tier=tier, system=system,
                                         characters=cost, encoding=encoded, admissible=True))
    totals = {}
    for op in ("fixed_stars", "fixed_construction"):
        totals[op] = {}
        for n in (1, 4, 16):
            totals[op][str(n)] = {
                tier: {s: sum(r["characters"] for r in rows if
                              r["operation"] == op and r["events_per_frame"] == n
                              and r["tier"] == tier and r["system"] == s)
                       for s in SYSTEMS} for tier in TASKS}
    # home variants: ensure metadata is never inadvertently confused with
    # the chord root or collection and is counted only once per passage.
    home_checks = 0
    for op in ("fixed_stars", "fixed_construction"):
        for clock in range(1, 13):
            for home in range(1, 8):
                event = observation(op, clock, home)
                for tier in TASKS:
                    for system in SYSTEMS:
                        check_passage(event, system, tier, 4)
                        home_checks += 1
    fixed = [observation("fixed_stars", c) for c in range(1, 13)]
    transposed = [observation("fixed_construction", c) for c in range(1, 13)]
    assert sum(e.view.kind == "solfa_stack" for e in fixed) == 3
    assert {e.clock for e in fixed if e.view.kind == "solfa_stack"} == {4, 6, 11}
    assert all(view_token(e.view) == "p2" for e in transposed)
    assert all(e.notes == (4, 7, 11) for e in fixed)
    report = {
        "version": VERSION,
        "scope": "Two operations x 12 collection frames; 1/4/16 repeated chord events per frame",
        "tasks": {
            "C": "Sounding notes + one shared collection declaration; optional shared modal home",
            "V": "C plus declared current measuring origin, measurement type, ordered offsets",
            "S": "V, but absolute/Roman may move identical construction metadata to one shared passage header"
        },
        "systems": {
            "absolute": "root + minor quality; plus view annotation for V",
            "roman": "lowercase minor Roman root degree relative to the Ionian-reference collection, # preceding degree for oceans; plus view for V",
            "coordinates": "user-defined [idpyxan]2 regular chord; NEW explicitly marked ~37 chromatic fallback for other frames",
            "numeric": "optimized numeric relative start + stack count; same new fallback strategy"
        },
        "rows_verified": len(rows),
        "independent_modal_home_checks": home_checks,
        "total_characters": totals,
        "fixed_stars_plain_stack_frames": [e.clock for e in fixed if e.view.kind == "solfa_stack"],
        "fixed_stars_chromatic_fallback_frames": [e.clock for e in fixed if e.view.kind == "chromatic_offsets"],
        "transposed_view_labels": [view_token(e.view) for e in transposed],
        "limitations": [
            "These are two synthetic minor-triad demonstrations, not representative repertoire.",
            "Frame cost is charged once PER passage for ALL four systems. When frame changes, all systems re-declare it.",
            "The fallbacks marked ~37 and @...~37 are NEW benchmark conventions, NOT verified original chord shorthand.",
            "Roman labels are a partial, explicitly limited comparator; full historical Roman syntax may differ.",
            "Chosen viewpoints are analysis metadata; not authorial or psychological perspectives inferred from pitches.",
            "V costs include required source instructions; conventional baselines can share such annotations in S.",
            "Modal home changes do not change notes and are optional shared metadata, not chord roots.",
            "Only pitch classes, not exact register/voicing, timing, spelling or enharmonic semantics, are tested.",
            "Lean theorem source must be compiled on GitHub; Python tests do not constitute Lean verification.",
        ],
    }
    return report, rows


def write_results(path: Path) -> dict:
    result, rows = experiment()
    path.mkdir(parents=True, exist_ok=True)
    (path / "dual_transformations_v0_29.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    with (path / "dual_transformations_v0_29.csv").open("w", newline="", encoding="utf-8") as handle:
        w = csv.DictWriter(handle, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    with (path / "dual_transformations_frames_v0_29.csv").open("w", newline="", encoding="utf-8") as handle:
        names = ("operation", "clock", "collection_star", "notes", "coordinates", "absolute", "roman", "numeric")
        w = csv.DictWriter(handle, fieldnames=names)
        w.writeheader()
        for op in ("fixed_stars", "fixed_construction"):
            for c in range(1, 13):
                e = observation(op, c)
                w.writerow(dict(operation=op, clock=c, collection_star=STAR[clock_origin(c)],
                                notes="-".join(STAR[p] for p in e.notes),
                                coordinates=encode_label(e, "coordinates", "C"),
                                absolute=encode_label(e, "absolute", "C"),
                                roman=encode_label(e, "roman", "C"),
                                numeric=encode_label(e, "numeric", "C")))
    return result


if __name__ == "__main__":
    print(json.dumps(write_results(Path(__file__).resolve().parent.parent / "results"), indent=2))
