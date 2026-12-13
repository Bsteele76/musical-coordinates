import Mathlib
import MusicalCoordinates.RelativeRepresentationAudit

/-! v0.53: exact seven-mode interval geometry, fixed-cue omission witnesses,
third-first decision tree, and storage/lookup tradeoffs. Natural modal indices
0..6 denote Ionian through Locrian; cue indices 0..5 denote degrees 2..7.
No claim about listening performance or human learning time. -/
namespace MusicalCoordinates
namespace V53

def ring : Nat → Nat
  | 0 => 0
  | 1 => 2
  | 2 => 4
  | 3 => 5
  | 4 => 7
  | 5 => 9
  | 6 => 11
  | _ => 0

def explicitInterval : Nat → Nat → Nat
  | 0, 0 => 2
  | 0, 1 => 4
  | 0, 2 => 5
  | 0, 3 => 7
  | 0, 4 => 9
  | 0, 5 => 11
  | 1, 0 => 2
  | 1, 1 => 3
  | 1, 2 => 5
  | 1, 3 => 7
  | 1, 4 => 9
  | 1, 5 => 10
  | 2, 0 => 1
  | 2, 1 => 3
  | 2, 2 => 5
  | 2, 3 => 7
  | 2, 4 => 8
  | 2, 5 => 10
  | 3, 0 => 2
  | 3, 1 => 4
  | 3, 2 => 6
  | 3, 3 => 7
  | 3, 4 => 9
  | 3, 5 => 11
  | 4, 0 => 2
  | 4, 1 => 4
  | 4, 2 => 5
  | 4, 3 => 7
  | 4, 4 => 9
  | 4, 5 => 10
  | 5, 0 => 2
  | 5, 1 => 3
  | 5, 2 => 5
  | 5, 3 => 7
  | 5, 4 => 8
  | 5, 5 => 10
  | 6, 0 => 1
  | 6, 1 => 3
  | 6, 2 => 5
  | 6, 3 => 6
  | 6, 4 => 8
  | 6, 5 => 10
  | _, _ => 0

def rotateInterval (h d : Nat) : Nat :=
  (12 + ring ((h + d + 1) % 7) - ring h) % 12

def baseMode (h : Nat) : Nat := if h == 0 || h == 3 || h == 4 then 0 else 5

def bucketInterval (h d : Nat) : Nat :=
  match h, d with
  | 1, 4 => explicitInterval (baseMode h) d + 1
  | 2, 0 => explicitInterval (baseMode h) d - 1
  | 3, 2 => explicitInterval (baseMode h) d + 1
  | 4, 5 => explicitInterval (baseMode h) d - 1
  | 6, 0 => explicitInterval (baseMode h) d - 1
  | 6, 3 => explicitInterval (baseMode h) d - 1
  | _, _ => explicitInterval (baseMode h) d

theorem rotation_agrees (h d : Nat) (hh : h < 7) (hd : d < 6) :
    rotateInterval h d = explicitInterval h d := by
  interval_cases h <;> interval_cases d <;> decide

theorem bucket_agrees (h d : Nat) (hh : h < 7) (hd : d < 6) :
    bucketInterval h d = explicitInterval h d := by
  interval_cases h <;> interval_cases d <;> decide

theorem matched_decoders (h d : Nat) (hh : h < 7) (hd : d < 6) :
    bucketInterval h d = rotateInterval h d := by
  rw [bucket_agrees h d hh hd, rotation_agrees h d hh hd]

-- Every exact degree observation has at most two possible values.
def lowCue : Nat → Nat
  | 0 => 1
  | 1 => 3
  | 2 => 5
  | 3 => 6
  | 4 => 8
  | 5 => 10
  | _ => 0

theorem binary_cue (h d : Nat) (hh : h < 7) (hd : d < 6) :
    explicitInterval h d = lowCue d ∨ explicitInterval h d = lowCue d + 1 := by
  interval_cases h <;> interval_cases d <;> decide

-- For each omitted cue a pair of modes differs ONLY in that cue.
def witnessPair : Nat → Nat × Nat
  | 0 => (2, 5)
  | 1 => (1, 4)
  | 2 => (0, 3)
  | 3 => (2, 6)
  | 4 => (1, 5)
  | 5 => (0, 4)
  | _ => (0, 0)

theorem witness_valid (k : Nat) (hk : k < 6) :
    (witnessPair k).1 < 7 ∧ (witnessPair k).2 < 7 ∧
    (witnessPair k).1 ≠ (witnessPair k).2 := by
  interval_cases k <;> decide

theorem omitted_cue_distinguishes (k : Nat) (hk : k < 6) :
    explicitInterval (witnessPair k).1 k ≠ explicitInterval (witnessPair k).2 k := by
  interval_cases k <;> decide

theorem other_cues_collide (k d : Nat) (hk : k < 6) (hd : d < 6) (hne : d ≠ k) :
    explicitInterval (witnessPair k).1 d = explicitInterval (witnessPair k).2 d := by
  interval_cases k <;> interval_cases d <;> first | decide | omega

-- Full six-cue signature separates every valid home.
def signature (h : Nat) : List Nat :=
  [explicitInterval h 0, explicitInterval h 1, explicitInterval h 2,
   explicitInterval h 3, explicitInterval h 4, explicitInterval h 5]

theorem signature_injective_on_modes (h k : Nat) (hh : h < 7) (hk : k < 7) :
    signature h = signature k → h = k := by
  interval_cases h <;> interval_cases k <;> decide

-- Third/sixth/seventh cues alone do not identify Ionian vs Lydian.
def threeCues (h : Nat) : Nat × Nat × Nat :=
  (explicitInterval h 1, explicitInterval h 4, explicitInterval h 5)

theorem three_cue_collision : threeCues 0 = threeCues 3 ∧ (0 : Nat) ≠ 3 := by decide

-- Exact third-first decision tree; output is (mode, cue count).
-- The branches query no unavailable information.
def thirdFirst (cue : Nat → Nat) : Nat × Nat :=
  if cue 1 = 3 then
    if cue 0 = 1 then
      if cue 3 = 6 then (6, 3) else (2, 3)
    else if cue 4 = 8 then (5, 3) else (1, 3)
  else
    if cue 2 = 6 then (3, 2)
    else if cue 5 = 10 then (4, 3) else (0, 3)

theorem third_first_correct (h : Nat) (hh : h < 7) :
    (thirdFirst (explicitInterval h)).1 = h := by
  interval_cases h <;> decide

theorem third_first_worst (h : Nat) (hh : h < 7) :
    (thirdFirst (explicitInterval h)).2 ≤ 3 := by
  interval_cases h <;> decide

theorem third_first_total :
    ((List.range 7).map (fun h => (thirdFirst (explicitInterval h)).2)).sum = 20 := by decide

-- Model counts only numeric formula entries; selectors, labels and rules separate.
def tableSlots : Nat := 7 * 6

def bucketSlots : Nat := 2 * 6 + 2 * 6

def ringSlots : Nat := 6

theorem payload_order : ringSlots < bucketSlots ∧ bucketSlots < tableSlots := by decide

-- A materialized lookup can beat a rotation computation per query.
-- This is a storage/operation tradeoff, not a claim about actual elapsed time.
theorem cache_amortization (queries : Nat) :
    42 + queries ≤ 6 + 6 * queries ↔ 36 ≤ 5 * queries := by omega

end V53
end MusicalCoordinates
