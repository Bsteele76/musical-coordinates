import Mathlib

/-! v0.63: finite root partitions as harmonic-function abstractions.
The labels are pedagogical default models, not a universal harmonic analysis.
Rotating the partition is a numerical stress test, not a claim about modal syntax. -/
namespace MusicalCoordinates
namespace V63

def bucket3 (d : Nat) : Nat :=
  if d = 0 ∨ d = 2 ∨ d = 5 then 0
  else if d = 1 ∨ d = 3 then 1 else 2

def bucket4 (d : Nat) : Nat :=
  if d = 0 then 0 else if d = 2 ∨ d = 5 then 1
  else if d = 1 ∨ d = 3 then 2 else 3

def rank3 (d : Nat) : Nat :=
  if d = 5 then 2 else if d = 2 ∨ d = 3 ∨ d = 6 then 1 else 0

def rank4 (d : Nat) : Nat :=
  if d = 5 ∨ d = 3 ∨ d = 6 then 1 else 0

def code3 (d : Nat) : Nat × Nat := (bucket3 d, rank3 d)
def code4 (d : Nat) : Nat × Nat := (bucket4 d, rank4 d)

def decode3 : Nat × Nat → Nat
  | (0,0) => 0 | (0,1) => 2 | (0,2) => 5
  | (1,0) => 1 | (1,1) => 3 | (2,0) => 4 | (2,1) => 6
  | _ => 0

def decode4 : Nat × Nat → Nat
  | (0,0) => 0 | (1,0) => 2 | (1,1) => 5
  | (2,0) => 1 | (2,1) => 3 | (3,0) => 4 | (3,1) => 6
  | _ => 0

theorem bucket3_range (d : Nat) (hd : d < 7) : bucket3 d < 3 := by
  interval_cases d <;> decide

theorem bucket4_range (d : Nat) (hd : d < 7) : bucket4 d < 4 := by
  interval_cases d <;> decide

theorem code3_roundtrip (d : Nat) (hd : d < 7) : decode3 (code3 d) = d := by
  interval_cases d <;> decide

theorem code4_roundtrip (d : Nat) (hd : d < 7) : decode4 (code4 d) = d := by
  interval_cases d <;> decide

theorem code3_injective_bounded (d e : Nat) (hd : d < 7) (he : e < 7)
    (h : code3 d = code3 e) : d = e := by
  have hh := congrArg decode3 h
  rw [code3_roundtrip d hd, code3_roundtrip e he] at hh
  exact hh

theorem code4_injective_bounded (d e : Nat) (hd : d < 7) (he : e < 7)
    (h : code4 d = code4 e) : d = e := by
  have hh := congrArg decode4 h
  rw [code4_roundtrip d hd, code4_roundtrip e he] at hh
  exact hh

theorem bucket3_collision : bucket3 0 = bucket3 5 := by decide

theorem bucket4_collision : bucket4 2 = bucket4 5 := by decide

theorem bucket3_no_exact_decoder (g : Nat → Nat) :
    ¬ (∀ d : Nat, d < 7 → g (bucket3 d) = d) := by
  intro h
  have h0 := h 0 (by decide)
  have h5 := h 5 (by decide)
  rw [bucket3_collision] at h0
  omega

theorem bucket4_no_exact_decoder (g : Nat → Nat) :
    ¬ (∀ d : Nat, d < 7 → g (bucket4 d) = d) := by
  intro h
  have h2 := h 2 (by decide)
  have h5 := h 5 (by decide)
  rw [bucket4_collision] at h2
  omega

-- Cyclic, zero-based relative degree; permanent root is the collection index.
def degree (p h : Nat) : Nat := (p + 7 - h) % 7
def recover (d h : Nat) : Nat := (d + h) % 7

theorem degree_roundtrip (p h : Nat) (hp : p < 7) (hh : h < 7) :
    recover (degree p h) h = p := by
  interval_cases p <;> interval_cases h <;> decide

theorem home_change_witness : degree 0 0 ≠ degree 0 1 := by decide

theorem function_change_witness : bucket3 (degree 0 0) ≠ bucket3 (degree 0 1) := by decide

def retainedObservation (p h : Nat) : Nat × Nat := (p, bucket3 (degree p h))

theorem retained_root_invariant (p h j : Nat) :
    (retainedObservation p h).1 = (retainedObservation p j).1 := rfl

theorem exact_handoff3 (p h : Nat) (hp : p < 7) (hh : h < 7) :
    recover (decode3 (code3 (degree p h))) h = p := by
  have hd : degree p h < 7 := by
    unfold degree
    exact Nat.mod_lt _ (by decide)
  rw [code3_roundtrip _ hd, degree_roundtrip p h hp hh]

theorem exact_handoff4 (p h : Nat) (hp : p < 7) (hh : h < 7) :
    recover (decode4 (code4 (degree p h))) h = p := by
  have hd : degree p h < 7 := by
    unfold degree
    exact Nat.mod_lt _ (by decide)
  rw [code4_roundtrip _ hd, degree_roundtrip p h hp hh]

-- Context examples are deliberately bounded classroom rules.
def contextRole (d inv nxt : Nat) : Nat :=
  if d = 0 ∧ inv = 2 ∧ nxt = 4 then 3
  else if d = 3 ∧ nxt = 0 then 1 else bucket4 d

theorem same_root_different_successor : contextRole 3 0 0 ≠ contextRole 3 0 4 := by decide

theorem same_root_different_inversion : contextRole 0 2 4 ≠ contextRole 0 0 4 := by decide

end V63
end MusicalCoordinates
