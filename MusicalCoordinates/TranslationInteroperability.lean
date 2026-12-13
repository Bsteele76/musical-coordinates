import Mathlib

/-! Exact translation, information loss and conditional verification economics.
The expected loss model is a stipulated cost model, not a measured AI error rate. -/
namespace MusicalCoordinates.V72

variable {A B C : Type}

theorem exact_translation (encode : A → B) (decode : B → A)
    (h : ∀ x, decode (encode x) = x) (x : A) :
    decode (encode x) = x := h x

theorem exact_composition (e : A → B) (d : B → A) (f : A → C) (g : C → A)
    (hd : ∀ x, d (e x) = x) (hg : ∀ x, g (f x) = x) (x : A) :
    g (f (d (e x))) = x := by
  rw [hd, hg]

theorem classifier_preserved (e : A → B) (d : B → A) (f : A → C)
    (h : ∀ x, d (e x) = x) (x : A) : f (d (e x)) = f x := by
  rw [h]

theorem projection_collision (p : A → B) (x y : A)
    (hc : p x = p y) (hne : x ≠ y) : ¬ ∃ d : B → A, ∀ z, d (p z) = z := by
  rintro ⟨d, hd⟩
  apply hne
  calc
    x = d (p x) := (hd x).symm
    _ = d (p y) := congrArg d hc
    _ = y := hd y

theorem consistency_does_not_identify (p : A → B) (x y : A)
    (hc : p x = p y) (hne : x ≠ y) : ∃ z : A, p z = p x ∧ z ≠ x := by
  exact ⟨y, hc.symm, Ne.symm hne⟩

theorem direct_frame_conversion (p a b : ℤ) : (p - a) + (a - b) = p - b := by
  ring

def missed (e d : ℝ) : ℝ := e * (1-d)
def repaired (e d : ℝ) : ℝ := e*d

theorem error_partition (e d : ℝ) : missed e d + repaired e d = e := by
  unfold missed repaired
  ring

theorem missed_nonnegative (e d : ℝ) (he : 0 ≤ e) (hd : d ≤ 1) : 0 ≤ missed e d := by
  unfold missed
  exact mul_nonneg he (sub_nonneg.mpr hd)

theorem complete_detection (e : ℝ) : missed e 1 = 0 := by
  unfold missed
  ring

theorem detection_monotone (e d₁ d₂ : ℝ) (he : 0 ≤ e) (hd : d₁ ≤ d₂) :
    missed e d₂ ≤ missed e d₁ := by
  unfold missed
  exact mul_le_mul_of_nonneg_left (sub_le_sub_left hd 1) he

def expectedCost (proposal verify e d repair loss : ℝ) : ℝ :=
  proposal + verify + repaired e d * repair + missed e d * loss

theorem expected_cost_reconciliation (p v e d repair loss : ℝ) :
    expectedCost p v e d repair loss = p+v+e*loss+e*d*(repair-loss) := by
  unfold expectedCost repaired missed
  ring

theorem perfect_verification_cost (p v e repair loss : ℝ) :
    expectedCost p v e 1 repair loss = p+v+e*repair := by
  unfold expectedCost repaired missed
  ring

theorem reuse_break_even (n fresh lookup setup : ℝ) :
    setup + fresh + n*lookup ≤ n*fresh ↔ setup ≤ (n-1)*fresh-n*lookup := by
  constructor <;> intro h <;> linarith

theorem equal_technology_gains_cancel (s a g : ℝ) : (s-g)-(a-g) = s-a := by
  ring

end MusicalCoordinates.V72
