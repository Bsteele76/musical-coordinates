import Mathlib

/-! v0.56. Geometry and naming are separate. The integer model deliberately
makes no ergonomic claim. Written accidental defaults and logical distance
shortcuts are independent of the reference convention. -/
namespace MusicalCoordinates
namespace V56

def pitch (openPitch fret : Int) : Int := openPitch + fret
def contextual (anchor openPitch fret : Int) : Int := pitch openPitch fret - anchor
def homeView (home p : Int) : Int := p - home
def recoverHome (home v : Int) : Int := v + home

theorem fret_translation (t f d : Int) : pitch t (f + d) = pitch t f + d := by
  unfold pitch
  omega

theorem shape_interval_invariant (t1 t2 f1 f2 d : Int) :
    pitch t2 (f2 + d) - pitch t1 (f1 + d) = pitch t2 f2 - pitch t1 f1 := by
  unfold pitch
  omega

theorem oriented_shape_translation (a t f d : Int) :
    contextual (a + d) t (f + d) = contextual a t f := by
  unfold contextual pitch
  omega

theorem fixed_board_reframe (a t f d : Int) :
    contextual (a + d) t f = contextual a t f - d := by
  unfold contextual pitch
  omega

theorem contextual_pitch_recovery (a t f : Int) :
    a + contextual a t f = pitch t f := by
  unfold contextual
  omega

theorem home_view_recovery (h p : Int) : recoverHome h (homeView h p) = p := by
  unfold recoverHome homeView
  omega

theorem different_home_labels (h1 h2 p : Int) (hne : h1 ≠ h2) :
    homeView h1 p ≠ homeView h2 p := by
  unfold homeView
  omega

theorem home_change_same_geography (a t f h1 h2 : Int) :
    recoverHome h1 (homeView h1 (contextual a t f)) =
      recoverHome h2 (homeView h2 (contextual a t f)) := by
  simp only [home_view_recovery]

-- A string change requires the actual tuning difference, not a uniform fourth.
theorem string_change (t1 t2 f1 f2 : Int) :
    pitch t2 f2 - pitch t1 f1 = (t2 - t1) + (f2 - f1) := by
  unfold pitch
  omega

theorem standard_tuning_gap_counterexample :
    pitch 59 0 - pitch 55 0 ≠ pitch 55 0 - pitch 50 0 := by decide

-- A default plus an optional override preserves the exact alteration.
def mark (base actual : Int) : Option Int :=
  if actual = base then none else some actual

def readMark (base : Int) (m : Option Int) : Int :=
  match m with
  | none => base
  | some a => a

theorem mark_roundtrip (b a : Int) : readMark b (mark b a) = a := by
  by_cases h : a = b
  · simp [mark, readMark, h]
  · simp [mark, readMark, h]

theorem default_omission (b : Int) : mark b b = none := by
  simp [mark]

theorem natural_override : mark 1 0 = some 0 := by decide

-- Nonnegative inclusive labels add one to a signed forward distance.
-- These identities are algebraic controls, not claims about every interval API.
theorem forward_pair_correction (a b : Int) :
    (a + 1) + (b + 1) - 1 = a + b + 1 := by omega

theorem backward_pair_correction (a b : Int) :
    (a - 1) + (b - 1) + 1 = a + b - 1 := by omega

theorem forward_batch_correction (total count : Int) :
    total + count - (count - 1) = total + 1 := by omega

theorem backward_batch_correction (total count : Int) :
    total - count + (count - 1) = total - 1 := by omega

-- Unit-cost arithmetic counts, conditional on known uniform direction.
theorem uniform_shortcut_bound (n : Nat) (h : 2 ≤ n) :
    n - 1 ≤ n ∧ n ≤ 2 * (n - 1) := by omega

end V56
end MusicalCoordinates
