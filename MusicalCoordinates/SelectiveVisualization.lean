import MusicalCoordinates.TaskInformationSufficiency

/-! Views of retained pitch geometry. Camera coordinates are not extra pitch
 dimensions. Projection is not necessarily invertible; restoration uses the
 retained source. Task sufficiency is conditional on a specified readout. -/
namespace MusicalCoordinates.V80

structure Scene where
  anchor : ℤ
  home : ℤ
  deriving DecidableEq

structure Window where
  x : ℤ
  y : ℤ
  width : ℤ
  height : ℤ
  deriving DecidableEq

def pan (w : Window) (dx dy : ℤ) : Window :=
  { w with x := w.x + dx, y := w.y + dy }

def zoom (w : Window) (width height : ℤ) : Window :=
  { w with width := width, height := height }

def contains (w : Window) (x y : ℤ) : Prop :=
  w.x ≤ x ∧ x < w.x+w.width ∧ w.y ≤ y ∧ y < w.y+w.height

def rotate (g : Scene) (t : ℤ) : Scene := { g with anchor := g.anchor+t }
def rehome (g : Scene) (h : ℤ) : Scene := { g with home := h }
def relativeAt (x y : ℤ) : ℤ := V77.liftPitch x y
def absoluteAt (g : Scene) (x y : ℤ) : ℤ := g.anchor + relativeAt x y

-- Retain a source while changing the camera. No inverse of a lossy view is assumed.
def changeCamera {G C D : Type} (s : G × C) (c : D) : G × D := (s.1,c)

theorem camera_source_unchanged {G C D : Type} (s : G × C) (c : D) :
    (changeCamera s c).1 = s.1 := rfl

theorem camera_round_trip {G C D : Type} (s : G × C) (c : D) :
    changeCamera (changeCamera s c) s.2 = s := by
  cases s
  rfl

theorem restored_readout {G C D R : Type} (s : G × C) (c : D) (read : G → R) :
    read (changeCamera s c).1 = read s.1 := rfl

theorem pan_inverse (w : Window) (dx dy : ℤ) :
    pan (pan w dx dy) (-dx) (-dy) = w := by
  cases w
  simp [pan, add_assoc]

theorem pan_composition (w : Window) (dx dy ex ey : ℤ) :
    pan (pan w dx dy) ex ey = pan w (dx+ex) (dy+ey) := by
  cases w
  simp [pan, add_assoc]

theorem pan_membership (w : Window) (dx dy x y : ℤ) :
    contains (pan w dx dy) (x+dx) (y+dy) ↔ contains w x y := by
  change (w.x+dx ≤ x+dx ∧ x+dx < w.x+dx+w.width ∧
    w.y+dy ≤ y+dy ∧ y+dy < w.y+dy+w.height) ↔ contains w x y
  unfold contains
  omega

theorem zoom_origin (w : Window) (u v : ℤ) :
    (zoom w u v).x = w.x ∧ (zoom w u v).y = w.y := by
  exact ⟨rfl,rfl⟩

theorem zoom_subset (w : Window) (u v x y : ℤ) (hu : u ≤ w.width)
    (hv : v ≤ w.height) (h : contains (zoom w u v) x y) : contains w x y := by
  change w.x ≤ x ∧ x < w.x+u ∧ w.y ≤ y ∧ y < w.y+v at h
  unfold contains
  omega

def localFromAbsolute (g : Scene) (s : ℤ) : ℤ := s-g.anchor

theorem relative_rotation_invariant (g : Scene) (t x y : ℤ) :
    localFromAbsolute (rotate g t) (absoluteAt (rotate g t) x y) = relativeAt x y := by
  unfold localFromAbsolute absoluteAt
  ring

theorem absolute_rotation (g : Scene) (t x y : ℤ) :
    absoluteAt (rotate g t) x y = absoluteAt g x y+t := by
  change (g.anchor+t)+relativeAt x y = (g.anchor+relativeAt x y)+t
  ring

theorem rehome_pitch_invariant (g : Scene) (h x y : ℤ) :
    absoluteAt (rehome g h) x y = absoluteAt g x y := rfl

theorem rotation_home_commute (g : Scene) (t h : ℤ) :
    rotate (rehome g h) t = rehome (rotate g t) h := rfl

theorem local_distance_without_stars (g : Scene) (x y u v : ℤ) :
    absoluteAt g u v - absoluteAt g x y = relativeAt u v - relativeAt x y := by
  unfold absoluteAt
  ring

-- Change chart basis by a horizontal anchor shift; the sounding pitch agrees.
theorem chart_alignment (g : Scene) (x y : ℤ) :
    relativeAt (x+g.anchor) y = absoluteAt g x y := by
  change (x + g.anchor) + 5 * y = g.anchor + (x + 5 * y)
  ring

theorem class_projection_shift (p t : ℤ) : ((p%12)+t)%12 = (p+t)%12 := by omega

theorem registered_tile_shift (x y : ℤ) :
    relativeAt (x+12) (y+12) = relativeAt x y+72 := by
  unfold relativeAt V77.liftPitch
  ring

theorem tile_class_shift (x y : ℤ) :
    relativeAt (x+12) (y+12)%12 = relativeAt x y%12 := by
  rw [registered_tile_shift]
  omega

-- A view can be smaller than the full state while supporting its task.
theorem relative_view_sufficient :
    V79.Sufficient (fun s : ℤ × ℤ × ℤ => (s.1,s.2.1))
      (fun s : ℤ × ℤ × ℤ => (s.2.2+s.2.1)-(s.2.2+s.1)) := by
  refine ⟨fun p => p.2-p.1, ?_⟩
  intro s
  change s.2.1-s.1 = (s.2.2+s.2.1)-(s.2.2+s.1)
  ring

-- Retaining a source is essential: the projected view alone cannot recover register.
theorem hidden_register_not_recoverable :
    ¬ V79.Sufficient (fun p : ℤ => p%12) (fun p : ℤ => p) := by
  apply V79.collision_not_sufficient _ _ 0 12
  · decide
  · decide

end MusicalCoordinates.V80
