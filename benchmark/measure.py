"""Auditable representation-cost experiments for Musical Coordinates v0.4.

All algorithms return equivalent pitch-class SETS for the pentatonic task.
Counters are abstract algorithmic operations, NOT timings, cognitive measures,
or lower bounds on optimized programs. No external packages required.

v5 CSV is frozen evidence from the prior 168-chord factorial census. Its
information tier is the specified (collection, diatonic root, standard stack).
The CSV contains symbol lengths, not exact registered voicings or composer intent.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
from pathlib import Path
from collections import Counter
import csv
import json
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from benchmark.source_v0_2_model import S7, P5, O7, pivot_clock

BASE = Path(__file__).resolve().parent.parent
CHORD_DATA = BASE / 'benchmark' / 'v5_factorial_all_168_chords.csv'

# Major, minor, diminished, or seventh templates for the 14 standard diatonic
# root/stack types. Independent of the formula that walks the seven S7 offsets.
TEMPLATES = {
    (1,2):(0,4,7), (2,2):(0,3,7), (3,2):(0,3,7),
    (4,2):(0,4,7), (5,2):(0,4,7), (6,2):(0,3,7),
    (7,2):(0,3,6),
    (1,3):(0,4,7,11), (2,3):(0,3,7,10), (3,3):(0,3,7,10),
    (4,3):(0,4,7,11), (5,3):(0,4,7,10),
    (6,3):(0,3,7,10), (7,3):(0,3,6,10),
}

@dataclass
class Counts:
    template_reads: int = 0
    pitch_additions: int = 0
    pitch_mod_reductions: int = 0
    subset_membership_checks: int = 0
    pivot_additions: int = 0
    pivot_mod_reductions: int = 0
    point_reindex_lookups: int = 0
    bitmask_rotations: int = 0
    extracted_setbits: int = 0


def point_add(origin: int, offset: int, counts: Counts) -> int:
    counts.pitch_additions += 1
    counts.pitch_mod_reductions += 1
    return (origin + offset) % 12


def via_s7_subset(origin: int) -> tuple[frozenset[int], Counts]:
    """Inspect all seven parent points, filter two, translate five retained."""
    c = Counts()
    accepted_parent_indices = {0, 1, 2, 4, 5}  # delete Fa (4), Ti (7)
    chosen = []
    for index, offset in enumerate(S7):
        c.subset_membership_checks += 1
        if index in accepted_parent_indices:
            c.template_reads += 1
            chosen.append(point_add(origin, offset, c))
    return frozenset(chosen), c


def via_p5_direct(origin: int) -> tuple[frozenset[int], Counts]:
    """Direct five-note P5 template, with a declared origin."""
    c = Counts()
    chosen = []
    for off in P5:
        c.template_reads += 1
        chosen.append(point_add(origin, off, c))
    return frozenset(chosen), c


def via_ocean_pivot(origin: int) -> tuple[frozenset[int], Counts]:
    """Pivot S7 origin +6 and read oceans in P5 point order.

    This is intentionally an explicit procedure, rather than precompiling
    the result into the P5 template, so we can measure the pivot instruction.
    The five reindex operations reflect the declared P5 -> S7-ocean map.
    """
    c = Counts()
    c.pivot_additions += 1
    c.pivot_mod_reductions += 1
    rotated_origin = (origin + 6) % 12
    # At pivoted S7: P5 points 1..5 map to oceans 4.,5.,6.,1.,2.
    pivoted_ocean_offsets_in_p5_order = (6, 8, 10, 1, 3)
    assert set(pivoted_ocean_offsets_in_p5_order) == set(O7)
    chosen = []
    for off in pivoted_ocean_offsets_in_p5_order:
        c.point_reindex_lookups += 1
        c.template_reads += 1
        chosen.append(point_add(rotated_origin, off, c))
    return frozenset(chosen), c


def rot12(mask: int, offset: int) -> int:
    offset %= 12
    return ((mask << offset) | (mask >> (12 - offset))) & 0xFFF


def via_precompiled_bitmask(origin: int) -> tuple[frozenset[int], Counts]:
    """Optimized conventional pitch-class-set encoding: rotate 12-bit mask.

    Counts one bitmask rotation and five set-bit extraction iterations. It does
    not supply P5 primary labels/ordering until additional metadata is used.
    """
    c = Counts()
    base = sum(1 << p for p in P5)
    c.bitmask_rotations += 1
    x = rot12(base, origin)
    chosen = set()
    while x:
        low_bit = x & -x
        chosen.add(low_bit.bit_length() - 1)
        c.extracted_setbits += 1
        x ^= low_bit
    return frozenset(chosen), c


ALGORITHMS = {
    'S7 subset (inspect 7 points)': via_s7_subset,
    'P5 direct 5-point template': via_p5_direct,
    'S7 oceans +6 pivot/reindex': via_ocean_pivot,
    '12-bit precompiled mask': via_precompiled_bitmask,
}


def chord_parity_check() -> int:
    """Check independent conventional quality templates vs S7 stacks.

    This is a second decoding check. Both share the S7 collection definition,
    so they are not independent external source evidence.
    """
    checked = 0
    for origin in range(12):
        for root in range(1,8):
            for jumps in (2,3):
                native = tuple((origin + S7[(root - 1 + 2*i) % 7]) % 12
                               for i in range(jumps + 1))
                root_pc = (origin + S7[root-1]) % 12
                conventional = tuple((root_pc + delta) % 12
                                     for delta in TEMPLATES[(root,jumps)])
                if native != conventional:
                    raise AssertionError(f'Chord disagreement {origin=}, {root=}, {jumps=}: {native} vs {conventional}')
                checked += 1
    assert checked == 168
    return checked


def chord_length_census() -> dict:
    columns = ('abs_quality','rel_quality','abs_stack','rel_stack','roman_chars')
    with CHORD_DATA.open(newline='', encoding='utf-8') as input_file:
        rows = list(csv.DictReader(input_file))
    if len(rows) != 168:
        raise AssertionError(f'Expected 168 rows; found {len(rows)}')
    combinations = {(r['clock'],r['root'],r['jumps']) for r in rows}
    assert len(combinations) == 168
    totals = {col:sum(int(row[col]) for row in rows) for col in columns}
    assert totals == {'abs_quality':540,'rel_quality':468,'abs_stack':408,
                      'rel_stack':336,'roman_chars':444}, totals
    # Difference-in-differences identity for concatenative names.
    for row in rows:
        a,r,ab,s = [int(row[c]) for c in ('abs_quality','rel_quality','abs_stack','rel_stack')]
        assert a + s - r - ab == 0
    assert chord_parity_check() == 168
    comparison = {'rel_stack_shorter': 0, 'equal': 0, 'abs_quality_shorter': 0}
    roman = {'rel_stack_shorter': 0, 'equal': 0, 'roman_shorter': 0}
    for row in rows:
        rs=int(row['rel_stack']); aq=int(row['abs_quality']); ro=int(row['roman_chars'])
        comparison['rel_stack_shorter' if rs<aq else 'equal' if rs==aq else 'abs_quality_shorter']+=1
        roman['rel_stack_shorter' if rs<ro else 'equal' if rs==ro else 'roman_shorter']+=1
    assert comparison == {'rel_stack_shorter':104,'equal':44,'abs_quality_shorter':20}
    assert roman == {'rel_stack_shorter':84,'equal':60,'roman_shorter':24}
    return {
        'corpus': 'All 7 diatonic roots * 2 standard stack sizes * 12 collection rotations; 168 cases',
        'information': 'Declared collection + root + standard diatonic stack size; counts symbols, not exact voicing or construction intent beyond this subset',
        'totals':totals,
        'factorial':{'combined_savings':totals['abs_quality']-totals['rel_stack'],
                     'root_frame_component':totals['abs_quality']-totals['rel_quality'],
                     'construction_component':totals['abs_quality']-totals['abs_stack'],
                     'zero_interaction':True},
        'relative_stack_vs_abs_quality':comparison,
        'relative_stack_vs_roman':roman,
        'chord_pitch_parity_checks':168,
    }


def pentatonic_comparison() -> tuple[dict, list[dict]]:
    rows = []
    cumulative = {name: Counter() for name in ALGORITHMS}
    for k in range(12):
        expected=frozenset((k + off)%12 for off in P5)
        for name,algo in ALGORITHMS.items():
            notes, counts = algo(k)
            if notes != expected:
                raise AssertionError(f'Algorithm pitch set mismatch {name}, {k}: {notes} vs {expected}')
            d = asdict(counts)
            cumulative[name].update(d)
            rows.append({'origin_C0':k,'algorithm':name,'pitch_set':','.join(map(str,sorted(notes))),**d})
    details={name:dict(counter) for name,counter in cumulative.items()}
    return {'task':'Produce unordered 5-element pitch-class set for each of 12 C=0 origins',
            'all_methods_equal_sound_content':True,
            'origins':12,
            'operations_sum_across_origins':details,
            'important_semantic_limit':'P5 degree labels and author-declared construction not provided by the bitmask alone; costs have different units'}, rows


def ordinal_comparison(n:int=32) -> dict:
    """n inclusive-ordinal labels on an ascending chain; matching task output = ordinal."""
    assert n>=1
    return {'segments':n,
            'literal_ordinal':{'additions':n-1,'per_join_endpoint_subtractions':n-1,'boundary_conversions':0},
            'optimized_conventional_signed_internal':{'additions':n-1,'per_join_endpoint_subtractions':0,
                                                       'input_ordinal_to_signed_conversions':n,'final_signed_to_ordinal_conversion':1},
            'direct_signed_internal':{'additions':n-1,'per_join_endpoint_subtractions':0,
                                     'input_ordinal_to_signed_conversions':0,'final_signed_to_ordinal_conversion':1},
            'qualification':'Different source encodings; no universal time or cognitive cost implied.'}


def materialized_transposition(event_count:int=24,number_of_keys:int=12) -> dict:
    assert event_count>0 and number_of_keys>0
    n=event_count*(number_of_keys-1)
    return {'source_events':event_count,'including_original_keys':number_of_keys,
            'materialized_absolute_new_event_labels':n,
            'collection_relative_new_event_labels':0,
            'conventional_Roman_or_relative_quality_new_event_labels':0,
            'deferred_absolute_plus_transposition_metadata_new_event_labels':0,
            'all_renderers_event_outputs':event_count*number_of_keys,
            'qualification':'Counts rewritten source labels in the named materialization workflow, not sound-generation arithmetic or human recognition time.'}


def absolute_label_codepoints() -> dict:
    clock=list(range(1,13))
    english=('A','A#','B','C','C#','D','D#','E','F','F#','G','G#')
    assert pivot_clock(4)==10 and pivot_clock(10)==4
    return {'labels':'12 exact pitch classes (enharmonic spellings intentionally discarded)',
            'one_based_clock_characters':sum(len(str(x)) for x in clock),
            'canonical_sharp_letter_characters':sum(len(x) for x in english),
            'per_label':[{'clock':n,'sharp_name':text,'clock_len':len(str(n)),
                          'sharp_name_len':len(text)} for n,text in zip(clock,english)],
            'qualification':'Number strings do not retain diatonic/enharmonic spelling; equal-information requirement is only pitch-class identity.'}


def run() -> tuple[dict,list[dict]]:
    pent,rows=pentatonic_comparison()
    summary={
        'version':'v0.4 task-based efficiency study',
        'prior_formal_build':{'github_run_id':48042248652,'commit':'fe0c00e',
            'lean_job':'success (user screenshot)','python_job':'success (user screenshot)',
            'scope':'Lean modules in v0.3.1; not a proof of v0.4 comparative efficiency'},
        'chord_label_lengths':chord_length_census(),
        'pentatonic_12_origin_workflows':pent,
        'ordinal_32_segment_chain':ordinal_comparison(),
        'transposition_materialized_24_events_12_keys':materialized_transposition(),
        'numeric_vs_letter_absolute_labels':absolute_label_codepoints(),
        'general_caution':'Cost categories are not directly commensurate. No learning or time advantage is inferred.'}
    return summary,rows


def write_results() -> dict:
    summary,rows=run()
    out=BASE/'results'
    out.mkdir(exist_ok=True)
    (out/'efficiency_v0_4.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    with (out/'pentatonic_operations_by_origin.csv').open('w',newline='',encoding='utf-8') as fp:
        writer=csv.DictWriter(fp,fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)
    return summary


if __name__=='__main__':
    s=write_results()
    c=s['chord_label_lengths']['totals']
    print('PASS: 168 independently reconstructed diatonic chord cases')
    print('PASS: 12 origins * 4 pentatonic procedures = 48 equal pitch-class sets')
    print('Chord chars AQ / RQ / AS / RS / Roman:',*[c[k] for k in ('abs_quality','rel_quality','abs_stack','rel_stack','roman_chars')])
    print('PASS: 32-segment ordinal task, 24-event * 12-key transposition task, 12 pitch-class label lengths')
    print('Wrote results/efficiency_v0_4.json and results/pentatonic_operations_by_origin.csv')
