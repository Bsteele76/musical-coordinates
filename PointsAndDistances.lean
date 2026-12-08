import Mathlib

/-!
# Points and signed distances (P1)

These statements use registered integer semitone locations, not a cyclic
pitch-class shortest-path convention.  They make no learning-speed claims.
-/

namespace MusicalCoordinates

/-- The signed chromatic displacement from registered pitch `a` to `b`. -/
def registeredDelta (a b : Int) : Int := b - a

/-- Concatenating journeys from a to b and from b to c adds displacements. -/
theorem registered_delta_compose (a b c : Int) :
    registeredDelta a b + registeredDelta b c = registeredDelta a c := by
  unfold registeredDelta
  omega

/-- Reversing a journey reverses its sign. -/
theorem registered_delta_reverse (a b : Int) :
    registeredDelta b a = - registeredDelta a b := by
  unfold registeredDelta
  omega

/-- A uniform registered transposition leaves a measured distance unchanged. -/
theorem registered_delta_transpose (a b t : Int) :
    registeredDelta (a + t) (b + t) = registeredDelta a b := by
  unfold registeredDelta
  omega

/-- Coordinate frame tags prevent accidentally adding unlike step units. -/
inductive DistanceFrame where
  | chromatic | solfa7 | pent5
  deriving DecidableEq, Repr

structure TypedDistance (f : DistanceFrame) where
  amount : Int
  deriving Repr

/-- Signed distances can be composed only inside the same frame. -/
def composeDistance {f : DistanceFrame}
    (a b : TypedDistance f) : TypedDistance f :=
  ⟨a.amount + b.amount⟩

/-- Composition is associative inside a chosen frame. -/
theorem typed_distance_associative {f : DistanceFrame}
    (a b c : TypedDistance f) :
    (composeDistance (composeDistance a b) c).amount =
      (composeDistance a (composeDistance b c)).amount := by
  exact Int.add_assoc a.amount b.amount c.amount

end MusicalCoordinates
