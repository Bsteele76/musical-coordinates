import MusicalCoordinates.AdversarialAudit

/-! v0.50: weighted coverage accounting. A remedy may cover existing overhead
atoms only. Independent innovations and implementation costs are separate.
The coverage theorem does not assert that every musical shortcut is a mask. -/
namespace MusicalCoordinates
namespace V50

structure Atom where
  id : Nat
  weight : Nat

def Remedy := Nat → Bool

def covered (rs : List Remedy) (id : Nat) : Bool :=
  match rs with
  | [] => false
  | r :: tail => r id || covered tail id

def total : List Atom → Nat
  | [] => 0
  | a :: xs => a.weight + total xs

def removed (rs : List Remedy) : List Atom → Nat
  | [] => 0
  | a :: xs => (if covered rs a.id then a.weight else 0) + removed rs xs

def residual (rs : List Remedy) : List Atom → Nat
  | [] => 0
  | a :: xs => (if covered rs a.id then 0 else a.weight) + residual rs xs

/-- Every original cost atom is accounted for exactly once. -/
theorem ledger_balance (rs : List Remedy) (xs : List Atom) :
    removed rs xs + residual rs xs = total xs := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    cases h : covered rs a.id <;> simp [removed, residual, total, h] <;> omega

theorem removal_bound (rs : List Remedy) (xs : List Atom) :
    removed rs xs ≤ total xs := by
  have h := ledger_balance rs xs
  omega

theorem residual_exact (rs : List Remedy) (xs : List Atom) :
    residual rs xs = total xs - removed rs xs := by
  have h := ledger_balance rs xs
  omega

theorem saturation_iff (rs : List Remedy) (xs : List Atom) :
    removed rs xs = total xs ↔ residual rs xs = 0 := by
  have h := ledger_balance rs xs
  omega

/-- Adding a pure coverage mask cannot increase the residual. -/
theorem residual_monotone (r : Remedy) (rs : List Remedy) (xs : List Atom) :
    residual (r :: rs) xs ≤ residual rs xs := by
  induction xs with
  | nil => simp [residual]
  | cons a xs ih =>
    cases h : covered rs a.id <;> cases hr : r a.id <;>
      simp [residual, covered, h, hr] <;> omega

theorem duplicate_coverage (r : Remedy) (rs : List Remedy) (id : Nat) :
    covered (r :: r :: rs) id = covered (r :: rs) id := by
  cases h : r id <;> simp [covered, h]

theorem duplicate_no_savings (r : Remedy) (rs : List Remedy) (xs : List Atom) :
    residual (r :: r :: rs) xs = residual (r :: rs) xs := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    simp only [residual, duplicate_coverage, ih]

/-- Overlap is charged only once, including nonuniform atom weights. -/
def overlap (r s : Remedy) (xs : List Atom) : Nat :=
  removed [fun id => r id && s id] xs

theorem two_remedy_balance (r s : Remedy) (xs : List Atom) :
    removed [r] xs + removed [s] xs = removed [r, s] xs + overlap r s xs := by
  unfold overlap
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    cases hr : r a.id <;> cases hs : s a.id <;>
      simp [removed, covered, hr, hs] <;> omega

/-- A complete correction cannot be beaten merely by removing existing overhead.
    Administration on BOTH sides is charged; it is not presumed to vanish. -/
theorem structural_bound (rs : List Remedy) (xs : List Atom)
    (work oldAdmin newAdmin : Nat) (h : newAdmin ≤ oldAdmin) :
    work + newAdmin ≤ work + residual rs xs + oldAdmin := by omega

theorem full_coverage_admin (rs : List Remedy) (xs : List Atom)
    (work oldAdmin newAdmin : Nat) (h : residual rs xs = 0) :
    work + newAdmin ≤ work + residual rs xs + oldAdmin ↔ newAdmin ≤ oldAdmin := by omega

/-- A source-only innovation credit may reverse the inequality; measure it,
    rather than assuming that all improvements are coverage masks. -/
theorem exclusive_credit_threshold (res oldAdmin newAdmin credit : Nat) :
    newAdmin + credit ≤ res + oldAdmin ↔ credit ≤ res + oldAdmin - newAdmin ∧
      newAdmin ≤ res + oldAdmin := by omega

/-- Explicit first-match dispatcher: count actual predicate tests. -/
def checks : List Bool → Nat
  | [] => 0
  | b :: bs => if b then 1 else 1 + checks bs

theorem checks_bound (bs : List Bool) : checks bs ≤ bs.length := by
  induction bs with
  | nil => simp [checks]
  | cons b bs ih => cases b <;> simp [checks] <;> omega

theorem failed_dispatch_cost (n : Nat) : checks (List.replicate n false) = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate_succ, checks, ih, Nat.add_comm]

theorem first_match_cost (bs : List Bool) : checks (true :: bs) = 1 := rfl

/-- Third-quality buckets for modal indices 0..6: Ionian, Dorian,
    Phrygian, Lydian, Mixolydian, Aeolian, Locrian. -/
def majorThird (m : Nat) : Bool := m == 0 || m == 3 || m == 4

theorem bucket_collision : majorThird 0 = majorThird 3 ∧ (0 : Nat) ≠ 3 := by decide

theorem no_full_bucket_decoder (decode : Bool → Nat) :
    ¬ (∀ m : Nat, m < 7 → decode (majorThird m) = m) := by
  intro h
  have h0 := h 0 (by decide)
  have h3 := h 3 (by decide)
  have he : majorThird 0 = majorThird 3 := by decide
  rw [he] at h0
  omega

end V50
end MusicalCoordinates
