import Mathlib

/-! # v0.42 — Stage II-A: reference-frame locality
Both architectures use signed integer coordinates. An anchor relates the
registered planet to the registered star plane. This module studies a fixed
anchor within a block; it does not assume all musical tasks are contextual.
The two interpreters count explicit frame conversions, not CPU time.
-/
namespace MusicalCoordinates
namespace V42

def toStar (anchor planet : Int) : Int := anchor + planet

def toPlanet (anchor star : Int) : Int := star - anchor

theorem planet_roundtrip (a p : Int) : toPlanet a (toStar a p) = p := by
  unfold toPlanet toStar
  omega

theorem star_roundtrip (a s : Int) : toStar a (toPlanet a s) = s := by
  unfold toPlanet toStar
  omega

theorem star_injective (a : Int) : Function.Injective (toStar a) := by
  intro p q h
  unfold toStar at h
  omega

theorem planet_injective (a : Int) : Function.Injective (toPlanet a) := by
  intro p q h
  unfold toPlanet at h
  omega

theorem signed_distance_preserved (a p q : Int) :
    toStar a q - toStar a p = q - p := by
  unfold toStar
  omega

theorem registered_octave (a p : Int) :
    toStar a (p + 12) = toStar a p + 12 := by
  unfold toStar
  omega

theorem pitch_class_rotation (a p : Int) :
    toStar a p % 12 = (a % 12 + p % 12) % 12 := by
  unfold toStar
  exact Int.add_emod a p 12

/-- Reframing holds the sounding pitch fixed; transposition holds the planet
address fixed. These are distinct operations, even when both alter the anchor. -/
def reframe (a b p : Int) : Int := toPlanet b (toStar a p)

theorem reframe_preserves_star (a b p : Int) :
    toStar b (reframe a b p) = toStar a p := by
  unfold reframe
  exact star_roundtrip b (toStar a p)

theorem transpose_changes_star (a b p : Int) :
    toStar b p - toStar a p = b - a := by
  unfold toStar
  omega

theorem reframe_composes (a b c p : Int) :
    reframe b c (reframe a b p) = reframe a c p := by
  simp only [reframe, star_roundtrip]

/-- Any sequence of local operations, not just translations. -/
def runLocal : List (Int → Int) → Int → Int
  | [], p => p
  | f :: fs, p => runLocal fs (f p)

/-- Opposite-frame state is materialized after every local operation. -/
def runCoupled (a : Int) : List (Int → Int) → Int → Int
  | [], s => s
  | f :: fs, s => runCoupled a fs (toStar a (f (toPlanet a s)))

/-- The entire arbitrary-length computation can stay local until its output. -/
theorem coupled_equals_retained (a : Int) (fs : List (Int → Int)) (s : Int) :
    runCoupled a fs s = toStar a (runLocal fs (toPlanet a s)) := by
  induction fs generalizing s with
  | nil => simp [runCoupled, runLocal, star_roundtrip]
  | cons f fs ih =>
    simp only [runCoupled, runLocal, ih, planet_roundtrip]

/-- Translating to the opposite frame and back at each operation is avoidable
in either direction. Negating the anchor exchanges the two frames. -/
theorem reverse_locality (a : Int) (fs : List (Int → Int)) (p : Int) :
    runCoupled (-a) fs p = toPlanet a (runLocal fs (toStar a p)) := by
  rw [coupled_equals_retained]
  have h : toPlanet (-a) p = toStar a p := by
    unfold toPlanet toStar
    omega
  rw [h]
  unfold toStar toPlanet
  omega

/-- An optimized control: translations commute with the change of frame.
No intermediate frame conversion is necessary to add a chromatic displacement. -/
theorem direct_translation (a s d : Int) :
    toStar a (toPlanet a s + d) = s + d := by
  unfold toStar toPlanet
  omega

def coupledCost (n : Nat) : Nat := 2 * n

def retainedCost (n : Nat) : Nat := if n = 0 then 0 else 2

theorem retained_cost_le (n : Nat) : retainedCost n ≤ coupledCost n := by
  unfold retainedCost coupledCost
  split_ifs <;> omega

theorem retained_cost_strict (n : Nat) (h : 1 < n) :
    retainedCost n < coupledCost n := by
  unfold retainedCost coupledCost
  split_ifs <;> omega

theorem retained_savings (n : Nat) :
    coupledCost n - retainedCost n = 2 * (n - 1) := by
  unfold retainedCost coupledCost
  split_ifs <;> omega

/-- Each nonempty block has absolute boundary input/output. K counts blocks,
N operations. The premise K ≤ N follows when all blocks are nonempty. -/
theorem block_savings (N K : Nat) (h : K ≤ N) :
    2 * K + 2 * (N - K) = 2 * N := by omega

/-- If all intermediate opposite-frame outputs are required, the retained
procedure needs one input conversion and one conversion per output. -/
def allOutputsCost (n : Nat) : Nat := if n = 0 then 0 else n + 1

theorem all_outputs_cost_le (n : Nat) : allOutputsCost n ≤ coupledCost n := by
  unfold allOutputsCost coupledCost
  split_ifs <;> omega

theorem all_outputs_savings (n : Nat) :
    coupledCost n - allOutputsCost n = n - 1 := by
  unfold allOutputsCost coupledCost
  split_ifs <;> omega

/-- All intermediate outputs, in the opposite frame, not just the endpoint. -/
def coupledOutputs (a : Int) : List (Int → Int) → Int → List Int
  | [], _ => []
  | f :: fs, s =>
    let t := toStar a (f (toPlanet a s))
    t :: coupledOutputs a fs t

def retainedOutputs (a : Int) : List (Int → Int) → Int → List Int
  | [], _ => []
  | f :: fs, p =>
    let q := f p
    toStar a q :: retainedOutputs a fs q

theorem intermediate_outputs_preserved (a : Int) (fs : List (Int → Int)) (s : Int) :
    coupledOutputs a fs s = retainedOutputs a fs (toPlanet a s) := by
  induction fs generalizing s with
  | nil => rfl
  | cons f fs ih =>
    simp only [coupledOutputs, retainedOutputs, ih, planet_roundtrip]

/-- Count the two explicitly executed conversions at each coupled step. -/
def countedCoupled (a : Int) : List (Int → Int) → Int → Int × Nat
  | [], s => (s, 0)
  | f :: fs, s =>
    let result := countedCoupled a fs (toStar a (f (toPlanet a s)))
    (result.1, result.2 + 2)

theorem counted_coupled_result (a : Int) (fs : List (Int → Int)) (s : Int) :
    (countedCoupled a fs s).1 = runCoupled a fs s := by
  induction fs generalizing s with
  | nil => rfl
  | cons f fs ih => simp only [countedCoupled, runCoupled, ih]

theorem counted_coupled_cost (a : Int) (fs : List (Int → Int)) (s : Int) :
    (countedCoupled a fs s).2 = 2 * fs.length := by
  induction fs generalizing s with
  | nil => rfl
  | cons f fs ih =>
    simp only [countedCoupled, ih, List.length_cons]
    omega

end V42
end MusicalCoordinates
