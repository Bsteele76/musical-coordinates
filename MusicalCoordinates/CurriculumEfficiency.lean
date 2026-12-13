import Mathlib
import MusicalCoordinates.RepresentativeWorkloads

/-! v0.66. A curriculum is represented by finite sets of already-expanded
prerequisite entries. These results concern set reuse, not human learning time,
minimal curricula or correctness of the separately implemented Python graph. -/
namespace MusicalCoordinates.V66

variable {R : Type} [DecidableEq R]

def acquire (known required : Finset R) : Finset R := known ∪ required
def novelty (known required : Finset R) : Finset R := required \ known

theorem required_after_acquisition (known required : Finset R) :
    required ⊆ acquire known required := by
  intro x hx
  exact Finset.mem_union.mpr (Or.inr hx)

theorem known_after_acquisition (known required : Finset R) :
    known ⊆ acquire known required := by
  intro x hx
  exact Finset.mem_union.mpr (Or.inl hx)

theorem acquisition_idempotent (known required : Finset R) :
    acquire (acquire known required) required = acquire known required := by
  ext x
  simp only [acquire, Finset.mem_union]
  tauto

theorem acquisition_order (known a b : Finset R) :
    acquire (acquire known a) b = acquire (acquire known b) a := by
  ext x
  simp only [acquire, Finset.mem_union]
  tauto

theorem acquisition_union (known a b : Finset R) :
    acquire (acquire known a) b = acquire known (a ∪ b) := by
  ext x
  simp only [acquire, Finset.mem_union]
  tauto

theorem novelty_monotone (known more required : Finset R) (h : known ⊆ more) :
    novelty more required ⊆ novelty known required := by
  intro x hx
  change x ∈ required \ more at hx
  change x ∈ required \ known
  have hx' := Finset.mem_sdiff.mp hx
  exact Finset.mem_sdiff.mpr ⟨hx'.1, fun hk => hx'.2 (h hk)⟩

theorem novelty_count_monotone (known more required : Finset R) (h : known ⊆ more) :
    (novelty more required).card ≤ (novelty known required).card := by
  exact Finset.card_le_card (novelty_monotone known more required h)

theorem no_reacquisition (known required : Finset R) :
    novelty (acquire known required) required = ∅ := by
  ext x
  constructor
  · intro hx
    have h := Finset.mem_sdiff.mp hx
    exact False.elim (h.2 (required_after_acquisition known required h.1))
  · intro hx
    simp at hx

theorem novelty_avoids_known (known required : Finset R) (x : R)
    (h : x ∈ novelty known required) : x ∉ known := by
  exact (Finset.mem_sdiff.mp h).2

theorem full_curriculum_monotone (common extra : Finset R) :
    common.card ≤ (acquire common extra).card := by
  exact Finset.card_le_card (known_after_acquisition common extra)

-- An independent annotation, classifier or external output may be an extra
-- prerequisite. No assumption that every specialized entry is redundant.
theorem portable_goal_parity {G E L : Type} (encode : G → E) (decode : E → G)
    (classify : G → L) (h : ∀ g, decode (encode g) = g) (g : G) :
    classify (decode (encode g)) = classify g := by
  rw [h g]

theorem weighted_entries (a b c x y z u v w : Nat)
    (ha : a ≤ x) (hb : b ≤ y) (hc : c ≤ z) :
    u*a + v*b + w*c ≤ u*x + v*y + w*z := by
  have h1 := Nat.mul_le_mul_left u ha
  have h2 := Nat.mul_le_mul_left v hb
  have h3 := Nat.mul_le_mul_left w hc
  omega

end MusicalCoordinates.V66
