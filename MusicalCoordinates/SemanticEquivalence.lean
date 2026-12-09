import MusicalCoordinates.PentatonicRotation

/-!
# Semantic equivalence for the standard seven-point diatonic chord family

Information tiers must not be conflated:
* P: root-ordered pitch-class sequence (no exact MIDI register or rhythm).
* S: declared parent collection, root, and standard regular-stack size.
* I: the author's *chosen construction instruction*; this may not be
  reconstructible from sounding pitch classes.

The positive theorems below are restricted to seven diatonic roots and two
constructions: a regular +2-point triad (two jumps) and seventh (three jumps).
They do not claim general equivalence of arbitrary chord grammars.

No noncomputable axioms, `sorry`, `admit`, `native_decide`, or trusted external
numerical observations are used. Finite theorems are proved by `decide`, with
Lean's kernel checking the produced proof once this module builds.
-/

namespace MusicalCoordinates

/-- S7 primary-point offsets repeated cyclically, without register. -/
def s7OffsetAt (i : Nat) : PitchClass :=
  match i % 7 with
  | 0 => 0
  | 1 => 2
  | 2 => 4
  | 3 => 5
  | 4 => 7
  | 5 => 9
  | _ => 11

/-- Two +2-step jumps give three tones; three give four tones. -/
def coordinateChordPitches
    (origin : PitchClass) (root : Fin 7) (seventh : Bool) :
    List PitchClass :=
  let tone := fun j : Nat => origin + s7OffsetAt (root.val + 2*j)
  if seventh then [tone 0, tone 1, tone 2, tone 3]
  else [tone 0, tone 1, tone 2]

/-- Quality templates are an independent conventional interpretation,
    not computed by traversing the S7 offsets. -/
inductive StandardQuality where
  | majorTriad
  | minorTriad
  | diminishedTriad
  | majorSeventh
  | minorSeventh
  | dominantSeventh
  | halfDiminishedSeventh
  deriving DecidableEq, Repr

/-- In the major parent collection, the standard diatonic qualities. -/
def qualityFor (root : Fin 7) (seventh : Bool) : StandardQuality :=
  match root.val, seventh with
  | 0, false => .majorTriad
  | 1, false => .minorTriad
  | 2, false => .minorTriad
  | 3, false => .majorTriad
  | 4, false => .majorTriad
  | 5, false => .minorTriad
  | _, false => .diminishedTriad
  | 0, true => .majorSeventh
  | 1, true => .minorSeventh
  | 2, true => .minorSeventh
  | 3, true => .majorSeventh
  | 4, true => .dominantSeventh
  | 5, true => .minorSeventh
  | _, true => .halfDiminishedSeventh

/-- Chromatic intervals above a chord root in a quality-template encoding. -/
def qualityIntervals : StandardQuality → List PitchClass
  | .majorTriad           => [0, 4, 7]
  | .minorTriad           => [0, 3, 7]
  | .diminishedTriad      => [0, 3, 6]
  | .majorSeventh         => [0, 4, 7, 11]
  | .minorSeventh         => [0, 3, 7, 10]
  | .dominantSeventh      => [0, 4, 7, 10]
  | .halfDiminishedSeventh => [0, 3, 6, 10]

/-- Conventional rooted-quality decoding, under the same parent collection. -/
def conventionalChordPitches
    (origin : PitchClass) (root : Fin 7) (seventh : Bool) :
    List PitchClass :=
  let absoluteRoot := origin + s7OffsetAt root.val
  (qualityIntervals (qualityFor root seventh)).map
    (fun d => absoluteRoot + d)

set_option maxRecDepth 6000
set_option maxHeartbeats 3000000

/-- Exact root-ordered pitch-class parity for all 12 x 7 x 2 = 168
    standard cases, not merely equal character-count rows. -/
theorem standard_chord_pitch_parity :
    ∀ origin : PitchClass, ∀ root : Fin 7, ∀ seventh : Bool,
      coordinateChordPitches origin root seventh =
        conventionalChordPitches origin root seventh := by
  decide

/-- The meaning of `62` in the C-collection parent is A-C-E. -/
theorem example_la_triad :
    coordinateChordPitches 0 ⟨5, by decide⟩ false = [9, 0, 4] := by
  decide

/-- The meaning of `53` in the C-collection parent is G-B-D-F. -/
theorem example_sol_seventh :
    coordinateChordPitches 0 ⟨4, by decide⟩ true = [7, 11, 2, 5] := by
  decide

/-- The full standard-family meaning, including the collection metadata. -/
structure StandardChordMeaning where
  collection : PitchClass
  rootPoint : Fin 7
  seventh : Bool
  deriving DecidableEq, Repr

/-- A conventional label that INCLUDES a declared parent collection.
    An unframed `Dm` label does not contain this information by itself. -/
structure ContextualQualityLabel where
  collection : PitchClass
  absoluteRoot : PitchClass
  quality : StandardQuality
  deriving DecidableEq, Repr

def encodeContextualQuality (m : StandardChordMeaning) :
    ContextualQualityLabel :=
  ⟨m.collection, m.collection + s7OffsetAt m.rootPoint.val,
    qualityFor m.rootPoint m.seventh⟩

/-- Interpret a *transmitted* contextual quality label using only its
    absolute root and conventional interval template. The parent-collection
    header remains available as semantic metadata, not a hidden pitch input. -/
def decodeContextualQualityPitches (q : ContextualQualityLabel) :
    List PitchClass :=
  (qualityIntervals q.quality).map (fun interval => q.absoluteRoot + interval)

/-- The actual encoded conventional chord label reconstructs precisely the
    same root-ordered pitch-class sequence as the relative S7 stack. -/
theorem encoded_quality_sound_for_standard_cases :
    ∀ origin : PitchClass, ∀ root : Fin 7, ∀ seventh : Bool,
      decodeContextualQualityPitches
        (encodeContextualQuality ⟨origin, root, seventh⟩) =
        coordinateChordPitches origin root seventh := by
  decide

/-- The 7 parent primary-point offsets are distinct modulo twelve. -/
theorem s7_primary_injective :
    Function.Injective (fun r : Fin 7 => s7OffsetAt r.val) := by
  decide

/-- The conventional quality class identifies triad versus seventh
    within this precisely defined seven-class grammar. -/
def isSeventhQuality : StandardQuality → Bool
  | .majorTriad => false
  | .minorTriad => false
  | .diminishedTriad => false
  | .majorSeventh => true
  | .minorSeventh => true
  | .dominantSeventh => true
  | .halfDiminishedSeventh => true

theorem quality_encodes_size :
    ∀ (r : Fin 7) (seventh : Bool),
      isSeventhQuality (qualityFor r seventh) = seventh := by
  decide

/-- Under a shared parent-collection header, conventional root+quality
    labels are injective on the 168 standard chord meanings.
    Thus no information in (collection, diatonic root, stack size) is lost. -/
theorem contextual_quality_is_injective :
    Function.Injective encodeContextualQuality := by
  intro m n h
  cases m with
  | mk k r e =>
    cases n with
    | mk k' r' e' =>
      have hk : k = k' :=
        congrArg ContextualQualityLabel.collection h
      have hp : k + s7OffsetAt r.val = k' + s7OffsetAt r'.val :=
        congrArg ContextualQualityLabel.absoluteRoot h
      have hq : qualityFor r e = qualityFor r' e' :=
        congrArg ContextualQualityLabel.quality h
      subst k'
      have hOffsets : s7OffsetAt r.val = s7OffsetAt r'.val :=
        add_left_cancel hp
      have hr : r = r' := s7_primary_injective hOffsets
      subst r'
      have he : e = e' := by
        have hs := congrArg isSeventhQuality hq
        simpa only [quality_encodes_size] using hs
      subst e'
      rfl

/-- Each valid conventional encoding has EXACTLY one standard meaning.
    This is an inverse-on-the-image theorem, not a promise that every
    possible conventional chord symbol belongs to this restricted grammar. -/
theorem contextual_quality_unique_preimage (m : StandardChordMeaning) :
    ∃! n : StandardChordMeaning,
      encodeContextualQuality n = encodeContextualQuality m := by
  refine ⟨m, rfl, ?_⟩
  intro n hn
  exact contextual_quality_is_injective hn

/-- Dropping the collection header loses full contextual information:
    D-minor triad is point Re in C major but point La in F major. -/
def unframedQuality (m : StandardChordMeaning) :
    PitchClass × StandardQuality :=
  (m.collection + s7OffsetAt m.rootPoint.val,
    qualityFor m.rootPoint m.seventh)

def dMinorInC : StandardChordMeaning :=
  ⟨0, ⟨1, by decide⟩, false⟩

def dMinorInF : StandardChordMeaning :=
  ⟨5, ⟨5, by decide⟩, false⟩

theorem dminor_same_bare_label :
    unframedQuality dMinorInC = unframedQuality dMinorInF := by
  decide

theorem dminor_different_contexts :
    dMinorInC ≠ dMinorInF := by
  decide

theorem unframed_quality_loses_context :
    ¬ Function.Injective unframedQuality := by
  intro h
  exact dminor_different_contexts (h dminor_same_bare_label)

/-- Two deliberately different authored operations can have the SAME
    root-ordered pitch classes. This is not a proposed new canonical grammar:
    it is a precise warning about recovering construction intent from sound. -/
inductive AuthorConstruction where
  | raiseMiddleOfLaStack
  | transplantMajorShapeToLa
  deriving DecidableEq, Repr

def authoredPitchClasses : AuthorConstruction → List PitchClass
  | .raiseMiddleOfLaStack =>
      [s7OffsetAt 5, s7OffsetAt 7 + 1, s7OffsetAt 9]
  | .transplantMajorShapeToLa =>
      (qualityIntervals .majorTriad).map (fun d => (9 : PitchClass) + d)

theorem different_constructions_same_pitches :
    authoredPitchClasses .raiseMiddleOfLaStack =
      authoredPitchClasses .transplantMajorShapeToLa := by
  decide

theorem sounding_pitches_do_not_reveal_author_intent :
    ¬ Function.Injective authoredPitchClasses := by
  intro h
  have impossible : AuthorConstruction.raiseMiddleOfLaStack =
      AuthorConstruction.transplantMajorShapeToLa :=
    h different_constructions_same_pitches
  cases impossible

end MusicalCoordinates
