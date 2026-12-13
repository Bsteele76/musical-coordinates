import Mathlib

namespace MusicalCoordinates.V70

/-- Share of demand served natively or by successful cross-standard access. -/
def access (p q : ℝ) : ℝ := p + (1-p)*q

/-- Full-channel cost of crossing: paid interface work and foregone value. -/
def burden (v q c : ℝ) : ℝ := c + (1-q)*v

def penalty (p a s : ℝ) : ℝ := (1-p)*a - p*s

def netFlow (p z ad sd ar sr gain upkeep : ℝ) : ℝ :=
  gain - upkeep - penalty p ad sd - penalty z ar sr

def tiedFlow (p a s gain upkeep : ℝ) : ℝ := gain-upkeep-penalty p a s

noncomputable def hurdle (migration annuity : ℝ) : ℝ := migration / annuity

theorem access_full (p : ℝ) : access p 1 = 1 := by
  unfold access
  ring

theorem access_without_bridge (p : ℝ) : access p 0 = p := by
  unfold access
  ring

theorem access_gap (p q : ℝ) : 1-access p q = (1-p)*(1-q) := by
  unfold access
  ring

theorem access_improves (p q r : ℝ) (hp : p ≤ 1) (hqr : q ≤ r) :
    access p q ≤ access p r := by
  have h : 0 ≤ (1-p)*(r-q) := mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hqr)
  apply sub_nonneg.mp
  calc
    0 ≤ (1-p)*(r-q) := h
    _ = access p r - access p q := by unfold access; ring

theorem full_access_can_cost (v c : ℝ) : burden v 1 c = c := by
  unfold burden
  ring

theorem burden_change (v q r c d : ℝ) :
    burden v r d - burden v q c = (d-c)-(r-q)*v := by
  unfold burden
  ring

theorem penalty_endpoints (a s : ℝ) : penalty 0 a s = a ∧ penalty 1 a s = -s := by
  constructor <;> unfold penalty <;> ring

theorem equal_bridge_not_equal_penalty (p b : ℝ) :
    penalty p b b = (1-2*p)*b := by
  unfold penalty
  ring

theorem tied_share_reconciliation (p a s g u : ℝ) :
    tiedFlow p a s g u = g-u-a+p*(a+s) := by
  unfold tiedFlow penalty
  ring

theorem independent_channel_reconciliation (p z ad sd ar sr g u : ℝ) :
    netFlow p z ad sd ar sr g u = g-u-ad-ar+p*(ad+sd)+z*(ar+sr) := by
  unfold netFlow penalty
  ring

theorem share_monotone (p r a s g u : ℝ) (hpr : p ≤ r) (h : 0 ≤ a+s) :
    tiedFlow p a s g u ≤ tiedFlow r a s g u := by
  simp only [tied_share_reconciliation]
  have hm : p*(a+s) ≤ r*(a+s) := mul_le_mul_of_nonneg_right hpr h
  linarith only [hm]

theorem zero_share_viable (a s g u k : ℝ) :
    k ≤ tiedFlow 0 a s g u ↔ k+u+a ≤ g := by
  have hz : tiedFlow 0 a s g u = g-u-a := by
    unfold tiedFlow penalty
    ring
  rw [hz]
  constructor <;> intro h <;> linarith only [h]

theorem threshold_equivalence (p a s g u k : ℝ) (h : 0 < a+s) :
    k ≤ tiedFlow p a s g u ↔ (k+u+a-g)/(a+s) ≤ p := by
  rw [tied_share_reconciliation]
  constructor
  · intro hk
    apply (div_le_iff₀ h).2
    calc
      k+u+a-g = k-(g-u-a) := by ring
      _ ≤ (g-u-a+p*(a+s))-(g-u-a) := sub_le_sub_right hk (g-u-a)
      _ = p*(a+s) := by ring
  · intro hp
    have hh : k+u+a-g ≤ p*(a+s) := (div_le_iff₀ h).1 hp
    calc
      k = (g-u-a)+(k+u+a-g) := by ring
      _ ≤ (g-u-a)+p*(a+s) := by linarith only [hh]

theorem free_full_bridge (p z g u : ℝ) :
    netFlow p z 0 0 0 0 g u = g-u := by
  unfold netFlow penalty
  ring

end MusicalCoordinates.V70
