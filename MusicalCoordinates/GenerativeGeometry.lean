import Mathlib
import MusicalCoordinates.ReferenceFrameLocality

/-! A two-direction presentation of a registered integer pitch line and its
modulo-12 projection. The two frames are semantic, not independent Euclidean
pitch dimensions. This module does not assert unique geometry or cognitive costs. -/
namespace MusicalCoordinates.V77

def liftPitch (x y : ℤ) : ℤ := x + 5*y
def pitchClass (x y : ℤ) : ℤ := liftPitch x y % 12

theorem horizontal_tick (x y : ℤ) : liftPitch (x+1) y = liftPitch x y+1 := by
  unfold liftPitch
  ring

theorem vertical_tick (x y : ℤ) : liftPitch x (y+1) = liftPitch x y+5 := by
  unfold liftPitch
  ring

theorem registered_translation (x y u v : ℤ) :
    liftPitch (x+u) (y+v) = liftPitch x y + liftPitch u v := by
  unfold liftPitch
  ring

theorem registered_redundancy (x y k : ℤ) :
    liftPitch (x+5*k) (y-k) = liftPitch x y := by
  unfold liftPitch
  ring

theorem row_sufficient (x y : ℤ) : liftPitch (liftPitch x y) 0 = liftPitch x y := by
  unfold liftPitch
  ring

theorem horizontal_period (x y : ℤ) : pitchClass (x+12) y = pitchClass x y := by
  unfold pitchClass liftPitch
  omega

theorem vertical_period (x y : ℤ) : pitchClass x (y+12) = pitchClass x y := by
  unfold pitchClass liftPitch
  omega

theorem equal_translation_classes (x y u v u' v' : ℤ)
    (h : pitchClass u v = pitchClass u' v') :
    pitchClass (x+u) (y+v) = pitchClass (x+u') (y+v') := by
  unfold pitchClass liftPitch at *
  omega

def star (a p : ℤ) : ℤ := a+p
def planet (a s : ℤ) : ℤ := s-a

theorem align_once (a s : ℤ) : star a (planet a s) = s := by
  unfold star planet
  ring

theorem local_distance (a p q : ℤ) : star a q - star a p = q-p := by
  unfold star
  ring

theorem cross_frame_distance (a b p q : ℤ) :
    star b q - star a p = (q-p)+(b-a) := by
  unfold star
  ring

theorem active_rotation (a p t : ℤ) : star (a+t) p = star a p+t := by
  unfold star
  ring

theorem passive_rotation (a p t : ℤ) : star (a+t) (p-t) = star a p := by
  unfold star
  ring

theorem signed_composition (p q r : ℤ) : (q-p)+(r-q) = r-p := by ring

-- Home is a separate descriptor; permanent point identity is retained.
def degree (p h : ℤ) : ℤ := (p-h)%7+1

theorem ordinal_collision : degree 0 0 = degree 1 1 := by decide

theorem ordinal_alone_no_decoder : ¬ ∃ f : ℤ → ℤ,
    ∀ p h : ℤ, 0 ≤ p → p < 7 → 0 ≤ h → h < 7 → f (degree p h) = p := by
  rintro ⟨f, hf⟩
  have h0 := hf 0 0 (by decide) (by decide) (by decide) (by decide)
  have h1 := hf 1 1 (by decide) (by decide) (by decide) (by decide)
  rw [← ordinal_collision] at h1
  omega

theorem star_alone_no_decoder : ¬ ∃ f : ℤ → ℤ,
    ∀ a p : ℤ, 0 ≤ a → a < 12 → 0 ≤ p → p < 12 → f (star a p) = p := by
  rintro ⟨f, hf⟩
  have h0 := hf 0 1 (by decide) (by decide) (by decide) (by decide)
  have h1 := hf 1 0 (by decide) (by decide) (by decide) (by decide)
  have he : star 0 1 = star 1 0 := by decide
  rw [← he] at h1
  omega

-- Suppressed register is not recoverable from pitch class alone.
theorem register_alone_no_decoder : ¬ ∃ f : ℤ → ℤ,
    ∀ p : ℤ, f (p%12) = p := by
  rintro ⟨f, hf⟩
  have h0 := hf 0
  have h1 := hf 12
  have he : (0 : ℤ)%12 = 12%12 := by decide
  rw [← he] at h1
  omega

-- Standard foregrounds. Complement is a selection, not a rotation of seven
-- points into five. State the exact finite membership identity.
def diatonic (p : ℤ) : Prop := p%12 = 0 ∨ p%12 = 2 ∨ p%12 = 4 ∨
  p%12 = 5 ∨ p%12 = 7 ∨ p%12 = 9 ∨ p%12 = 11

def pentatonic (p : ℤ) : Prop := p%12 = 0 ∨ p%12 = 2 ∨ p%12 = 4 ∨
  p%12 = 7 ∨ p%12 = 9

theorem complement_is_rotated_pentatonic (p : ℤ) :
    ¬ diatonic p ↔ pentatonic (p-6) := by
  unfold diatonic pentatonic
  omega

-- Separate data from a view. If the answer factors through the view, the
-- omitted fields are not required by that task; this is a conditional lemma.
theorem view_sufficient {G V R : Type} (view : G → V) (answer : V → R)
    (g h : G) (hv : view g = view h) : answer (view g) = answer (view h) := by
  rw [hv]

-- The prior arbitrary local-block theorem is reused, not counted as a new
-- computational finding. It supports the align/operate/realize distinction.
theorem local_block (a : Int) (fs : List (Int → Int)) (s : Int) :
    MusicalCoordinates.V42.runCoupled a fs s = MusicalCoordinates.V42.toStar a (MusicalCoordinates.V42.runLocal fs (MusicalCoordinates.V42.toPlanet a s)) :=
  MusicalCoordinates.V42.coupled_equals_retained a fs s

end MusicalCoordinates.V77
