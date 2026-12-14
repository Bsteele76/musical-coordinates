import MusicalCoordinates.CurriculumEconomics

/-! v0.88: domain-independent mathematical kernels, not human learning claims. -/
namespace MusicalCoordinates.V88

-- Address and displacement are separate; origin changes need not relabel an address.
theorem address_recovery (p h : ℤ) : (p-h)+h = p := by ring

-- A common translation preserves registered displacement.
theorem translation_preserves_difference (p q a : ℤ) : (q+a)-(p+a) = q-p := by ring

-- A frame offset has an inverse.
theorem frame_inverse (p a : ℤ) : (p+a)-a = p := by ring

-- Clock arithmetic and pitch classes share the same modular shift operation.
theorem cyclic_shift_composition (p a b : ℤ) : (((p+a)%12)+b)%12 = (p+(a+b))%12 := by omega

-- A registered lattice projection is linear, not a Euclidean metric.
theorem weighted_grid_difference (x y u v : ℤ) :
    (u+5*v)-(x+5*y) = (u-x)+5*(v-y) := by ring

-- Cycle identity and cycle count together retain registration.
theorem quotient_remainder_register (p : ℤ) : p/12*12+p%12 = p := by omega

-- Shared abstract prerequisites suffice when both domains use the same keys.
theorem shared_prerequisite {K : Type} (known a b : Set K)
    (h : a ⊆ known) (h' : b ⊆ a) : b ⊆ known := by
  intro x hx
  exact h (h' hx)

-- Incremental bridge burden can offset acquisition reuse even with equal local work.
theorem reuse_break_even (base saved bridge localWork : ℤ) :
    base-saved+bridge+localWork < base+localWork ↔ bridge < saved := by omega

end MusicalCoordinates.V88

namespace MusicalCoordinates.V88

-- Equal generic diatonic steps do not force equal chromatic distances.
theorem unequal_natural_step_witness : (2 - 0 : ℤ) ≠ 5 - 4 := by norm_num

-- Pitch-class equality does not imply registered pitch equality.
theorem register_alias_witness : (0 : ℤ) % 12 = 12 % 12 ∧ (0 : ℤ) ≠ 12 := by norm_num

-- Signed BC labels need a one-year adjustment before crossing the epoch.
theorem historical_cross_epoch_adjustment (bc ad : ℤ) :
    ad - (-bc) = ad - (1-bc) + 1 := by ring

end MusicalCoordinates.V88
