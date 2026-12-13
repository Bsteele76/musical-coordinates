import Mathlib
import MusicalCoordinates.ReferenceFrameLocality

/-! v0.62: independent comparison of integer coordinates inspired by the
published Prismriver classical pitch and interval definitions. This module
is not an import or a verification of Prismriver. The arbitrary function F
represents the natural-note semitone coordinate. Spelling is retained. -/
namespace MusicalCoordinates
namespace V62

abbrev Spelled := Int × Int
abbrev Displacement := Int × Int

def flatten (f : Int → Int) (p : Spelled) : Spelled :=
  (p.1, f p.1 + p.2)

def unflatten (f : Int → Int) (p : Spelled) : Spelled :=
  (p.1, p.2 - f p.1)

def actSpelled (f : Int → Int) (p : Spelled) (i : Displacement) : Spelled :=
  (p.1 + i.1, p.2 + i.2 - (f (p.1 + i.1) - f p.1))

def actFlat (p : Spelled) (i : Displacement) : Spelled :=
  (p.1 + i.1, p.2 + i.2)

def combine (i j : Displacement) : Displacement :=
  (i.1 + j.1, i.2 + j.2)

theorem unflatten_flatten (f : Int → Int) (p : Spelled) :
    unflatten f (flatten f p) = p := by
  rcases p with ⟨n,a⟩
  change (n, f n + a - f n) = (n,a)
  have h : f n + a - f n = a := by omega
  rw [h]

theorem flatten_unflatten (f : Int → Int) (p : Spelled) :
    flatten f (unflatten f p) = p := by
  rcases p with ⟨n,s⟩
  change (n, f n + (s - f n)) = (n,s)
  have h : f n + (s - f n) = s := by omega
  rw [h]

theorem flatten_injective (f : Int → Int) : Function.Injective (flatten f) := by
  intro p q h
  have hh := congrArg (unflatten f) h
  simpa only [unflatten_flatten] using hh

theorem action_transport (f : Int → Int) (p : Spelled) (i : Displacement) :
    flatten f (actSpelled f p i) = actFlat (flatten f p) i := by
  rcases p with ⟨n,a⟩
  rcases i with ⟨k,s⟩
  change (n+k, f (n+k) + (a+s-(f (n+k)-f n))) = (n+k, f n+a+s)
  have h : f (n+k) + (a+s-(f (n+k)-f n)) = f n+a+s := by omega
  rw [h]

theorem exact_spelling_recovery (f : Int → Int) (p : Spelled) (i : Displacement) :
    unflatten f (actFlat (flatten f p) i) = actSpelled f p i := by
  rw [← action_transport, unflatten_flatten]

theorem compose_flat (p : Spelled) (i j : Displacement) :
    actFlat (actFlat p i) j = actFlat p (combine i j) := by
  rcases p with ⟨n,a⟩
  rcases i with ⟨k,s⟩
  rcases j with ⟨l,t⟩
  change (n+k+l,a+s+t) = (n+(k+l),a+(s+t))
  rw [Int.add_assoc n k l, Int.add_assoc a s t]

theorem compose_spelled (f : Int → Int) (p : Spelled) (i j : Displacement) :
    actSpelled f (actSpelled f p i) j = actSpelled f p (combine i j) := by
  apply flatten_injective f
  simp only [action_transport, compose_flat]

theorem signed_projection (i j : Displacement) :
    (combine i j).2 = i.2 + j.2 := rfl

theorem sounding_projection (f : Int → Int) (p : Spelled) (i : Displacement) :
    (flatten f (actSpelled f p i)).2 = (flatten f p).2 + i.2 := by
  exact congrArg Prod.snd (action_transport f p i)

-- Equal sounding projection cannot guarantee equal written identity.
theorem spelling_collision (f : Int → Int) :
    (flatten f (0, 0)).2 = (flatten f (1, f 0 - f 1)).2 := by
  change f 0 + 0 = f 1 + (f 0 - f 1)
  omega

theorem spelling_collision_distinct (f : Int → Int) :
    ((0, 0) : Int × Int) ≠ (1, f 0 - f 1) := by
  intro h
  have hh := congrArg Prod.fst h
  change (0 : Int) = 1 at hh
  omega

-- Context is a separate input. The same sounding point admits different
-- local coordinates; conversely an active translation leaves local identity.
theorem context_not_recovered (s a b : Int) (h : a ≠ b) :
    V42.toPlanet a s ≠ V42.toPlanet b s := by
  unfold V42.toPlanet
  omega

theorem local_translation_invariant (a p d : Int) :
    V42.toPlanet (a+d) (V42.toStar a p+d) = p := by
  unfold V42.toPlanet V42.toStar
  omega

end V62
end MusicalCoordinates
