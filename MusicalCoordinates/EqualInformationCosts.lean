import MusicalCoordinates.ConstructionPerspectives

/-!
# v0.10 — equal-information comparison, typed proof layer

Two independent, full-information representations are interconvertible.
Both carry collection, modal center, absolute/relative sounding root,
source construction point, onset tick, and the triad/seventh choice.
The relative-root grammar and the absolute-root grammar are independently
implemented as strict Python parsers in v0.10; this Lean file proves the
corresponding *typed* bijections, a collision if source is omitted, and
shared-metadata cost cancellation. It does not verify Python character totals
inside Lean and does not prove universal notational superiority.
-/

namespace MusicalCoordinates
namespace V10

/-- Full chosen construction, with false=triad, true=seventh. -/
structure Meaning where
  earlier : V09.PerspectiveMeaning
  seventh : Bool
  deriving DecidableEq

/-- A coordinate-form event with root displaced from the parent origin. -/
structure RelativeMessage where
  earlier : V09.PerspectiveMessage
  seventh : Bool
  deriving DecidableEq

/-- An independently available conventional-style absolute-root event,
    augmented with *explicit* source intent. These source annotations are not
    an existing universal standard of conventional chord symbols. -/
structure AbsoluteMessage where
  earlier : V09.PerspectiveMeaning
  seventh : Bool
  deriving DecidableEq

def encodeRelative (m : Meaning) : RelativeMessage :=
  ⟨V09.encode m.earlier, m.seventh⟩

def decodeRelative (m : RelativeMessage) : Meaning :=
  ⟨V09.decode m.earlier, m.seventh⟩

def encodeAbsolute (m : Meaning) : AbsoluteMessage :=
  ⟨m.earlier, m.seventh⟩

def decodeAbsolute (m : AbsoluteMessage) : Meaning :=
  ⟨m.earlier, m.seventh⟩

/-- No meaning information is lost in the relative representation. -/
theorem relative_roundtrip (m : Meaning) :
    decodeRelative (encodeRelative m) = m := by
  cases m with
  | mk earlier seventh =>
    simp [encodeRelative, decodeRelative, V09.decode_encode]

theorem relative_reverse_roundtrip (m : RelativeMessage) :
    encodeRelative (decodeRelative m) = m := by
  cases m with
  | mk earlier seventh =>
    simp [encodeRelative, decodeRelative, V09.encode_decode]

/-- An annotated absolute-root representation is likewise reversible. -/
theorem absolute_roundtrip (m : Meaning) :
    decodeAbsolute (encodeAbsolute m) = m := rfl

theorem absolute_reverse_roundtrip (m : AbsoluteMessage) :
    encodeAbsolute (decodeAbsolute m) = m := rfl

theorem relative_encoding_injective : Function.Injective encodeRelative := by
  intro a b h
  have hd := congrArg decodeRelative h
  simpa only [relative_roundtrip] using hd

theorem absolute_encoding_injective : Function.Injective encodeAbsolute := by
  intro a b h
  have hd := congrArg decodeAbsolute h
  simpa only [absolute_roundtrip] using hd

/-- The two representations preserve precisely the same typed meaning. -/
def absoluteToRelative (m : AbsoluteMessage) : RelativeMessage :=
  encodeRelative (decodeAbsolute m)

def relativeToAbsolute (m : RelativeMessage) : AbsoluteMessage :=
  encodeAbsolute (decodeRelative m)

theorem relativeToAbsolute_absoluteToRelative (m : AbsoluteMessage) :
    relativeToAbsolute (absoluteToRelative m) = m := by
  simp [relativeToAbsolute, absoluteToRelative,
        relative_roundtrip, absolute_reverse_roundtrip]

theorem absoluteToRelative_relativeToAbsolute (m : RelativeMessage) :
    absoluteToRelative (relativeToAbsolute m) = m := by
  simp [relativeToAbsolute, absoluteToRelative,
        absolute_roundtrip, relative_reverse_roundtrip]

/-- Under the new seventh flag the same +2-point rule adds a fourth pitch. -/
def borrowedSeventh (root : PitchClass) (sourcePoint : Fin 7) : List PitchClass :=
  let originalRoot := s7OffsetAt sourcePoint.val
  ([0, 2, 4, 6] : List Nat).map
    (fun step => root + (s7OffsetAt (sourcePoint.val + step) - originalRoot))

def sound (m : Meaning) : List PitchClass :=
  if m.seventh then borrowedSeventh m.earlier.root m.earlier.sourcePoint
  else V09.borrowedTriad m.earlier.root m.earlier.sourcePoint

/-- A chord with identical full meaning necessarily has identical sounding notes. -/
theorem same_sound_from_relative_roundtrip (m : Meaning) :
    sound (decodeRelative (encodeRelative m)) = sound m := by
  rw [relative_roundtrip]

theorem same_sound_from_absolute_roundtrip (m : Meaning) :
    sound (decodeAbsolute (encodeAbsolute m)) = sound m := by
  rw [absolute_roundtrip]

/-- Preserving only context, target root, time, chord size and sounding
    pitches may still forget the author-selected source construction. -/
def incompleteProjection (m : Meaning) :
    PitchClass × Fin 7 × PitchClass × Nat × Bool × List PitchClass :=
  (m.earlier.collection, m.earlier.modalCenter, m.earlier.root,
   m.earlier.onsetTick, m.seventh, sound m)

def ionianExample : Meaning := ⟨V09.ionianIntent, false⟩
def lydianExample : Meaning := ⟨V09.lydianIntent, false⟩

theorem examples_differ : ionianExample ≠ lydianExample := by decide

theorem examples_have_same_incomplete_projection :
    incompleteProjection ionianExample = incompleteProjection lydianExample := by
  decide

theorem incomplete_projection_not_injective :
    ¬ Function.Injective incompleteProjection := by
  intro h
  exact examples_differ (h examples_have_same_incomplete_projection)

/-- The same per-event metadata cannot create a character-count win. -/
theorem shared_header_cancels (header coordRoot absoluteRoot : Nat) :
    (header + coordRoot < header + absoluteRoot ↔
       coordRoot < absoluteRoot) ∧
    (header + coordRoot = header + absoluteRoot ↔
       coordRoot = absoluteRoot) := by
  omega

/-- A source tag cannot be treated as a free redundancy if source is part of
    the meaning: the explicit collision above requires a disambiguation. -/
theorem incomplete_cannot_decode_both :
    ¬ ∃ recover :
        (PitchClass × Fin 7 × PitchClass × Nat × Bool × List PitchClass) → Meaning,
        recover (incompleteProjection ionianExample) = ionianExample ∧
        recover (incompleteProjection lydianExample) = lydianExample := by
  rintro ⟨recover, hi, hl⟩
  apply examples_differ
  calc
    ionianExample = recover (incompleteProjection ionianExample) := hi.symm
    _ = recover (incompleteProjection lydianExample) :=
      congrArg recover examples_have_same_incomplete_projection
    _ = lydianExample := hl

end V10
end MusicalCoordinates
