"""v0.10: explicit, reversible, equal-information chord-notation cost census.

Both encodings carry collection, independently declared modal center, onset,
absolute sounding root (directly or as collection-relative address), chosen
seven-point source construction, and number of +2-point stack jumps (2 or 3).
The 'augmented conventional' syntax is EXPERIMENTAL and NOT an established
standard. No claims about human cognition, universal shortest codes, or exact
registered voicing are made. Character counts are Unicode code-point lengths.
"""
from __future__ import annotations
from collections import Counter
from dataclasses import dataclass
from itertools import product
import json
import re

from benchmark.construction_perspectives_v0_9 import borrowed_triad

S7 = (0, 2, 4, 5, 7, 9, 11)
# C=0, C#=1, ..., B=11, using the project's fixed 12-star clock.
STAR_NAMES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")
# The twelve valid solfa addresses in chromatic order from collection Do.
REL_NAMES = ("1", "1.", "2", "2.", "3", "4", "4.", "5", "5.", "6", "6.", "7")
# Familiar sounding-quality lexemes, with an *invented* explicit source suffix.
# Quality is redundant once the source and size are specified; this baseline
# retains it to emulate recognizable chord symbols, not a provably optimal code.
QUALITIES = {
    2: ('', 'm', 'm', '', '', 'm', 'dim'),
    3: ('maj7', 'm7', 'm7', 'maj7', '7', 'm7', 'm7b5'),
}
STAR_TO_PC = {v: k for k, v in enumerate(STAR_NAMES)}
REL_TO_PC = {v: k for k, v in enumerate(REL_NAMES)}
COST_FIELDS = ("collection", "modal_center", "onset_tick", "root", "source_point", "jumps")


def clock_from_pc(p: int) -> int:
    return ((p + 3) % 12) + 1


def pc_from_clock(n: int) -> int:
    if not 1 <= n <= 12:
        raise ValueError('clock index must be 1..12')
    return (n - 4) % 12


@dataclass(frozen=True)
class Meaning:
    collection: int        # pitch class of Do, 0..11
    modal_center: int      # one-based permanent continent, 1..7
    onset_tick: int        # arbitrary nonnegative integer
    root: int              # absolute pitch class, 0..11
    source_point: int      # one-based original triad / seventh shape, 1..7
    jumps: int             # 2 triad, 3 seventh

    def __post_init__(self):
        if not (0 <= self.collection < 12 and 1 <= self.modal_center <= 7
                and self.onset_tick >= 0 and 0 <= self.root < 12
                and 1 <= self.source_point <= 7 and self.jumps in (2, 3)):
            raise ValueError('outside v0.10 comparison family')


def sounding(m: Meaning) -> tuple[int, ...]:
    """Root-ordered pitches; same +2 point construction used by both grammars."""
    base = S7[m.source_point - 1]
    return tuple((m.root + S7[(m.source_point - 1 + 2*i) % 7] - base) % 12
                 for i in range(m.jumps+1))


def chord_label(m: Meaning, kind: str) -> str:
    """Comparable full-information chord token (with fixed family context)."""
    rel = REL_NAMES[(m.root-m.collection) % 12]
    absolute = STAR_NAMES[m.root]
    if kind == 'coordinate':
        return f'{rel}/{m.source_point}{m.jumps}'
    if kind == 'absolute_annotated':
        # ~source jump annotation is custom; ordinary chord symbols omit source.
        return f'{absolute}~{m.source_point}{m.jumps}'
    if kind == 'relative_annotated':
        # A strong optimized comparison: same relative root, explicit source.
        return f'{rel}~{m.source_point}{m.jumps}'
    if kind == 'quality_annotated':
        # Conventional chord-quality surface + nonstandard source annotation.
        quality = QUALITIES[m.jumps][m.source_point-1]
        return f'{absolute}{quality}~{m.source_point}{m.jumps}'
    raise ValueError(f'unknown encoding {kind}')


def encode(m: Meaning, kind: str) -> str:
    # Same header and timestamp costs; only root vocabulary differs.
    return f'{clock_from_pc(m.collection)}:{m.modal_center}@{m.onset_tick}|{chord_label(m,kind)}'


def decode(serial: str, kind: str) -> Meaning:
    """Strict parser: no missing metadata, unknown tokens, or silent defaults."""
    match = re.fullmatch(r'([1-9]|1[0-2]):([1-7])@([0-9]+)\|(.+)', serial)
    if match is None:
        raise ValueError('invalid header or missing context')
    clock, mode, onset, chord = match.groups()
    # Avoid non-canonical integer spellings such as 0120.
    if str(int(onset)) != onset:
        raise ValueError('noncanonical onset tick')
    if kind == 'coordinate':
        delimiter, names = '/', REL_TO_PC
    elif kind == 'absolute_annotated':
        delimiter, names = '~', STAR_TO_PC
    elif kind == 'relative_annotated':
        delimiter, names = '~', REL_TO_PC
    elif kind == 'quality_annotated':
        delimiter, names = '~', STAR_TO_PC
    else:
        raise ValueError('unknown encoding')
    if chord.count(delimiter) != 1:
        raise ValueError('missing or duplicate construction delimiter')
    token, suffix = chord.split(delimiter)
    if not re.fullmatch(r'[1-7][23]', suffix):
        raise ValueError('unknown source or size')
    source, jumps = int(suffix[0]), int(suffix[1])
    if kind == 'quality_annotated':
        quality = QUALITIES[jumps][source-1]
        if not token.endswith(quality):
            raise ValueError('quality/source mismatch')
        token = token[:-len(quality)] if quality else token
    if token not in names:
        raise ValueError('unknown root')
    collection = pc_from_clock(int(clock))
    root = names[token] if kind in ('absolute_annotated','quality_annotated') else (collection + names[token]) % 12
    m = Meaning(collection, int(mode), int(onset), root, source, jumps)
    if encode(m, kind) != serial:
        raise ValueError('noncanonical spelling')
    return m


def all_meanings(onset: int = 120):
    for k, mode, root, source, jumps in product(range(12), range(1,8), range(12), range(1,8), (2,3)):
        yield Meaning(k,mode,onset,root,source,jumps)


def equal_sound(m: Meaning, kind: str) -> bool:
    return sounding(decode(encode(m,kind), kind)) == sounding(m)


def transpose(m: Meaning, shift: int) -> Meaning:
    return Meaning((m.collection+shift)%12, m.modal_center, m.onset_tick,
                   (m.root+shift)%12, m.source_point, m.jumps)


def costs(items) -> dict:
    totals = Counter()
    wins = Counter()
    example = {}
    for m in items:
        wire = {kind: encode(m,kind) for kind in ('coordinate','absolute_annotated','relative_annotated','quality_annotated')}
        for kind, token in wire.items():
            assert decode(token, kind) == m
            assert equal_sound(m,kind)
            totals[kind] += len(token)
        nc, na = len(wire['coordinate']),len(wire['absolute_annotated'])
        wins['coordinate_shorter' if nc < na else 'absolute_shorter' if nc > na else 'tie'] += 1
        # Despite different punctuation, both relative-root grammars have exact equal length.
        assert nc == len(wire['relative_annotated'])
        if m.collection == 0 and m.modal_center == 6 and m.root == 9 and m.source_point == 1 and m.jumps == 2:
            example = wire
    n = sum(wins.values())
    assert n > 0
    return {'events': n, 'total_codepoints': dict(totals), 'head_to_head':dict(wins),
            'example_C_parent_A_major_Ionian_source':example}


def full_census() -> dict:
    all_events = list(all_meanings())
    res = costs(all_events)
    assert res['events'] == 12*7*12*7*2 == 14112
    # All twelve possible roots used equally for every parent. There are 5
    # ocean-address names (two glyphs) and 5 sharp-star names (two glyphs).
    assert res['total_codepoints']['coordinate'] == res['total_codepoints']['absolute_annotated']
    assert res['total_codepoints']['coordinate'] == res['total_codepoints']['relative_annotated']
    assert res['total_codepoints']['quality_annotated'] >= res['total_codepoints']['absolute_annotated']
    for k, mode, source, jumps in product(range(12),range(1,8),range(1,8),(2,3)):
        # Across 11 nontrivial transpositions, full-event note names change,
        # but relative chord tokens do not. HEADER collection changes for both.
        original = Meaning(k,mode,120,0,source,jumps)
        for shift in range(1,12):
            shifted = transpose(original, shift)
            assert chord_label(shifted,'coordinate') == chord_label(original,'coordinate')
            assert chord_label(shifted,'absolute_annotated') != chord_label(original,'absolute_annotated')
    # A source-free chord quality can retain the SOUND but not the full meaning.
    a = Meaning(0,6,120,9,1,2)
    b = Meaning(0,6,120,9,4,2)
    assert a != b and sounding(a)==sounding(b)
    assert encode(a,'coordinate') != encode(b,'coordinate')
    return {
        'version':'v0.10',
        'status':'local Python evidence, Lean file is candidate until GitHub green',
        'domain':'12 collections x 7 modes x 12 roots x 7 source points x 2 stack sizes; tick=120',
        'meaning_fields':list(COST_FIELDS),
        'sound':'root-ordered pitch classes, no registered voicing',
        'unicode_codepoint_cost':res,
        'full_roundtrips_per_encoding':len(all_events),
        'transposition_note_rewrites_for_24_events_11_keys':24*11,
        'relative_chord_token_rewrites_for_24_events_11_keys':0,
        'source_free_not_admissible_for_full_meaning':True,
        'conventional_annotation_is_experimental':True,
        'claim_not_made':'universal shorter notation, full construction language, or cognitive improvement'
    }


if __name__ == '__main__':
    print(json.dumps(full_census(),indent=2))
