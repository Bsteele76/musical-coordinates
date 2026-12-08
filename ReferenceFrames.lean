import MusicalCoordinates.Addresses

/-!
# Coordinate-reference and center metadata independence

An explicit mode center changes how a note functions, but does not
change what a permanent coordinate denotes in a fixed collection origin.
-/

namespace MusicalCoordinates

structure SolfaContext where
  origin : PitchClass
  modeCenter : Fin 7

structure PentContext where
  origin : PitchClass
  modeCenter : Fin 5

/-- The mode center has no role in pitch-class decoding of fixed addresses. -/
def interpretSolfa (ctx : SolfaContext) (a : Fin 12) : PitchClass :=
  solfaDecode ctx.origin a

def interpretPent (ctx : PentContext) (a : Fin 12) : PitchClass :=
  pentDecode ctx.origin a

theorem solfa_center_independent (ctx : SolfaContext)
    (newCenter : Fin 7) (a : Fin 12) :
    interpretSolfa { ctx with modeCenter := newCenter } a =
      interpretSolfa ctx a := by
  rfl

theorem pent_center_independent (ctx : PentContext)
    (newCenter : Fin 5) (a : Fin 12) :
    interpretPent { ctx with modeCenter := newCenter } a =
      interpretPent ctx a := by
  rfl

end MusicalCoordinates
