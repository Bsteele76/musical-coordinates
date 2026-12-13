import Mathlib
import MusicalCoordinates.HarmonicFunctionAudit

/-! v0.64: classifiers over preserved data, independent annotations, and
stable keys. The generic theorems are not claims about human perception.
The bounded examples reuse the v0.63 pedagogical function model. -/
namespace MusicalCoordinates
namespace V64

-- A semantic classifier may be transported through any lossless encoding.
def transport {G E L : Type} (decode : E → G) (classify : G → L) : E → L :=
  fun e => classify (decode e)

theorem classifier_transport {G E L : Type} (encode : G → E)
    (decode : E → G) (classify : G → L)
    (h : ∀ g, decode (encode g) = g) (g : G) :
    transport decode classify (encode g) = classify g := by
  unfold transport
  rw [h g]

theorem classifier_pair_transport {G E L M : Type} (encode : G → E)
    (decode : E → G) (f : G → L) (k : G → M)
    (h : ∀ g, decode (encode g) = g) (g : G) :
    (transport decode f (encode g), transport decode k (encode g)) = (f g, k g) := by
  rw [classifier_transport encode decode f h g, classifier_transport encode decode k h g]

theorem annotation_transport {G E L A : Type} (encode : G → E)
    (decode : E → G) (f : G → L) (h : ∀ g, decode (encode g) = g)
    (g : G) (a : A) :
    (decode (encode g), transport decode f (encode g), a) = (g, f g, a) := by
  rw [h g, classifier_transport encode decode f h g]

-- A deterministic label does not add distinguishability to its full input.
theorem derived_label_injective {G L : Type} (f : G → L) :
    Function.Injective (fun g : G => (g, f g)) := by
  intro g j h
  exact congrArg Prod.fst h

theorem derived_label_eq_iff {G L : Type} (f : G → L) (g j : G) :
    (g, f g) = (j, f j) ↔ g = j := by
  constructor
  · intro h
    exact congrArg Prod.fst h
  · intro h
    rw [h]

-- A classifier is not generally recoverable through an information-losing view.
theorem collision_obstruction {G E L : Type} (project : G → E) (f : G → L)
    (g j : G) (hp : project g = project j) (hf : f g ≠ f j) :
    ¬ ∃ k : E → L, ∀ x, k (project x) = f x := by
  rintro ⟨k, hk⟩
  apply hf
  calc
    f g = k (project g) := (hk g).symm
    _ = k (project j) := congrArg k hp
    _ = f j := hk j

-- Conversely a label depending only on the view is portable through that view.
theorem constant_on_fibres {G E L : Type} (project : G → E) (k : E → L)
    (g j : G) (h : project g = project j) :
    k (project g) = k (project j) := congrArg k h

def pointKey (p : Nat) : Nat := p

def homeKey (p h : Nat) : Nat := V63.degree p h

theorem stable_attachment (p h j : Nat) :
    (pointKey p, h).1 = (pointKey p, j).1 := rfl

theorem home_key_recovery (p h : Nat) (hp : p < 7) (hh : h < 7) :
    V63.recover (homeKey p h) h = p := by
  exact V63.degree_roundtrip p h hp hh

theorem changing_key_witness : homeKey 5 0 ≠ homeKey 5 5 := by decide

theorem home_key_changes (p h j : Nat) (hp : p < 7) (hh : h < 7)
    (hj : j < 7) (hne : h ≠ j) : homeKey p h ≠ homeKey p j := by
  unfold homeKey V63.degree
  omega

-- Same root, same home, same next root; inversion affects the classroom role.
theorem context_not_root_only (g : Nat → Nat) :
    ¬ (∀ d inv nxt, g d = V63.contextRole d inv nxt) := by
  intro h
  have h0 := h 0 0 4
  have h2 := h 0 2 4
  apply V63.same_root_different_inversion
  exact h2.symm.trans h0

-- An author's independent annotation is not necessarily inferred from geography.
theorem annotation_not_geometry_only (g : Nat → Bool) :
    ¬ (∀ (p : Nat) (a : Bool), g p = a) := by
  intro h
  have h0 := h 0 false
  have h1 := h 0 true
  have hx : false = true := h0.symm.trans h1
  cases hx

-- An explicit nonnegative weighted comparison (three resource groups).
theorem weighted_monotonic (a b c x y z wa wb wc : Nat)
    (ha : a ≤ x) (hb : b ≤ y) (hc : c ≤ z) :
    wa*a + wb*b + wc*c ≤ wa*x + wb*y + wc*z := by
  have h1 := Nat.mul_le_mul_left wa ha
  have h2 := Nat.mul_le_mul_left wb hb
  have h3 := Nat.mul_le_mul_left wc hc
  omega

theorem cached_break_even (n compute access setup : Nat) :
    compute + n*access + setup ≤ n*compute ↔
      n*access + setup ≤ n*compute - compute ∧ compute ≤ n*compute := by
  omega

end V64
end MusicalCoordinates
