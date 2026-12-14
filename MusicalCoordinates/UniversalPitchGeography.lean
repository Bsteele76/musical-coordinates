import Mathlib
import MusicalCoordinates.GenerativeGeometry

/-! v0.84: explicit two-frame model and finite axis criterion. -/
namespace MusicalCoordinates.V84

-- Undirected interval representatives 1 through 6.
def fullCycleAxes : List Nat := (List.range 7).filter (fun s => Nat.gcd 12 s == 1)

theorem full_cycle_axes : fullCycleAxes = [1, 5] := by decide

def registered (a x y : ℤ) : ℤ := a + x + 5*y

theorem horizontal_register (a x y : ℤ) :
    registered a (x+12) y = registered a x y + 12 := by
  unfold registered
  ring

theorem vertical_register (a x y : ℤ) :
    registered a x (y+12) = registered a x y + 60 := by
  unfold registered
  ring

theorem translated_alignment (a x y u v : ℤ) :
    registered a (x+u) (y+v) = registered (a+u+5*v) x y := by
  unfold registered
  ring

theorem same_pitch_alias (a x y k : ℤ) :
    registered a (x+5*k) (y-k) = registered a x y := by
  unfold registered
  ring

theorem local_frame_independence (a b p q : ℤ) :
    (a+q)-(a+p) = (b+q)-(b+p) := by ring

theorem home_distance_change (p h k : ℤ) : p-k = (p-h)+(h-k) := by ring

theorem tonnetz_pitch_map (a u v : ℤ) :
    registered a (4*u+2*v) v = a+4*u+7*v := by
  unfold registered
  ring

theorem physical_string_map (a openPitch row fret : ℤ) :
    registered a (fret+openPitch-a-5*row) row = openPitch+fret := by
  unfold registered
  ring

theorem physical_keyboard_map (a key : ℤ) : registered a (key-a) 0 = key := by
  unfold registered
  ring

end MusicalCoordinates.V84
