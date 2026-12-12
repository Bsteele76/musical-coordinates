import Mathlib

/-! # v0.39 — Stage I-A: single-plane distance algebra
No absolute pitch, key, collection clock, or reference-frame conversion occurs.
A direction-tagged inclusive count is represented by a signed integer:
positive magnitude for forward or zero, negative magnitude for backward.
Zero movement has canonical label +1; 0 and -1 are invalid labels.

The cost comparison concerns direct label arithmetic with an explicit unit
correction, not arbitrary optimized implementations or human processing time.
Cost model: count binary addition and unit correction separately.
-/
namespace MusicalCoordinates
namespace V39

/-- The registered displacement line is unbounded in both directions. -/
def encodeOrdinal (d : Int) : Int := if d < 0 then d - 1 else d + 1

def decodeOrdinal (o : Int) : Int := if o < 0 then o + 1 else o - 1

def validOrdinal (o : Int) : Prop := o ≠ 0 ∧ o ≠ -1

theorem decode_encode (d : Int) : decodeOrdinal (encodeOrdinal d) = d := by
  unfold encodeOrdinal decodeOrdinal
  split_ifs <;> omega

theorem encode_valid (d : Int) : validOrdinal (encodeOrdinal d) := by
  unfold validOrdinal encodeOrdinal
  split_ifs <;> omega

theorem encode_decode (o : Int) (h : validOrdinal o) :
    encodeOrdinal (decodeOrdinal o) = o := by
  rcases h with ⟨h0, hm⟩
  unfold encodeOrdinal decodeOrdinal
  split_ifs <;> omega

theorem ordinal_injective : Function.Injective encodeOrdinal := by
  intro a b h
  have hd := congrArg decodeOrdinal h
  simpa only [decode_encode] using hd

/-- Compose two inclusive labels, preserving their exact signed displacement. -/
def composeOrdinal (a b : Int) : Int :=
  encodeOrdinal (decodeOrdinal a + decodeOrdinal b)

theorem compose_correct (a b : Int) :
    composeOrdinal (encodeOrdinal a) (encodeOrdinal b) = encodeOrdinal (a + b) := by
  simp only [composeOrdinal, decode_encode]

/-- For EVERY signed pair, raw label addition is not the composed label.
This is an algebraic statement, not a machine-instruction lower bound. -/
theorem raw_sum_ne (a b : Int) :
    encodeOrdinal a + encodeOrdinal b ≠ encodeOrdinal (a + b) := by
  unfold encodeOrdinal
  split_ifs <;> omega

/-- A single signed unit correction is sufficient for every pair, including
mixed direction, exact cancellation, and zero. -/
theorem unit_correction_suffices (a b : Int) :
    encodeOrdinal (a + b) = encodeOrdinal a + encodeOrdinal b + 1 ∨
    encodeOrdinal (a + b) = encodeOrdinal a + encodeOrdinal b - 1 := by
  unfold encodeOrdinal
  split_ifs <;> omega

theorem compose_associative (a b c : Int) :
    composeOrdinal (composeOrdinal a b) c = composeOrdinal a (composeOrdinal b c) := by
  simp only [composeOrdinal, decode_encode, add_assoc]

theorem ordinal_identity (a : Int) (ha : validOrdinal a) :
    composeOrdinal a 1 = a := by
  have hz : decodeOrdinal 1 = 0 := by decide
  rw [composeOrdinal, hz, add_zero, encode_decode a ha]

theorem ordinal_cancellation (d : Int) :
    composeOrdinal (encodeOrdinal d) (encodeOrdinal (-d)) = 1 := by
  rw [compose_correct]
  simp [encodeOrdinal]

/-- Direct composition on the external labels, without decoding either operand.
The sum is taken once; sign tests select the unit correction. -/
def directCompose (a b : Int) : Int :=
  let raw := a + b
  if 0 < a ∧ 0 < b then raw - 1
  else if a < 0 ∧ b < 0 then raw + 1
  else if raw < 0 then raw - 1 else raw + 1

theorem direct_compose_correct (a b : Int) :
    directCompose (encodeOrdinal a) (encodeOrdinal b) = encodeOrdinal (a + b) := by
  simp only [directCompose, encodeOrdinal]
  split_ifs <;> omega

/-- Two valid labels can be merged by the direct implementation. -/
theorem direct_matches_compose (a b : Int) (ha : validOrdinal a)
    (hb : validOrdinal b) : directCompose a b = composeOrdinal a b := by
  have h := direct_compose_correct (decodeOrdinal a) (decodeOrdinal b)
  rw [encode_decode a ha, encode_decode b hb] at h
  exact h

/-- One starting displacement and a list of further moves. No reset at an
 octave boundary; all arithmetic takes place on the integer line. -/
def signedRun : Int → List Int → Int
  | s, [] => s
  | s, d :: ds => signedRun (s + d) ds

def ordinalRun : Int → List Int → Int
  | s, [] => s
  | s, d :: ds => ordinalRun (composeOrdinal s d) ds

theorem run_equivalence (s : Int) (ds : List Int) :
    ordinalRun (encodeOrdinal s) (ds.map encodeOrdinal) =
      encodeOrdinal (signedRun s ds) := by
  induction ds generalizing s with
  | nil => rfl
  | cons d ds ih =>
    simp only [List.map_cons, ordinalRun, signedRun, compose_correct]
    exact ih (s + d)

theorem signed_run_sum (s : Int) (ds : List Int) :
    signedRun s ds = s + ds.sum := by
  induction ds generalizing s with
  | nil => simp [signedRun]
  | cons d ds ih =>
    simp only [signedRun, List.sum_cons, ih, add_assoc]

/-- Executable direct-label fold; prove agreement with the semantic fold. -/
def directRun : Int → List Int → Int
  | s, [] => s
  | s, d :: ds => directRun (directCompose s d) ds

theorem direct_run_equivalence (s : Int) (ds : List Int) :
    directRun (encodeOrdinal s) (ds.map encodeOrdinal) =
      encodeOrdinal (signedRun s ds) := by
  induction ds generalizing s with
  | nil => rfl
  | cons d ds ih =>
    simp only [List.map_cons, directRun, signedRun, direct_compose_correct]
    exact ih (s + d)

/-- Independent mathematical periodicity checks: 7 continental steps or
12 chromatic steps advance a cycle without changing the within-cycle point.
Here the integers are local coordinates, not absolute pitches. -/
theorem continental_cycle (p : Int) : (p + 7) % 7 = p % 7 := by omega

theorem chromatic_cycle (p : Int) : (p + 12) % 12 = p % 12 := by omega

theorem continental_register (p : Int) : (p + 7) / 7 = p / 7 + 1 := by omega

theorem chromatic_register (p : Int) : (p - 12) / 12 = p / 12 - 1 := by omega

/-- Trace accounting for a *direct pairwise external-label* implementation.
Every merge uses one binary sum. The ordinal implementation applies one
additional signed-unit correction, whose direction may require selection.
Selection is deliberately not charged here. The first move is already encoded.
A cached signed implementation is a different control, not subject to this cost.
-/
def signedMergeCost (remaining : Nat) : Nat := remaining

def directOrdinalMergeCost (remaining : Nat) : Nat := remaining + remaining

theorem direct_merge_overhead (n : Nat) :
    directOrdinalMergeCost n = signedMergeCost n + n := rfl

theorem direct_merge_strict (n : Nat) (h : 0 < n) :
    signedMergeCost n < directOrdinalMergeCost n := by
  unfold signedMergeCost directOrdinalMergeCost
  omega

/-- If a procedure accepts either representation, decoding once per input
and encoding only the required result is a legitimate optimization. This
establishes semantic equivalence without asserting a universal cost ranking. -/
theorem normalize_once_equivalent (s : Int) (ds : List Int) :
    ordinalRun (encodeOrdinal s) (ds.map encodeOrdinal) =
      encodeOrdinal (s + ds.sum) := by
  rw [run_equivalence, signed_run_sum]

end V39
end MusicalCoordinates
