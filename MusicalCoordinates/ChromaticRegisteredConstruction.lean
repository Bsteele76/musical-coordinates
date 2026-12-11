import MusicalCoordinates.MinimumChordEncoding
import Mathlib

/-! # v0.37 — Lifted continental coordinates and registered voices

This module extends the verified cyclic model without changing it. An integer
continental address is lifted to an integer semitone line. Chromatic alteration
and octave adjustment remain separate from the address. The pitch line is not
clipped to MIDI range. The surface grammar and finite optimizer are Python
experiments; the abstract local-choice theorem does not certify the parser or
optimality among arbitrary histories or enharmonically equivalent voices.
-/

open scoped BigOperators
namespace MusicalCoordinates
namespace V37

/-- Collection-relative semitone offset for the seven permanent locations. -/
def continentalSemitones (p : Int) : Int :=
  if p = 0 then 0 else if p = 1 then 2 else if p = 2 then 4 else
  if p = 3 then 5 else if p = 4 then 7 else if p = 5 then 9 else 11

/-- Euclidean quotient keeps negative distances in the correct register. -/
def lift (n : Int) : Int :=
  12 * (n / 7) + continentalSemitones (n % 7)

theorem lift_next_cycle (n : Int) : lift (n + 7) = lift n + 12 := by
  have hq : (n + 7) / 7 = n / 7 + 1 := by omega
  have hr : (n + 7) % 7 = n % 7 := by omega
  unfold lift
  rw [hq, hr]
  ring

theorem lift_previous_cycle (n : Int) : lift (n - 7) = lift n - 12 := by
  have h := lift_next_cycle (n - 7)
  have harg : n - 7 + 7 = n := by omega
  rw [harg] at h
  omega

/-- root is a fixed continental coordinate; anchor is the unwrapped Do pitch. -/
def naturalPitch (anchor root : Int) (direction : V34.Direction) (d : Int) : Int :=
  match direction with
  | .clockwise => anchor + lift (root + d)
  | .counterclockwise => anchor + lift (root - d)

theorem clockwise_compound (anchor root d : Int) :
    naturalPitch anchor root .clockwise (d + 7) =
      naturalPitch anchor root .clockwise d + 12 := by
  simp only [naturalPitch]
  rw [← add_assoc root d 7, lift_next_cycle]
  ring

theorem counterclockwise_compound (anchor root d : Int) :
    naturalPitch anchor root .counterclockwise (d + 7) =
      naturalPitch anchor root .counterclockwise d - 12 := by
  simp only [naturalPitch]
  have h : root - (d + 7) = root - d - 7 := by omega
  rw [h, lift_previous_cycle]
  ring

structure Voice where
  distance : Nat
  chromatic : Int
  octave : Int
  deriving DecidableEq

def sound (anchor root : Int) (dir : V34.Direction) (v : Voice) : Int :=
  naturalPitch anchor root dir (v.distance : Int) + v.chromatic + 12 * v.octave

def shift (v : Voice) (chromatic octaves : Int) : Voice :=
  { v with chromatic := v.chromatic + chromatic, octave := v.octave + octaves }

theorem shift_retains_address (v : Voice) (c q : Int) :
    (shift v c q).distance = v.distance := rfl

theorem shift_sound (anchor root : Int) (dir : V34.Direction) (v : Voice) (c q : Int) :
    sound anchor root dir (shift v c q) = sound anchor root dir v + c + 12 * q := by
  simp only [sound, shift]
  ring

theorem octave_keeps_pitch_class (anchor root : Int) (dir : V34.Direction) (v : Voice) (q : Int) :
    sound anchor root dir (shift v 0 q) % 12 = sound anchor root dir v % 12 := by
  rw [shift_sound]
  omega

theorem octave_changes_registered_pitch (anchor root : Int) (dir : V34.Direction)
    (v : Voice) (q : Int) (hq : q ≠ 0) :
    sound anchor root dir (shift v 0 q) ≠ sound anchor root dir v := by
  rw [shift_sound]
  omega

theorem transpose_sound (anchor root delta : Int) (dir : V34.Direction) (v : Voice) :
    sound (anchor + delta) root dir v = sound anchor root dir v + delta := by
  cases dir <;> simp only [sound, naturalPitch] <;> ring

/-- Replace one occurrence by list index; out-of-range means no change.
The Python surface validator rejects out-of-range selectors before execution. -/
def replaceAt : List Voice → Nat → Voice → List Voice
  | [], _, _ => []
  | _ :: rest, 0, v => v :: rest
  | head :: rest, n + 1, v => head :: replaceAt rest n v

theorem replacement_length (voices : List Voice) (n : Nat) (v : Voice) :
    (replaceAt voices n v).length = voices.length := by
  induction voices generalizing n with
  | nil => rfl
  | cons head rest ih =>
      cases n with
      | zero => rfl
      | succ k => simp [replaceAt, ih]

def duplicate (voices : List Voice) (v : Voice) : List Voice := voices ++ [v]

theorem duplication_length (voices : List Voice) (v : Voice) :
    (duplicate voices v).length = voices.length + 1 := by
  simp [duplicate]

theorem duplication_retains_prefix (voices : List Voice) (v : Voice) :
    duplicate voices v = voices ++ [v] := rfl

/-- The five oceans are the complement of the seven continental pitch classes. -/
def isContinental (p : Int) : Bool :=
  ([0, 2, 4, 5, 7, 9, 11] : List Int).contains (p % 12)

example : ([1, 3, 6, 8, 10] : List Int).all (fun p => !isContinental p) = true := by decide
example : ([0, 2, 4, 5, 7, 9, 11] : List Int).all isContinental = true := by decide
-- Sol stack from Do anchored at MIDI 48: compound distance 10 is C5, not C4.
example : naturalPitch 48 4 .clockwise 10 = 72 := by decide
example : naturalPitch 48 4 .clockwise 3 = 60 := by decide
example : naturalPitch 48 4 .counterclockwise 6 = 45 := by decide
-- La triad: shifting Do by a semitone gives the ocean C sharp.
example : sound 48 5 .clockwise ⟨2, 1, 0⟩ = 61 := by decide

/-- Exact local-choice lower bound for a restricted separable normal form:
when each address has two permitted alternatives (direct modification or
remove/re-add), minimizing each independently minimizes their sum.
Forced choices can be represented by two equal costs. -/
def chooseCost (a b : Nat) (second : Bool) : Nat := if second then b else a

theorem local_lower (a b : Nat) (second : Bool) : min a b ≤ chooseCost a b second := by
  cases second with
  | false => exact min_le_left a b
  | true => exact min_le_right a b

theorem local_attains (a b : Nat) :
    chooseCost a b (if a ≤ b then false else true) = min a b := by
  by_cases h : a ≤ b
  · simp [chooseCost, h, min_eq_left h]
  · have h' : b ≤ a := le_of_not_ge h
    simp [chooseCost, h, min_eq_right h']

theorem separable_lower {I : Type} (addresses : Finset I) (a b : I → Nat)
    (choice : I → Bool) :
    (∑ i ∈ addresses, min (a i) (b i)) ≤
      ∑ i ∈ addresses, chooseCost (a i) (b i) (choice i) := by
  exact Finset.sum_le_sum (fun i _ => local_lower (a i) (b i) (choice i))

theorem separable_attained {I : Type} (addresses : Finset I) (a b : I → Nat) :
    ∃ choice : I → Bool,
      (∑ i ∈ addresses, chooseCost (a i) (b i) (choice i)) =
        ∑ i ∈ addresses, min (a i) (b i) := by
  refine ⟨fun i => if a i ≤ b i then false else true, ?_⟩
  apply Finset.sum_congr rfl
  intro i _
  exact local_attains (a i) (b i)

end V37
end MusicalCoordinates
