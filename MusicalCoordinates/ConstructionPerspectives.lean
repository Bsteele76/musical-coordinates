import MusicalCoordinates.ExpressiveCompleteness

/-!
# v0.9: construction perspectives are distinct from sounding pitch classes

A source-point-shape instruction has an actual interpretation: take the
root-position +2-point triad from a nominated source point of the major-parent
seven-point landscape; translate its chromatic offsets to a target root.

Consequently, Ionian and Lydian sources can give identical sounding major
triads while remaining DIFFERENT author-declared construction instructions.

This module proves precise, restricted results: 7 triad templates; borrowed
root-position triads; a semantic-collision theorem; and full-message
round-trips when the construction choice is explicitly carried. It does NOT
formalize every imaginable composition method, exact voicing, or compare
human learning. No unchecked proof shortcuts are used.
-/

namespace MusicalCoordinates
namespace V09

/-- Root-position diatonic +2-point triad copied from `sourcePoint` and
    translated to an independently chosen absolute sounding root. -/
def borrowedTriad (targetRoot : PitchClass) (sourcePoint : Fin 7) :
    List PitchClass :=
  let originalRoot := s7OffsetAt sourcePoint.val
  ([0, 2, 4] : List Nat).map
    (fun step => targetRoot +
      (s7OffsetAt (sourcePoint.val + step) - originalRoot))

/-- An independent quality-based interpretation of a major root-position triad. -/
def conventionalMajorTriad (targetRoot : PitchClass) : List PitchClass :=
  [targetRoot, targetRoot + 4, targetRoot + 7]

/-- Both borrowed Ionian and borrowed Lydian triad shapes sound major. -/
theorem borrowed_ionian_major :
    ∀ root : PitchClass,
      borrowedTriad root (0 : Fin 7) = conventionalMajorTriad root := by
  decide

theorem borrowed_lydian_major :
    ∀ root : PitchClass,
      borrowedTriad root (3 : Fin 7) = conventionalMajorTriad root := by
  decide

/-- The distinct construction sources produce the same sounding chord. -/
theorem two_sources_same_sound (root : PitchClass) :
    borrowedTriad root (0 : Fin 7) = borrowedTriad root (3 : Fin 7) := by
  calc
    borrowedTriad root (0 : Fin 7) = conventionalMajorTriad root :=
      borrowed_ionian_major root
    _ = borrowedTriad root (3 : Fin 7) :=
      (borrowed_lydian_major root).symm

/-- The seven diatonic triad templates cover only three chromatic qualities;
    several source points select the same quality. -/
theorem seven_source_shape_classes :
    ∀ source : Fin 7, borrowedTriad 0 source =
      if source.val = 6 then ([0, 3, 6] : List PitchClass)
      else if source.val = 0 ∨ source.val = 3 ∨ source.val = 4
           then ([0, 4, 7] : List PitchClass)
           else ([0, 3, 7] : List PitchClass) := by
  decide

/-- A complete finite event meaning includes the claimed construction source,
    rather than trying to infer it from the sounding pitches. -/
structure PerspectiveMeaning where
  collection : PitchClass
  modalCenter : Fin 7
  root : PitchClass
  sourcePoint : Fin 7
  onsetTick : Nat
  deriving DecidableEq

/-- The same meaning expressed with a root coordinate relative to collection. -/
structure PerspectiveMessage where
  collection : PitchClass
  modalCenter : Fin 7
  rootOffset : PitchClass
  sourcePoint : Fin 7
  onsetTick : Nat
  deriving DecidableEq

def encode (m : PerspectiveMeaning) : PerspectiveMessage :=
  ⟨m.collection, m.modalCenter, m.root - m.collection,
   m.sourcePoint, m.onsetTick⟩

def decode (m : PerspectiveMessage) : PerspectiveMeaning :=
  ⟨m.collection, m.modalCenter, m.collection + m.rootOffset,
   m.sourcePoint, m.onsetTick⟩

/-- The complete instruction and all contextual fields survive. -/
theorem decode_encode (m : PerspectiveMeaning) : decode (encode m) = m := by
  cases m with
  | mk collection modalCenter root sourcePoint onsetTick =>
    change PerspectiveMeaning.mk collection modalCenter
      (collection + (root - collection)) sourcePoint onsetTick =
        PerspectiveMeaning.mk collection modalCenter root sourcePoint onsetTick
    have h : collection + (root - collection) = root := by ring
    simp only [h]

theorem encode_decode (m : PerspectiveMessage) : encode (decode m) = m := by
  cases m with
  | mk collection modalCenter rootOffset sourcePoint onsetTick =>
    change PerspectiveMessage.mk collection modalCenter
      ((collection + rootOffset) - collection) sourcePoint onsetTick =
        PerspectiveMessage.mk collection modalCenter rootOffset sourcePoint onsetTick
    have h : (collection + rootOffset) - collection = rootOffset := by ring
    simp only [h]

theorem full_meaning_injective : Function.Injective encode := by
  intro x y h
  have hd := congrArg decode h
  simpa only [decode_encode] using hd

/-- The note-only projection discards collection, modal center, source-point
    construction intent and onset. This is a *model* of note-only labels. -/
def pitchProjection (m : PerspectiveMeaning) : PitchClass × List PitchClass :=
  (m.root, borrowedTriad m.root m.sourcePoint)

/-- Two concrete full meanings differ only in their source-point perspective. -/
def ionianIntent : PerspectiveMeaning := ⟨0, 5, 9, 0, 120⟩
def lydianIntent : PerspectiveMeaning := ⟨0, 5, 9, 3, 120⟩

theorem intents_differ : ionianIntent ≠ lydianIntent := by decide

theorem pitches_coincide :
    pitchProjection ionianIntent = pitchProjection lydianIntent := by
  decide

/-- No decoder of a note-only label can recover both distinct intentions. -/
theorem no_two_intent_recoveries :
    ¬ ∃ recover : (PitchClass × List PitchClass) → PerspectiveMeaning,
      recover (pitchProjection ionianIntent) = ionianIntent ∧
      recover (pitchProjection lydianIntent) = lydianIntent := by
  rintro ⟨recover, hI, hL⟩
  apply intents_differ
  calc
    ionianIntent = recover (pitchProjection ionianIntent) := hI.symm
    _ = recover (pitchProjection lydianIntent) := congrArg recover pitches_coincide
    _ = lydianIntent := hL

/-- Distinguish expressiveness from mere shortness: this particular projection
    cannot be an injective encoding of full construction meaning. -/
theorem pitch_projection_not_injective : ¬ Function.Injective pitchProjection := by
  intro h
  exact intents_differ (h pitches_coincide)

end V09
end MusicalCoordinates
