import Mathlib
import MusicalCoordinates.CurriculumEfficiency
import MusicalCoordinates.MigrationEconomics

/-! Prior knowledge is an explicit finite set. Cost variables are hypothetical
commensurate units, not estimates of learning difficulty or musician behavior. -/
namespace MusicalCoordinates.V71

variable {R : Type} [DecidableEq R]

def remaining (known required : Finset R) : Finset R := required \ known

theorem novice_requires_all (required : Finset R) :
    remaining ∅ required = required := by
  simp [remaining]

theorem full_transfer_no_learning (known required : Finset R) (h : required ⊆ known) :
    remaining known required = ∅ := by
  ext x
  constructor
  · intro hx
    change x ∈ required \ known at hx
    have hx' := Finset.mem_sdiff.mp hx
    exact False.elim (hx'.2 (h hx'.1))
  · intro hx
    simp at hx

theorem prior_knowledge_reduces_novelty (known more required : Finset R)
    (h : known ⊆ more) : remaining more required ⊆ remaining known required := by
  intro x hx
  change x ∈ required \ more at hx
  change x ∈ required \ known
  have hx' := Finset.mem_sdiff.mp hx
  exact Finset.mem_sdiff.mpr ⟨hx'.1, fun hk => hx'.2 (h hk)⟩

theorem transfer_count_monotone (known more required : Finset R)
    (h : known ⊆ more) : (remaining more required).card ≤ (remaining known required).card := by
  exact Finset.card_le_card (prior_knowledge_reduces_novelty known more required h)

theorem matched_requirement_subset (known stay adopt : Finset R)
    (h : adopt ⊆ stay) : remaining known adopt ⊆ remaining known stay := by
  intro x hx
  change x ∈ adopt \ known at hx
  change x ∈ stay \ known
  have hx' := Finset.mem_sdiff.mp hx
  exact Finset.mem_sdiff.mpr ⟨h hx'.1, hx'.2⟩

theorem matched_requirement_count (known stay adopt : Finset R)
    (h : adopt ⊆ stay) : (remaining known adopt).card ≤ (remaining known stay).card := by
  exact Finset.card_le_card (matched_requirement_subset known stay adopt h)

def initialDelta (stayLearn adoptLearn setup : ℝ) : ℝ := adoptLearn + setup - stayLearn

def cohortBenefit (stayLearn adoptLearn setup gain compat annuity : ℝ) : ℝ :=
  stayLearn + annuity*gain - (adoptLearn + setup + annuity*compat)

theorem cohort_reconciliation (s a m g c q : ℝ) :
    cohortBenefit s a m g c q = q*(g-c)-initialDelta s a m := by
  unfold cohortBenefit initialDelta
  ring

theorem historical_common_cost_cancels (s a m g c q history : ℝ) :
    cohortBenefit (s+history) (a+history) m g c q = cohortBenefit s a m g c q := by
  unfold cohortBenefit
  ring

theorem break_even_condition (s a m g c q : ℝ) :
    0 ≤ cohortBenefit s a m g c q ↔ initialDelta s a m ≤ q*(g-c) := by
  rw [cohort_reconciliation]
  exact sub_nonneg

theorem learning_transfer_improves_benefit (s a a' m g c q : ℝ) (h : a' ≤ a) :
    cohortBenefit s a m g c q ≤ cohortBenefit s a' m g c q := by
  unfold cohortBenefit
  linarith

theorem prior_learning_can_reduce_adoption_advantage (s a m g c q x y : ℝ)
    (h : y ≤ x) :
    cohortBenefit (s-x) (a-y) m g c q ≤ cohortBenefit s a m g c q := by
  unfold cohortBenefit
  linarith

theorem equivalent_foundation_no_gain (learn setup annuity : ℝ) (h : 0 ≤ setup) :
    cohortBenefit learn learn setup 0 0 annuity ≤ 0 := by
  unfold cohortBenefit
  linarith

end MusicalCoordinates.V71
