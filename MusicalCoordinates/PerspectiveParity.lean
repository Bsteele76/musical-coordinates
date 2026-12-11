import MusicalCoordinates.PerspectiveCompleteness
import Mathlib

/-!
# Research v0.28 — Equal-information construction-perspective comparison

Theorems address typed, explicitly defined representations. A conventional
chord name may be adequate for pitch-only tasks; it does not, *by itself*,
recover an arbitrarily selected construction viewpoint when two viewpoints
have identical sounding pitches. Conventional systems CAN add annotations,
and a numerical relative control can use the very same coordinate data.

This file does not formalize the user's still-unresolved historical suffix
`034`, chord slash notation, listening psychology, or full lexical Python
parsers of chord names. Costs below are CONDITIONAL algebraic cost models.
-/

namespace MusicalCoordinates
namespace V28

open V27

/-- Information required by Task V: collection, independently selected
modal home, and the complete declared construction viewpoint/offsets. -/
structure TaskEvent where
  collection : PitchClass
  modalHome : Fin 7
  construction : ContinentalConstruction
  deriving DecidableEq

/-- Projection to pitch content, which deliberately drops the perspective. -/
def notes (e : TaskEvent) : List PitchClass :=
  soundConstruction e.collection e.construction

/-- A canonical typed coordinate record. In the Python study, its lexical
form uses a point letter; a numerical relative control uses a digit. -/
structure CoordinateRecord where
  collection : PitchClass
  modalHome : Fin 7
  construction : ContinentalConstruction
  deriving DecidableEq

def coordinateEncode (e : TaskEvent) : CoordinateRecord :=
  ⟨e.collection, e.modalHome, e.construction⟩

def coordinateDecode (r : CoordinateRecord) : TaskEvent :=
  ⟨r.collection, r.modalHome, r.construction⟩

/-- Required perspective information is fully round-tripped. -/
theorem coordinate_roundtrip (e : TaskEvent) :
    coordinateDecode (coordinateEncode e) = e := by
  cases e
  rfl

/-- The selected viewpoint survives decoding; it is not reconstructed from
sound alone. -/
theorem coordinate_keeps_viewpoint (e : TaskEvent) :
    (coordinateDecode (coordinateEncode e)).construction = e.construction := by
  cases e
  rfl

/-- The sounding projection remains unchanged after a full-information
encode/decode cycle. -/
theorem coordinate_keeps_notes (e : TaskEvent) :
    notes (coordinateDecode (coordinateEncode e)) = notes e := by
  cases e
  rfl

/-- FIRST chord pitch in these finite comparator events. For empty offsets,
this auxiliary convention defaults to the measuring origin. This is not a
complete general-purpose definition of a conventional harmonic root. -/
def declaredFirstPitch (e : TaskEvent) : PitchClass :=
  match e.construction.offsets with
  | [] => e.collection + continentOffset e.construction.viewpoint
  | d :: _ => e.collection +
      continentOffset (advanceContinent e.construction.viewpoint d)

/-- The degree, relative to the selected collection, of the first pitch. -/
def declaredFirstDegree (e : TaskEvent) : Fin 7 :=
  match e.construction.offsets with
  | [] => e.construction.viewpoint
  | d :: _ => advanceContinent e.construction.viewpoint d

/-- Model of an extended absolute-pitch descriptor carrying all Task V
coordinate metadata. The Python benchmark additionally prints a chord
quality; the present Lean model verifies the first-note label and metadata. -/
structure DecoratedAbsolute where
  firstPitch : PitchClass
  metadata : CoordinateRecord
  deriving DecidableEq

def absoluteEncode (e : TaskEvent) : DecoratedAbsolute :=
  ⟨declaredFirstPitch e, coordinateEncode e⟩

def absoluteDecode (r : DecoratedAbsolute) : TaskEvent :=
  coordinateDecode r.metadata

/-- A conventional-inspired representation can preserve the complete typed
perspective when it is deliberately accompanied by metadata. -/
theorem absolute_roundtrip (e : TaskEvent) :
    absoluteDecode (absoluteEncode e) = e := by
  cases e
  rfl

/-- The redundant first-pitch label agrees with the retained construction. -/
theorem absolute_prefix_sound (e : TaskEvent) :
    (absoluteEncode e).firstPitch =
      declaredFirstPitch (absoluteDecode (absoluteEncode e)) := by
  cases e
  rfl

/-- Roman-degree-like comparator WITH explicit construction metadata.
This does not assert any particular historical Roman numeral grammar. -/
structure DecoratedRelativeDegree where
  firstDegree : Fin 7
  metadata : CoordinateRecord
  deriving DecidableEq

def relativeDegreeEncode (e : TaskEvent) : DecoratedRelativeDegree :=
  ⟨declaredFirstDegree e, coordinateEncode e⟩

def relativeDegreeDecode (r : DecoratedRelativeDegree) : TaskEvent :=
  coordinateDecode r.metadata

theorem relative_degree_roundtrip (e : TaskEvent) :
    relativeDegreeDecode (relativeDegreeEncode e) = e := by
  cases e
  rfl

theorem relative_degree_prefix_sound (e : TaskEvent) :
    (relativeDegreeEncode e).firstDegree =
      declaredFirstDegree (relativeDegreeDecode (relativeDegreeEncode e)) := by
  cases e
  rfl

/-- There cannot be a function which reconstructs EVERY author-declared
construction from ONLY its sounded pitches in C-reference (pitch 0). Two
different source perspectives may yield the identical list of pitch classes.
This applies equally to ANY pitch-only encoding, not specifically traditional
music theory. -/
theorem no_universal_inverse_from_sounding_notes :
    ¬ ∃ (recover : List PitchClass → ContinentalConstruction),
      ∀ c : ContinentalConstruction,
        recover (soundConstruction 0 c) = c := by
  rintro ⟨recover, h⟩
  apply perspectives_are_distinct
  calc
    doView = recover (soundConstruction 0 doView) := (h doView).symm
    _ = recover (soundConstruction 0 miView) := by
      rw [perspectives_same_sounding_C]
    _ = miView := h miView

/-- Conditional printed-length model: when a chord label is ADDED to
already sufficient frame/view data, it cannot reduce the concatenated length.
It does not compare optimal encodings or cognitive effort. -/
def metadataCost (frameChars perspectiveChars : Nat) : Nat :=
  frameChars + perspectiveChars

def decoratedCost (labelChars frameChars perspectiveChars : Nat) : Nat :=
  labelChars + frameChars + perspectiveChars

theorem appended_label_overhead (labelChars frameChars perspectiveChars : Nat) :
    decoratedCost labelChars frameChars perspectiveChars =
      metadataCost frameChars perspectiveChars + labelChars := by
  unfold decoratedCost metadataCost
  omega

theorem adding_explicit_label_cannot_shorten_in_this_grammar
    (labelChars frameChars perspectiveChars : Nat) :
    metadataCost frameChars perspectiveChars ≤
      decoratedCost labelChars frameChars perspectiveChars := by
  unfold decoratedCost metadataCost
  omega

/-- A fair optimized numerical relative control may use the SAME number of
characters as the point-letter notation when both origin IDs take one glyph.
This is a conditional equal-width result, not a universal efficiency ranking. -/
def pointLetterCost (frameChars offsetsChars : Nat) : Nat :=
  frameChars + 1 + offsetsChars

def numericRelativeCost (frameChars offsetsChars : Nat) : Nat :=
  frameChars + 1 + offsetsChars

theorem one_character_origins_tie (frameChars offsetsChars : Nat) :
    pointLetterCost frameChars offsetsChars =
      numericRelativeCost frameChars offsetsChars := by
  rfl

end V28
end MusicalCoordinates
