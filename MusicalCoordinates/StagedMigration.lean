import Mathlib

/-! Conditional staged-migration accounting and feasible-policy bounds.
The cost parameters are stipulated, not empirical estimates. The generic policy
bounds assume maximizers; the finite solver is checked separately in Python. -/
namespace MusicalCoordinates.V74

def netFlow (intrinsic synergy compatibility hybrid : ℝ) : ℝ :=
  intrinsic + synergy - compatibility - hybrid

def periodBenefit (startWeight endWeight gain setup : ℝ) : ℝ :=
  endWeight * gain - startWeight * setup

theorem period_ledger (w v base gain setup : ℝ) :
    v * base - (w * setup + v * (base - gain)) =
      periodBenefit w v gain setup := by
  unfold periodBenefit
  ring

theorem stay_zero (w v : ℝ) : periodBenefit w v 0 0 = 0 := by
  unfold periodBenefit
  ring

theorem hybrid_penalty (g s c h k : ℝ) (hk : 0 ≤ k) :
    netFlow g s c (h+k) ≤ netFlow g s c h := by
  unfold netFlow
  linarith

theorem complement_gain (g s c h k : ℝ) (hk : 0 ≤ k) :
    netFlow g s c h ≤ netFlow g (s+k) c h := by
  unfold netFlow
  linarith

theorem discounted_penalty (w v g m k : ℝ) (hv : 0 ≤ v) (hk : 0 ≤ k) :
    periodBenefit w v (g-k) m ≤ periodBenefit w v g m := by
  unfold periodBenefit
  have h : 0 ≤ v*k := mul_nonneg hv hk
  nlinarith only [h]

theorem setup_monotonic (w v g m k : ℝ) (hw : 0 ≤ w) (hk : 0 ≤ k) :
    periodBenefit w v g (m+k) ≤ periodBenefit w v g m := by
  unfold periodBenefit
  have h : 0 ≤ w*k := mul_nonneg hw hk
  nlinarith only [h]

theorem bundle_saving (a b d : ℝ) :
    (a+b) - (a+b-d) = d := by ring

theorem split_budget (a b cap : ℝ) (ha : a ≤ cap) (hb : b ≤ cap)
    (hab : cap < a+b) : a ≤ cap ∧ b ≤ cap ∧ ¬ (a+b ≤ cap) := by
  exact ⟨ha, hb, not_le.mpr hab⟩

theorem two_period_deferral (g₁ g₂ m : ℝ) :
    (g₂-m) - (g₁+g₂-m) = -g₁ := by ring

theorem two_period_reversal (g₁ g₂ m exitCost : ℝ) :
    (g₁-m-exitCost) - (g₁+g₂-m) = -g₂-exitCost := by ring

theorem reversal_profitable (g₁ g₂ m exitCost : ℝ) (h : g₂ < -exitCost) :
    g₁+g₂-m < g₁-m-exitCost := by linarith

-- A broader feasible policy cannot have a lower optimum, provided its
-- stated optimum bounds every feasible path. This is not a solver proof.
theorem policy_inclusion {P : Type} (small large : P → Prop) (score : P → ℝ)
    (x y : P) (hx : small x) (inc : ∀ p, small p → large p)
    (hy : ∀ p, large p → score p ≤ score y) : score x ≤ score y := by
  exact hy x (inc x hx)

theorem baseline_option {P : Type} (feasible : P → Prop) (score : P → ℝ)
    (stay best : P) (hs : feasible stay) (hz : score stay = 0)
    (hb : ∀ p, feasible p → score p ≤ score best) : 0 ≤ score best := by
  rw [← hz]
  exact hb stay hs

end MusicalCoordinates.V74
