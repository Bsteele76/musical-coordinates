import Mathlib
import MusicalCoordinates.SinglePlaneDistanceAlgebra

/-! Shared command semantics and conditional technology economics. A human-facing
view and an algorithm may share exact semantics without sharing visual syntax.
The economic variables are stipulated cost units, not measured developer effort. -/
namespace MusicalCoordinates.V73

open MusicalCoordinates.V39

def registeredPoint (anchor period octave offset : ℤ) : ℤ :=
  anchor + octave * period + offset

theorem registered_transpose (a p q x t : ℤ) :
    registeredPoint (a+t) p q x = registeredPoint a p q x+t := by
  unfold registeredPoint
  ring

theorem registered_octave (a p q x k : ℤ) :
    registeredPoint a p (q+k) x = registeredPoint a p q x+k*p := by
  unfold registeredPoint
  ring

theorem shared_distance (a p q₁ q₂ x₁ x₂ t : ℤ) :
    registeredPoint (a+t) p q₂ x₂ - registeredPoint (a+t) p q₁ x₁ =
      registeredPoint a p q₂ x₂ - registeredPoint a p q₁ x₁ := by
  unfold registeredPoint
  ring

def encodeRoot (home point : ℤ) : ℤ := encodeOrdinal (point-home)
def decodeRoot (home code : ℤ) : ℤ := decodeOrdinal code+home

theorem root_roundtrip (home point : ℤ) :
    decodeRoot home (encodeRoot home point) = point := by
  unfold decodeRoot encodeRoot
  rw [decode_encode]
  omega

theorem root_rehome (h h' p : ℤ) :
    decodeRoot h' (encodeRoot h' p) = decodeRoot h (encodeRoot h p) := by
  simp only [root_roundtrip]

theorem distance_list_roundtrip (ds : List ℤ) :
    (ds.map encodeOrdinal).map decodeOrdinal = ds := by
  induction ds with
  | nil => rfl
  | cons d ds ih => simp only [List.map_cons, decode_encode, ih]

theorem shared_command_semantics {A B : Type} (operation : ℤ → A → B)
    (home root : ℤ) (arg : A) :
    operation (decodeRoot home (encodeRoot home root)) arg = operation root arg := by
  rw [root_roundtrip]

theorem shared_construction_semantics {A : Type} (construct : ℤ → List ℤ → A)
    (home root : ℤ) (ds : List ℤ) :
    construct (decodeRoot home (encodeRoot home root)) ((ds.map encodeOrdinal).map decodeOrdinal) =
      construct root ds := by
  rw [root_roundtrip, distance_list_roundtrip]

theorem shared_external_view {A B C : Type} (core : A → B) (view : B → C)
    (decode : A → A) (x : A) (h : decode x = x) :
    (core (decode x), view (core (decode x))) = (core x, view (core x)) := by
  rw [h]

def integrationCost (apps reuse perApp setup : ℝ) : ℝ :=
  perApp * (1+(apps-1)*(1-reuse))+setup

theorem innovation_reconciliation (n r old new m : ℝ) :
    integrationCost n r old 0 - integrationCost n r new m =
      (old-new)*(1+(n-1)*(1-r))-m := by
  unfold integrationCost
  ring

theorem full_reuse (n cost setup : ℝ) :
    integrationCost n 1 cost setup = cost+setup := by
  unfold integrationCost
  ring

theorem equal_primitives_no_gain (n r c m : ℝ) (hm : 0 ≤ m) :
    integrationCost n r c 0 ≤ integrationCost n r c m := by
  unfold integrationCost
  linarith

theorem innovation_break_even (n r old new m : ℝ) :
    0 ≤ integrationCost n r old 0 - integrationCost n r new m ↔
      m ≤ (old-new)*(1+(n-1)*(1-r)) := by
  rw [innovation_reconciliation]
  exact sub_nonneg

end MusicalCoordinates.V73
