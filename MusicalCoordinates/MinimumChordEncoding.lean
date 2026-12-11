import MusicalCoordinates.CanonicalChordModifications
import Mathlib

/-!
# v0.36 — Minimum character cost for a finite point-set edit grammar

A mask is an unordered set of seven distinct *directed continental addresses*.
One ordinary addition costs one character; one deletion costs two. Prefix
costs are supplied separately. The statements below concern this typed edit
language, not a certification of the Python parser or of registered voicings.
An optimality certificate may choose among legal prefix seeds. A bare default
triad is terminal-only (it is not an arbitrary one-character expandable seed).
-/
open scoped BigOperators
namespace MusicalCoordinates
namespace V36

abbrev Mask := Fin 7 → Bool

def bitCost (source target : Bool) : Nat :=
  if source = target then 0 else if target then 1 else 2

@[simp] theorem bitCost_self (a : Bool) : bitCost a a = 0 := by
  simp [bitCost]

theorem bitCost_triangle (a b c : Bool) :
    bitCost a c ≤ bitCost a b + bitCost b c := by
  cases a <;> cases b <;> cases c <;> decide

def distance (source target : Mask) : Nat :=
  ∑ p : Fin 7, bitCost (source p) (target p)

@[simp] theorem distance_self (s : Mask) : distance s s = 0 := by
  simp [distance]

/-- Two successive edit paths cannot cost less than the direct discrepancy. -/
theorem distance_triangle (a b c : Mask) :
    distance a c ≤ distance a b + distance b c := by
  unfold distance
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_le_sum (fun p _ => bitCost_triangle (a p) (b p) (c p))

structure Edit where
  address : Fin 7
  present : Bool
  deriving DecidableEq

def editCost (e : Edit) : Nat := if e.present then 1 else 2

def applyEdit (s : Mask) (e : Edit) : Mask :=
  fun p => if p = e.address then e.present else s p

/-- Each typed edit pays at least its directed discrepancy cost. -/
theorem single_edit_bound (s : Mask) (e : Edit) :
    distance s (applyEdit s e) ≤ editCost e := by
  unfold distance
  rw [Finset.sum_eq_single e.address]
  · change bitCost (s e.address) (if e.address = e.address then e.present else s e.address) ≤ editCost e
    simp only [if_pos rfl]
    cases hs : s e.address <;> cases he : e.present <;> simp [bitCost, editCost, hs, he]
  · intro p _ hp
    simp [applyEdit, hp]
  · simp

def run (s : Mask) : List Edit → Mask
  | [] => s
  | e :: es => run (applyEdit s e) es

def pathCost : List Edit → Nat
  | [] => 0
  | e :: es => editCost e + pathCost es

/-- An arbitrary edit sequence (including redundant edits) cannot beat D. -/
theorem any_path_lower_bound (s : Mask) (es : List Edit) :
    distance s (run s es) ≤ pathCost es := by
  induction es generalizing s with
  | nil => simp [run, pathCost]
  | cons e es ih =>
      change distance s (run (applyEdit s e) es) ≤ editCost e + pathCost es
      exact le_trans (distance_triangle s (applyEdit s e) (run (applyEdit s e) es))
        (Nat.add_le_add (single_edit_bound s e) (ih (applyEdit s e)))

theorem run_append (s : Mask) (a b : List Edit) :
    run s (a ++ b) = run (run s a) b := by
  induction a generalizing s with
  | nil => rfl
  | cons e es ih => simpa [run] using ih (applyEdit s e)

theorem pathCost_append (a b : List Edit) :
    pathCost (a ++ b) = pathCost a + pathCost b := by
  induction a with
  | nil => simp [pathCost]
  | cons e es ih => simp [pathCost, ih, Nat.add_assoc]

/-- Changing each mismatching bit exactly once attains the cost, even when
    temporary empty sets are permitted. A finite-set induction constructs
    the witness, without assuming any optimality of a search algorithm. -/
theorem witness_on (selected : Finset (Fin 7)) (s t : Mask) :
    ∃ es : List Edit,
      pathCost es = ∑ p ∈ selected, bitCost (s p) (t p) ∧
      ∀ p : Fin 7, run s es p = if p ∈ selected then t p else s p := by
  classical
  induction selected using Finset.induction_on with
  | empty =>
      refine ⟨[], ?_, ?_⟩
      · simp [pathCost]
      · intro p
        simp [run]
  | @insert a selected ha ih =>
      obtain ⟨es, hc, hr⟩ := ih
      by_cases h : s a = t a
      · refine ⟨es, ?_, ?_⟩
        · simp [Finset.sum_insert ha, hc, h]
        · intro p
          rw [hr p]
          by_cases hp : p = a
          · subst p
            simp [ha, h]
          · simp [hp]
      · let e : Edit := ⟨a, t a⟩
        have he : editCost e = bitCost (s a) (t a) := by
          cases hs : s a <;> cases ht : t a <;> simp_all [e, editCost, bitCost]
        refine ⟨es ++ [e], ?_, ?_⟩
        · simp [pathCost_append, Finset.sum_insert ha, hc, pathCost, he, Nat.add_comm]
        · intro p
          rw [run_append]
          change applyEdit (run s es) e p = if p ∈ insert a selected then t p else s p
          by_cases hp : p = a
          · subst p
            simp [applyEdit, e]
          · simp [applyEdit, e, hp, hr p]

/-- The lower bound is attainable for every pair of seven-point masks. -/
theorem exact_edit_cost (s t : Mask) :
    ∃ es : List Edit, run s es = t ∧ pathCost es = distance s t := by
  obtain ⟨es, hc, hr⟩ := witness_on Finset.univ s t
  refine ⟨es, ?_, ?_⟩
  · funext p
    simpa using hr p
  · exact hc

/-- Every expandable legal prefix has a closed-form minimum completion cost. -/
theorem minimum_completion (prefixCost : Nat) (s t : Mask) :
    (∃ es : List Edit, run s es = t ∧
      prefixCost + pathCost es = prefixCost + distance s t) ∧
    (∀ es : List Edit, run s es = t →
      prefixCost + distance s t ≤ prefixCost + pathCost es) := by
  constructor
  · obtain ⟨es, hr, hc⟩ := exact_edit_cost s t
    exact ⟨es, hr, by rw [hc]⟩
  · intro es hr
    have h := any_path_lower_bound s es
    rw [hr] at h
    exact Nat.add_le_add_left h prefixCost

/-- A finite prefix optimizer can certify its winner by checking one score
    per legal expandable prefix; arbitrary edit orderings need not be searched.
    Terminal-only prefix candidates must be checked separately. -/
theorem expandable_prefix_certificate {B : Type} (baseMask : B → Mask)
    (baseCost : B → Nat) (target : Mask) (winner : B)
    (hmin : ∀ b : B, baseCost winner + distance (baseMask winner) target ≤
      baseCost b + distance (baseMask b) target) :
    ∃ chosen : List Edit, run (baseMask winner) chosen = target ∧
      ∀ (b : B) (other : List Edit), run (baseMask b) other = target →
        baseCost winner + pathCost chosen ≤ baseCost b + pathCost other := by
  obtain ⟨chosen, hr, hc⟩ := exact_edit_cost (baseMask winner) target
  refine ⟨chosen, hr, ?_⟩
  intro b other ho
  rw [hc]
  exact le_trans (hmin b) ((minimum_completion (baseCost b) (baseMask b) target).2 other ho)

/-- The cost counts continental addresses, not semitones. -/
def stackMask (j : Fin 7) : Mask :=
  fun d => (List.range (j.val + 1)).any (fun k => (2 * k) % 7 == d.val)

-- Sol seventh versus Sol–Ti–Fa: removing the fifth costs two characters.
example : distance (stackMask 3) (fun d => d == 0 || d == 2 || d == 6) = 2 := by
  decide
-- Sol–Ti plus the Fa address: one bare digit adds the missing point.
example : distance (stackMask 1) (fun d => d == 0 || d == 2 || d == 6) = 1 := by
  decide

end V36
end MusicalCoordinates
