import Mathlib

namespace MusicalCoordinates.V69

/-- Positive net benefit favors adoption. All costs share a declared unit. -/
def benefit (stayInitial adoptInitial stayRecurring adoptRecurring : ℝ) : ℝ :=
  stayInitial + stayRecurring - (adoptInitial + adoptRecurring)

def constantBenefit (migration saving compatibility upkeep : ℝ) (n : Nat) : ℝ :=
  (n : ℝ) * (saving - compatibility - upkeep) - migration

/-- A positive discount-factor sum for end-of-period flows. -/
def annuity (q : ℝ) : Nat → ℝ
  | 0 => 0
  | n + 1 => annuity q n + q ^ (n + 1)

def discountedBenefit (migration netSaving q : ℝ) (n : Nat) : ℝ :=
  netSaving * annuity q n - migration

theorem common_recurring_cancels (a b c d w : ℝ) :
    benefit a b (c + w) (d + w) = benefit a b c d := by
  unfold benefit
  ring

theorem common_initial_cancels (a b c d w : ℝ) :
    benefit (a + w) (b + w) c d = benefit a b c d := by
  unfold benefit
  ring

theorem incremental_reconciliation (a b c d : ℝ) :
    benefit a b c d = (c - d) - (b - a) := by
  unfold benefit
  ring

theorem constant_break_even (m s c u : ℝ) (n : Nat) :
    0 ≤ constantBenefit m s c u n ↔ m ≤ (n : ℝ) * (s - c - u) := by
  unfold constantBenefit
  exact sub_nonneg

theorem no_positive_saving_no_payback (m s c u : ℝ) (n : Nat)
    (hm : 0 < m) (hg : s ≤ c + u) : constantBenefit m s c u n < 0 := by
  have hn : 0 ≤ (n : ℝ) := by positivity
  have hnet : s - c - u ≤ 0 := by linarith
  have hprod := mul_nonpos_of_nonneg_of_nonpos hn hnet
  unfold constantBenefit
  linarith

theorem one_period_increment (m s c u : ℝ) (n : Nat) :
    constantBenefit m s c u (n+1) - constantBenefit m s c u n = s-c-u := by
  simp only [constantBenefit, Nat.cast_add, Nat.cast_one]
  ring

theorem annuity_nonnegative (q : ℝ) (hq : 0 ≤ q) (n : Nat) : 0 ≤ annuity q n := by
  induction n with
  | zero => simp [annuity]
  | succ n ih =>
    exact add_nonneg ih (pow_nonneg hq (n+1))

theorem annuity_positive (q : ℝ) (hq : 0 < q) (n : Nat) : 0 < annuity q (n+1) := by
  change 0 < annuity q n + q^(n+1)
  exact add_pos_of_nonneg_of_pos (annuity_nonnegative q (le_of_lt hq) n) (pow_pos hq (n+1))

theorem annuity_no_discount (n : Nat) : annuity 1 n = (n : ℝ) := by
  induction n with
  | zero => simp [annuity]
  | succ n ih =>
    simp only [annuity, ih, one_pow, Nat.cast_succ]

theorem discounted_break_even (m g q : ℝ) (n : Nat) :
    0 ≤ discountedBenefit m g q n ↔ m ≤ g * annuity q n := by
  unfold discountedBenefit
  exact sub_nonneg

theorem discounted_threshold (m g q : ℝ) (hq : 0 < q) (n : Nat) :
    0 ≤ discountedBenefit m g q (n+1) ↔ m / annuity q (n+1) ≤ g := by
  rw [discounted_break_even]
  exact (div_le_iff₀ (annuity_positive q hq n)).symm

theorem discounted_saving_monotone (m g h q : ℝ) (n : Nat)
    (hq : 0 ≤ q) (hgh : g ≤ h) :
    discountedBenefit m g q n ≤ discountedBenefit m h q n := by
  unfold discountedBenefit
  exact sub_le_sub_right (mul_le_mul_of_nonneg_right hgh (annuity_nonnegative q hq n)) m

/-- A first crossing need not persist. Here two successive net flows are +4 and -8. -/
theorem crossing_can_reverse :
    (0 : ℝ) ≤ 4 - 3 ∧ (4 - 3 - 8 : ℝ) < 0 := by norm_num

end MusicalCoordinates.V69
