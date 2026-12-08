import Mathlib

/-!
# Finite 168-chord census certified inside Lean (v0.5)

Automatically generated from `benchmark/v5_factorial_all_168_chords.csv`.
The source is 12 collection origins × 7 diatonic roots × 2 stack sizes.
The theorems check exact arithmetic on these declared length figures,
not human readability, octave-register completeness, or musical intent.
-/

namespace MusicalCoordinates

structure ChordLengthRow where
  absQuality : Nat
  relQuality : Nat
  absStack : Nat
  relStack : Nat
  roman : Nat
  deriving Repr, DecidableEq

def chordLengthRows : List ChordLengthRow := [
  ⟨1, 1, 2, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨2, 2, 2, 2, 3⟩,
  ⟨1, 1, 2, 2, 2⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨4, 4, 2, 2, 4⟩,
  ⟨5, 5, 2, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨3, 3, 2, 2, 4⟩,
  ⟨5, 5, 2, 2, 3⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨5, 5, 2, 2, 5⟩,
  ⟨2, 1, 3, 2, 1⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨2, 2, 2, 2, 3⟩,
  ⟨2, 1, 3, 2, 2⟩,
  ⟨2, 1, 3, 2, 1⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨4, 4, 2, 2, 4⟩,
  ⟨6, 5, 3, 2, 2⟩,
  ⟨4, 3, 3, 2, 3⟩,
  ⟨3, 3, 2, 2, 4⟩,
  ⟨6, 5, 3, 2, 3⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨4, 3, 3, 2, 3⟩,
  ⟨5, 5, 2, 2, 5⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨3, 2, 3, 2, 3⟩,
  ⟨1, 1, 2, 2, 2⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨5, 4, 3, 2, 4⟩,
  ⟨5, 5, 2, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨4, 3, 3, 2, 4⟩,
  ⟨5, 5, 2, 2, 3⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨6, 5, 3, 2, 5⟩,
  ⟨2, 1, 3, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨2, 2, 2, 2, 3⟩,
  ⟨2, 1, 3, 2, 2⟩,
  ⟨2, 1, 3, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨4, 4, 2, 2, 4⟩,
  ⟨6, 5, 3, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨3, 3, 2, 2, 4⟩,
  ⟨6, 5, 3, 2, 3⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨5, 5, 2, 2, 5⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨3, 2, 3, 2, 3⟩,
  ⟨1, 1, 2, 2, 2⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨5, 4, 3, 2, 4⟩,
  ⟨5, 5, 2, 2, 2⟩,
  ⟨4, 3, 3, 2, 3⟩,
  ⟨4, 3, 3, 2, 4⟩,
  ⟨5, 5, 2, 2, 3⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨4, 3, 3, 2, 3⟩,
  ⟨6, 5, 3, 2, 5⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨2, 2, 2, 2, 3⟩,
  ⟨2, 1, 3, 2, 2⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨4, 4, 2, 2, 4⟩,
  ⟨5, 5, 2, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨3, 3, 2, 2, 4⟩,
  ⟨6, 5, 3, 2, 3⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨5, 5, 2, 2, 5⟩,
  ⟨2, 1, 3, 2, 1⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨3, 2, 3, 2, 3⟩,
  ⟨2, 1, 3, 2, 2⟩,
  ⟨2, 1, 3, 2, 1⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨4, 4, 2, 2, 4⟩,
  ⟨6, 5, 3, 2, 2⟩,
  ⟨4, 3, 3, 2, 3⟩,
  ⟨4, 3, 3, 2, 4⟩,
  ⟨6, 5, 3, 2, 3⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨4, 3, 3, 2, 3⟩,
  ⟨5, 5, 2, 2, 5⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨2, 2, 2, 2, 3⟩,
  ⟨1, 1, 2, 2, 2⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨5, 4, 3, 2, 4⟩,
  ⟨5, 5, 2, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨3, 3, 2, 2, 4⟩,
  ⟨5, 5, 2, 2, 3⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨6, 5, 3, 2, 5⟩,
  ⟨2, 1, 3, 2, 1⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨2, 2, 2, 2, 3⟩,
  ⟨2, 1, 3, 2, 2⟩,
  ⟨2, 1, 3, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨4, 4, 2, 2, 4⟩,
  ⟨6, 5, 3, 2, 2⟩,
  ⟨4, 3, 3, 2, 3⟩,
  ⟨3, 3, 2, 2, 4⟩,
  ⟨6, 5, 3, 2, 3⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨5, 5, 2, 2, 5⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨3, 2, 3, 2, 3⟩,
  ⟨1, 1, 2, 2, 2⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨5, 4, 3, 2, 4⟩,
  ⟨5, 5, 2, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨4, 3, 3, 2, 4⟩,
  ⟨5, 5, 2, 2, 3⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨4, 3, 3, 2, 3⟩,
  ⟨6, 5, 3, 2, 5⟩,
  ⟨2, 1, 3, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨2, 2, 2, 2, 3⟩,
  ⟨2, 1, 3, 2, 2⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨4, 4, 2, 2, 4⟩,
  ⟨6, 5, 3, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨3, 3, 2, 2, 4⟩,
  ⟨6, 5, 3, 2, 3⟩,
  ⟨2, 2, 2, 2, 2⟩,
  ⟨3, 3, 2, 2, 3⟩,
  ⟨5, 5, 2, 2, 5⟩,
  ⟨1, 1, 2, 2, 1⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨3, 2, 3, 2, 3⟩,
  ⟨1, 1, 2, 2, 2⟩,
  ⟨2, 1, 3, 2, 1⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨5, 4, 3, 2, 4⟩,
  ⟨5, 5, 2, 2, 2⟩,
  ⟨4, 3, 3, 2, 3⟩,
  ⟨4, 3, 3, 2, 4⟩,
  ⟨5, 5, 2, 2, 3⟩,
  ⟨3, 2, 3, 2, 2⟩,
  ⟨4, 3, 3, 2, 3⟩,
  ⟨6, 5, 3, 2, 5⟩
]

set_option maxRecDepth 6000
set_option maxHeartbeats 4000000

def chordAbsQualityTotal : Nat :=
  (chordLengthRows.map (fun row => row.absQuality)).sum
def chordRelQualityTotal : Nat :=
  (chordLengthRows.map (fun row => row.relQuality)).sum
def chordAbsStackTotal : Nat :=
  (chordLengthRows.map (fun row => row.absStack)).sum
def chordRelStackTotal : Nat :=
  (chordLengthRows.map (fun row => row.relStack)).sum
def chordRomanTotal : Nat :=
  (chordLengthRows.map (fun row => row.roman)).sum

/-- Every root/stack/collection case in the declared corpus occurs once. -/
theorem census_case_count : chordLengthRows.length = 168 := by
  decide

/-- CSV numbers for the five encodings produce the recorded totals. -/
theorem census_exact_totals :
    chordAbsQualityTotal = 540 ∧
    chordRelQualityTotal = 468 ∧
    chordAbsStackTotal = 408 ∧
    chordRelStackTotal = 336 ∧
    chordRomanTotal = 444 := by
  decide

/-- In these row lengths, concatenated root and suffix have no factorial interaction. -/
theorem census_zero_interaction :
    chordLengthRows.all (fun row =>
      decide (row.absQuality + row.relStack = row.relQuality + row.absStack)) = true := by
  decide

/-- The proposed relative-stack encoding is shorter on 104/168 cases. -/
theorem census_relative_stack_shorter_count :
    (chordLengthRows.filter (fun row =>
      decide (row.relStack < row.absQuality))).length = 104 := by
  decide

/-- The proposed relative-stack encoding is longer on 20/168 cases. -/
theorem census_absolute_quality_shorter_count :
    (chordLengthRows.filter (fun row =>
      decide (row.relStack > row.absQuality))).length = 20 := by
  decide

/-- The specific corpus has a 204-character delta (540 - 336). -/
theorem census_total_savings :
    chordAbsQualityTotal - chordRelStackTotal = 204 := by
  decide

end MusicalCoordinates
