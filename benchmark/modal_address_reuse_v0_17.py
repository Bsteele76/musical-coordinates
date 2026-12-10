"""v0.17: permanent addresses vs tonic-relative map architectures.

The two query types BOTH return (permanent point, diatonic triad quality).
The workloads and primitive-operation counts are explicitly defined models,
not measurements of human memory or universal complexity lower bounds.
A separate candidate eliminator operates on ASSUMED tonic-anchored interval
observations; it cannot identify absolute collection pitch without an anchor.

This version intentionally does not change or invalidate v0.16 note-event data.
"""
from __future__ import annotations

from dataclasses import dataclass
from collections import Counter
from pathlib import Path
import json

PARENT = (0, 2, 4, 5, 7, 9, 11)  # Ionian parent's diatonic addresses
MODE_NAMES = ('Ionian', 'Dorian', 'Phrygian', 'Lydian', 'Mixolydian', 'Aeolian', 'Locrian')
POINT_NAMES = ('Do', 'Re', 'Mi', 'Fa', 'Sol', 'La', 'Ti')
QUALITIES = ('major', 'minor', 'minor', 'major', 'major', 'minor', 'diminished')
# Expected signatures, starting at a proposed tonic, with degrees zero through six.
MODE_SIGNATURES = tuple(tuple((PARENT[(m + j) % 7] - PARENT[m]) % 12 for j in range(7)) for m in range(7))
MAJOR_TEMPLATE = MODE_SIGNATURES[0]
MINOR_TEMPLATE = MODE_SIGNATURES[5]
# These are sparse DIFFERENCES of the mode's diatonic scale-degree offsets.
# The A minor / C major pattern provides the minor template. Locrian's
# diminished fifth must not be discarded merely because its third is minor.
PATCH_FAMILIES = ('major', 'minor', 'minor', 'major', 'major', 'minor', 'minor')
BASE_MODE = {'major': 0, 'minor': 5}
MODE_PATCHES = tuple({i: v - MODE_SIGNATURES[BASE_MODE[fam]][i]
                      for i, v in enumerate(MODE_SIGNATURES[m])
                      if v != MODE_SIGNATURES[BASE_MODE[fam]][i]}
                     for m, fam in enumerate(PATCH_FAMILIES))


def check_index(name: str, val: int, high: int = 6) -> None:
    if type(val) is not int or not 0 <= val <= high:
        raise ValueError(f'{name} must be an integer 0..{high}')


def degree_from_point(point: int, modal_center: int) -> int:
    """Zero-based relative degree. Fixed-address Do=0; modal center from 0 to 6."""
    check_index('point', point)
    check_index('modal_center', modal_center)
    return (point - modal_center) % 7


def point_from_degree(modal_center: int, degree: int) -> int:
    check_index('modal_center', modal_center)
    check_index('degree', degree)
    return (modal_center + degree) % 7


def triad_quality_from_offsets(signature: tuple[int, ...], degree: int) -> str:
    check_index('degree', degree)
    root = signature[degree]
    third = (signature[(degree + 2) % 7] - root) % 12
    fifth = (signature[(degree + 4) % 7] - root) % 12
    # All regular diatonic triads in major-scale rotations have one of these.
    return {(4, 7): 'major', (3, 7): 'minor', (3, 6): 'diminished'}[(third, fifth)]


def patch_signature(modal_center: int) -> tuple[int, ...]:
    check_index('modal_center', modal_center)
    base = MODE_SIGNATURES[BASE_MODE[PATCH_FAMILIES[modal_center]]]
    patch = MODE_PATCHES[modal_center]
    return tuple(base[i] + patch.get(i, 0) for i in range(7))


def materialized_ordinal_table() -> tuple[tuple[tuple[int, str], ...], ...]:
    """49 record table: [center][degree] -> (stable_point, quality)."""
    return tuple(tuple((point_from_degree(center, degree),
                        QUALITIES[point_from_degree(center, degree)])
                       for degree in range(7))
                 for center in range(7))


ORDINAL_TABLE = materialized_ordinal_table()


def by_permanent_point(center: int, point: int) -> tuple[int, str]:
    check_index('modal_center', center)
    check_index('point', point)
    return point, QUALITIES[point]


def by_ordinal_table(center: int, degree: int) -> tuple[int, str]:
    check_index('modal_center', center)
    check_index('degree', degree)
    return ORDINAL_TABLE[center][degree]


def by_major_minor_patch(center: int, degree: int) -> tuple[int, str]:
    check_index('modal_center', center)
    check_index('degree', degree)
    sig = patch_signature(center)
    return point_from_degree(center, degree), triad_quality_from_offsets(sig, degree)


def by_optimized_shared_map(center: int, degree: int) -> tuple[int, str]:
    """An optimized conventional system may also use the shared permanent map."""
    return by_permanent_point(center, point_from_degree(center, degree))


def observed_candidates(observations: tuple[tuple[int, int], ...]) -> tuple[int, ...]:
    """Return zero-based modal centers compatible with tonic-anchored probes.

    Each observation (diatonic_degree, semitone_distance) is an ASSUMED
    identified modal degree 0..6 from a candidate tonic. Raw audio peaks
    alone do not establish this degree or tonic; no absolute tonic is inferred.
    """
    for d, semitones in observations:
        check_index('diatonic_degree', d)
        check_index('semitones', semitones, 11)
    return tuple(m for m, sig in enumerate(MODE_SIGNATURES)
                 if all(sig[d] == s for d, s in observations))


def directed_transitions() -> tuple[tuple[int, int], ...]:
    return tuple((old, new) for old in range(7) for new in range(7) if old != new)


def relabel_count_if_materialized() -> int:
    """Count changing labels IF seven labels are explicitly rewritten at every switch."""
    return sum(degree_from_point(p, old) != degree_from_point(p, new)
               for old, new in directed_transitions() for p in range(7))


@dataclass(frozen=True)
class Counts:
    reads: int = 0
    conversions: int = 0  # one modulo-7 mapping from one address system to another
    template_reads: int = 0
    patch_checks: int = 0
    interval_calculations: int = 0
    quality_classifications: int = 0

    def __add__(self, other: 'Counts') -> 'Counts':
        return Counts(*(a + b for a, b in zip(vars(self).values(), vars(other).values())))


def quality_query(center: int, identifier: int, input_kind: str, architecture: str) -> tuple[tuple[int, str], Counts]:
    """All methods return exactly the same stable point and triad quality.

    Conversion = one modular map operation; read = a record lookup.
    In major/minor+patch: build the three notes of a diatonic triad
    without storing all seven offset values; each of the 3 reads checks
    whether the mode-specific scale-degree adjustment is present.
    """
    check_index('modal_center', center)
    check_index('identifier', identifier)
    if input_kind not in ('point', 'degree'):
        raise ValueError('unknown input kind')
    if architecture not in ('permanent', 'seven_maps', 'major_minor_patch', 'optimized_shared'):
        raise ValueError('unknown architecture')
    if input_kind == 'point':
        p = identifier
        d = None
    else:
        d = identifier
        p = None
    if architecture in ('permanent', 'optimized_shared'):
        if p is None:
            p = point_from_degree(center, d)
            return (p, QUALITIES[p]), Counts(reads=1, conversions=1)
        return (p, QUALITIES[p]), Counts(reads=1)
    if architecture == 'seven_maps':
        if d is None:
            d = degree_from_point(p, center)
            return by_ordinal_table(center, d), Counts(reads=1, conversions=1)
        return by_ordinal_table(center, d), Counts(reads=1)
    # Explicit major/minor template + alteration workflow.
    if d is None:
        d = degree_from_point(p, center)
        extra = 1
    else:
        extra = 0
    base = MODE_SIGNATURES[BASE_MODE[PATCH_FAMILIES[center]]]
    patch = MODE_PATCHES[center]
    indices = (d, (d+2)%7, (d+4)%7)
    notes = tuple(base[i] + patch.get(i, 0) for i in indices)
    third = (notes[1] - notes[0]) % 12
    fifth = (notes[2] - notes[0]) % 12
    quality = {(4,7):'major',(3,7):'minor',(3,6):'diminished'}[(third, fifth)]
    return (point_from_degree(center,d),quality), Counts(
        conversions=extra + (0 if p is not None else 1),
        template_reads=3, patch_checks=3, interval_calculations=2,
        quality_classifications=1,
    )


def workload(input_kind: str) -> dict:
    """42 directed changes × 7 roots = 294 lookups.

    A point-addressed workload has points as caller input. A degree-addressed
    workload uses 0..6 from the CURRENT mode. Both expose the same answer.
    """
    results = {}
    transitions = directed_transitions()
    for architecture in ('permanent', 'seven_maps', 'major_minor_patch', 'optimized_shared'):
        totals = Counts()
        calls = 0
        for old, new in transitions:
            for pt in range(7):
                inp = pt if input_kind == 'point' else degree_from_point(pt, new)
                got, cnt = quality_query(new, inp, input_kind, architecture)
                assert got == (pt, QUALITIES[pt]), (architecture, new, pt, got)
                totals += cnt
                calls += 1
        results[architecture] = dict(vars(totals), lookups=calls)
    return results


def report() -> dict:
    assert len(directed_transitions()) == 42
    assert relabel_count_if_materialized() == 294
    assert sum(len(p) for p in MODE_PATCHES) == 6
    return {
        'version': 'v0.17 knowledge reuse and modal identification candidate',
        'status': 'Python-verified finite experiment; Lean candidate pending GitHub verification',
        'point_convention': '0..6 internal maps user permanent points 1..7; center is separately selected',
        'modality':'tonic assumed for discovery probes; no absolute collection orientation is inferred',
        'candidate_evidence': {
            'major_third_degree': [MODE_NAMES[m] for m in observed_candidates(((2,4),))],
            'minor_third_degree': [MODE_NAMES[m] for m in observed_candidates(((2,3),))],
            'minor_third_plus_perfect_fifth': [MODE_NAMES[m] for m in observed_candidates(((2,3),(4,7)))],
            'minor_third_plus_diminished_fifth': [MODE_NAMES[m] for m in observed_candidates(((2,3),(4,6)))],
        },
        'semantic_checks': {
            'modal_signatures': [list(s) for s in MODE_SIGNATURES],
            'all_mode_degree_lookup_agreement': 49,
            'two_template_patch_replacements': [dict(p) for p in MODE_PATCHES],
            'patch_alteration_count': sum(len(p) for p in MODE_PATCHES),
        },
        'storage_model': {
            'seven_materialized_maps_records': 49,
            'permanent_quality_map_records': 7,
            'major_minor_template_offset_entries': 14,
            'major_minor_patch_entries': 6,
            'major_minor_template_selector_entries': 7,
            'note': '49 vs 7 concerns this model of direct lookup records; two-template counts are not byte-equivalent. All optimized schemes may reuse a shared map.'
        },
        'workloads': {
            'directed_center_changes': 42,
            'roots_examined_per_change': 7,
            'query_count_per_input_kind': 294,
            'materialized_relabel_events': relabel_count_if_materialized(),
            'stable_point_relabel_events': 0,
            'seven_map_pointer_switches_possible': 42,
            'point_input': workload('point'),
            'degree_input': workload('degree'),
        },
        'limits': [
            'All 294 lookups in the controlled workload are synthetic, not real performance observations.',
            'An optimized tonic-relative system can hold a permanent map internally and tie direct point access.',
            'We do not claim traditional musicians store 49 separate maps or perform 294 physical rewrites.',
            'Primitive counts follow a declared algorithm; alternative caching/vectorized lookup can change them.',
            'Candidate elimination assumes tonic is selected and diatonic degree of evidence is known; raw audio may be ambiguous.',
            'A collection transposition is not identifiable from relative intervals alone.',
            'Seven-mode scale rotation and chord-quality proofs concern 12-TET diatonic parent collections.',
            'Lean proves only explicitly coded finite and algebraic properties, not the Python benchmark or human cognitive cost.',
        ],
    }


if __name__ == '__main__':
    print(json.dumps(report(), indent=2))
