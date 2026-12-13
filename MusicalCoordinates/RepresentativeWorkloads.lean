import Mathlib
import MusicalCoordinates.DescriptiveKnowledge

/-! v0.65. Registered ordered pitch lists; timing and other metadata can be
carried independently. These lemmas do not certify the Python corpus or costs. -/
namespace MusicalCoordinates.V65

def render (a : Int) (ps : List Int) : List Int := ps.map (fun p => a + p)
def capture (a : Int) (ps : List Int) : List Int := ps.map (fun p => p - a)

theorem capture_render (a : Int) (ps : List Int) :
    capture a (render a ps) = ps := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    change (a + p - a) :: capture a (render a ps) = p :: ps
    have hp : a + p - a = p := by omega
    rw [hp, ih]

theorem render_capture (a : Int) (ps : List Int) :
    render a (capture a ps) = ps := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    change (a + (p - a)) :: render a (capture a ps) = p :: ps
    have hp : a + (p - a) = p := by omega
    rw [hp, ih]

theorem active_transpose (a d : Int) (ps : List Int) :
    render (a + d) ps = (render a ps).map (fun p => p + d) := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    change (a + d + p) :: render (a + d) ps = (a + p + d) :: (render a ps).map (fun p => p + d)
    have hp : a + d + p = a + p + d := by omega
    rw [hp, ih]

theorem passive_reframe (a b : Int) (ps : List Int) :
    render b (capture b (render a ps)) = render a ps := by
  exact render_capture b (render a ps)

theorem interval_invariant (a p q : Int) : (a + q) - (a + p) = q - p := by
  omega

theorem render_injective (a : Int) : Function.Injective (render a) := by
  intro p q h
  have hc := congrArg (capture a) h
  rw [capture_render, capture_render] at hc
  exact hc

theorem metadata_preserved {M : Type} (a : Int) (ps : List Int) (m : M) :
    (capture a (render a ps), m) = (ps, m) := by
  rw [capture_render]

theorem classifier_preserved {L : Type} (f : List Int → L) (a : Int) (ps : List Int) :
    f (capture a (render a ps)) = f ps := by
  rw [capture_render]

theorem weighted_two_resource (x y a b u v : Nat) (hx : x ≤ a) (hy : y ≤ b) :
    u*x + v*y ≤ u*a + v*b := by
  have h1 := Nat.mul_le_mul_left u hx
  have h2 := Nat.mul_le_mul_left v hy
  omega

end MusicalCoordinates.V65
