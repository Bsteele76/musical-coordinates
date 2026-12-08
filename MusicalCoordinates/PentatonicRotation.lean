import Mathlib

/-!
# Six-tick reference pivot (P2, S7 to P5)

These are finite propositions in ZMod 12.  We deliberately use `decide`,
not `native_decide`: the reduced proof is checked by Lean's kernel once built.
-/

namespace MusicalCoordinates

abbrev PitchClass := ZMod 12

/-- Major diatonic parent pitch-class set at the C-relative origin. -/
def solfaSeven : Finset PitchClass := {0, 2, 4, 5, 7, 9, 11}

/-- Its five chromatic oceans. -/
def solfaOceans : Finset PitchClass := Finset.univ \ solfaSeven

/-- Major pentatonic set, with point 1 at the original Ionian reference. -/
def pentatonicFive : Finset PitchClass := {0, 2, 4, 7, 9}

/-- Translate pitch classes without changing their underlying set cardinality. -/
def rotateSet (t : PitchClass) (s : Finset PitchClass) : Finset PitchClass :=
  s.image (fun p => p + t)

set_option maxRecDepth 6000
set_option maxHeartbeats 2000000

/-- Exactly the five ocean positions, rotated six semitones, are P5. -/
theorem oceans_halfturn_pentatonic :
    rotateSet 6 solfaOceans = pentatonicFive := by
  decide

/-- This particular equality occurs at no other chromatic rotation. -/
theorem oceans_halfturn_unique :
    ∀ t : PitchClass,
      (rotateSet t solfaOceans = pentatonicFive ↔ t = 6) := by
  decide

/-- The pentatonic/ocean identity holds for each of twelve collection origins. -/
theorem oceans_halfturn_all_origins :
    ∀ k : PitchClass,
      rotateSet (k + 6) solfaOceans = rotateSet k pentatonicFive := by
  decide

/-- A six-tick pivot is an involution on the twelve-position clock. -/
theorem halfturn_twice_returns :
    ∀ k : PitchClass, k + 6 + 6 = k := by
  decide

/-- Changing the absolute origin and sounding pitch together keeps the
    chromatic relative coordinate fixed. -/
theorem relative_coordinate_transpose (p k t : PitchClass) :
    (p + t) - (k + t) = p - k := by
  ring

end MusicalCoordinates
