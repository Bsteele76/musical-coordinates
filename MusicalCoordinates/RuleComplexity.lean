import MusicalCoordinates.ChromaticRegisteredConstruction
import Mathlib

/-! # v0.38 — Rule complexity and information cost

We prove properties of the shared seven-point map and relative addresses.
The surface-encoding census is a separate Python finite experiment, not a
formal theorem of human learning cost or universal grammar minimality.
-/
namespace MusicalCoordinates
namespace V38

/-- Ordered root-relative semitone signature of a regular forward stack. -/
def signature (root : Fin 7) (jumps : Nat) : List Int :=
  (List.range (jumps + 1)).map (fun k =>
    V37.lift ((root.val : Int) + 2 * (k : Int)) - V37.lift (root.val : Int))

/-- The conventional triad templates are consequences of the map. -/
def triadTemplate (r : Fin 7) : List Int :=
  if r.val = 0 ∨ r.val = 3 ∨ r.val = 4 then [0, 4, 7]
  else if r.val = 6 then [0, 3, 6]
  else [0, 3, 7]

/-- The conventional seventh templates are consequences of the same map. -/
def seventhTemplate (r : Fin 7) : List Int :=
  if r.val = 0 ∨ r.val = 3 then [0, 4, 7, 11]
  else if r.val = 4 then [0, 4, 7, 10]
  else if r.val = 6 then [0, 3, 6, 10]
  else [0, 3, 7, 10]

theorem triads_derived (r : Fin 7) : signature r 2 = triadTemplate r := by
  fin_cases r <;> decide

theorem sevenths_derived (r : Fin 7) : signature r 3 = seventhTemplate r := by
  fin_cases r <;> decide

/-- Root-relative pitch differences are independent of the absolute anchor. -/
def registeredPitch (anchor : Int) (root : Fin 7) (k : Nat) : Int :=
  anchor + V37.lift ((root.val : Int) + 2 * (k : Int))

theorem interval_independent_of_anchor (a b : Int) (r : Fin 7) (k : Nat) :
    registeredPitch a r k - registeredPitch a r 0 =
      registeredPitch b r k - registeredPitch b r 0 := by
  simp only [registeredPitch]
  ring

/-- Home-relative degrees are derived addresses, not new permanent points. -/
def homeDegree (root home : Fin 7) : Nat := (root.val + 7 - home.val) % 7

def fixedDegree (root _home : Fin 7) : Nat := root.val

theorem fixed_home_invariant (r h h' : Fin 7) :
    fixedDegree r h = fixedDegree r h' := rfl

theorem home_degree_recovers_root (r h : Fin 7) :
    (homeDegree r h + h.val) % 7 = r.val := by
  have hr := r.isLt
  have hh := h.isLt
  unfold homeDegree
  omega

theorem home_degree_changes (r h h' : Fin 7) (hne : h ≠ h') :
    homeDegree r h ≠ homeDegree r h' := by
  have hr := r.isLt
  have hh := h.isLt
  have hh' := h'.isLt
  have hv : h.val ≠ h'.val := by
    intro he
    exact hne (Fin.ext he)
  unfold homeDegree
  omega

/-- On the absolute chromatic circle, a nonzero rotation changes each root. -/
def absoluteRoot (p delta : Fin 12) : Nat := (p.val + delta.val) % 12

theorem nonzero_rotation_changes_root (p delta : Fin 12) (hd : delta.val ≠ 0) :
    absoluteRoot p delta ≠ absoluteRoot p 0 := by
  have hp := p.isLt
  have hdelta := delta.isLt
  change (p.val + delta.val) % 12 ≠ (p.val + 0) % 12
  omega

end V38
end MusicalCoordinates
