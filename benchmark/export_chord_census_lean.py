"""Generate a Lean finite-census certificate from the frozen v0.4 168-row CSV.

The resulting Lean file certifies *arithmetic on supplied CSV values*. It does
not by itself certify that those values preserve every musical interpretation.
The source CSV remains the human-auditable evidence for the chosen grammar.
"""
from __future__ import annotations
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "benchmark" / "v5_factorial_all_168_chords.csv"
OUT = ROOT / "MusicalCoordinates" / "ChordCensus.lean"
FIELDS = ("abs_quality", "rel_quality", "abs_stack", "rel_stack", "roman_chars")
EXPECTED_TOTALS = (540, 468, 408, 336, 444)


def generate(csv_path: Path = CSV) -> str:
    with csv_path.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    assert len(rows) == 168, f"expected 168 cases, found {len(rows)}"
    triples = [(r["clock"], r["root"], r["jumps"]) for r in rows]
    assert len(set(triples)) == 168, "duplicate combination(s)"
    vals = [tuple(int(r[f]) for f in FIELDS) for r in rows]
    assert tuple(map(sum, zip(*vals))) == EXPECTED_TOTALS
    assert all(a + s == r + b for a, r, b, s, _ in vals)
    lines = [
        'import Mathlib',
        '',
        '/-!',
        '# Finite 168-chord census certified inside Lean (v0.5)',
        '',
        'Automatically generated from `benchmark/v5_factorial_all_168_chords.csv`.',
        'The source is 12 collection origins × 7 diatonic roots × 2 stack sizes.',
        'The theorems check exact arithmetic on these declared length figures,',
        'not human readability, octave-register completeness, or musical intent.',
        '-/',
        '',
        'namespace MusicalCoordinates',
        '',
        'structure ChordLengthRow where',
        '  absQuality : Nat',
        '  relQuality : Nat',
        '  absStack : Nat',
        '  relStack : Nat',
        '  roman : Nat',
        '  deriving Repr, DecidableEq',
        '',
        'def chordLengthRows : List ChordLengthRow := [',
    ]
    for i, v in enumerate(vals):
        suffix = ',' if i < len(vals)-1 else ''
        lines.append('  ⟨' + ', '.join(map(str, v)) + '⟩' + suffix)
    lines.extend([
        ']',
        '',
        'set_option maxRecDepth 6000',
        'set_option maxHeartbeats 4000000',
        '',
        'def chordAbsQualityTotal : Nat :=',
        '  (chordLengthRows.map (fun row => row.absQuality)).sum',
        'def chordRelQualityTotal : Nat :=',
        '  (chordLengthRows.map (fun row => row.relQuality)).sum',
        'def chordAbsStackTotal : Nat :=',
        '  (chordLengthRows.map (fun row => row.absStack)).sum',
        'def chordRelStackTotal : Nat :=',
        '  (chordLengthRows.map (fun row => row.relStack)).sum',
        'def chordRomanTotal : Nat :=',
        '  (chordLengthRows.map (fun row => row.roman)).sum',
        '',
        '/-- Every root/stack/collection case in the declared corpus occurs once. -/',
        'theorem census_case_count : chordLengthRows.length = 168 := by',
        '  decide',
        '',
        '/-- CSV numbers for the five encodings produce the recorded totals. -/',
        'theorem census_exact_totals :',
        '    chordAbsQualityTotal = 540 ∧',
        '    chordRelQualityTotal = 468 ∧',
        '    chordAbsStackTotal = 408 ∧',
        '    chordRelStackTotal = 336 ∧',
        '    chordRomanTotal = 444 := by',
        '  decide',
        '',
        '/-- In these row lengths, concatenated root and suffix have no factorial interaction. -/',
        'theorem census_zero_interaction :',
        '    chordLengthRows.all (fun row =>',
        '      decide (row.absQuality + row.relStack = row.relQuality + row.absStack)) = true := by',
        '  decide',
        '',
        '/-- The proposed relative-stack encoding is shorter on 104/168 cases. -/',
        'theorem census_relative_stack_shorter_count :',
        '    (chordLengthRows.filter (fun row =>',
        '      decide (row.relStack < row.absQuality))).length = 104 := by',
        '  decide',
        '',
        '/-- The proposed relative-stack encoding is longer on 20/168 cases. -/',
        'theorem census_absolute_quality_shorter_count :',
        '    (chordLengthRows.filter (fun row =>',
        '      decide (row.relStack > row.absQuality))).length = 20 := by',
        '  decide',
        '',
        '/-- The specific corpus has a 204-character delta (540 - 336). -/',
        'theorem census_total_savings :',
        '    chordAbsQualityTotal - chordRelStackTotal = 204 := by',
        '  decide',
        '',
        'end MusicalCoordinates',
        '',
    ])
    return '\n'.join(lines)


if __name__ == '__main__':
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(generate(), encoding='utf-8')
    print(f'Wrote {OUT} from {CSV}')
