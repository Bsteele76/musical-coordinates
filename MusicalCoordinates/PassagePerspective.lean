import MusicalCoordinates.DualTransformations
import Mathlib

/-!
# Research v0.30 — Passage-level, shared-frame transformations

An event sequence belongs to one passage section with ONE collection
header and an INDEPENDENT modal-home marker. Reframing changes relative
addresses while preserving all sounding notes. Transposing changes the
collection and keeps addresses, thereby transposing the notes.

Theorems are about these typed objects, not a verified proof of the
experimental Python string grammar, a universal cost ranking, or a
claim about compositional intention. No unresolved `034` codes are decoded.
-/

namespace MusicalCoordinates
namespace V30

open V27 V29

/-- One declared collection and modal home may govern MANY note events. -/
structure PassageSection where
  collection : PitchClass
  modalHome : Fin 7
  addresses : List PitchClass
  deriving DecidableEq

/-- The sounding notes are obtained by ONE section's collection frame. -/
def soundSection (s : PassageSection) : List PitchClass :=
  decodeSequence s.collection s.addresses

/-- Passive reframing leaves source pitches fixed but changes their labels. -/
def reframeSection (s : PassageSection) (newCollection : PitchClass) : PassageSection :=
  { s with
      collection := newCollection
      addresses := reframeNotes s.collection newCollection s.addresses }

theorem reframe_section_preserves_pitches (s : PassageSection)
    (newCollection : PitchClass) :
    soundSection (reframeSection s newCollection) = soundSection s := by
  change decodeSequence newCollection
      (reframeNotes s.collection newCollection s.addresses) =
    decodeSequence s.collection s.addresses
  exact reframe_preserves_all_notes s.collection newCollection s.addresses

/-- Active transposition keeps each stored relative address unchanged. -/
def transposeSection (s : PassageSection) (t : PitchClass) : PassageSection :=
  { s with collection := s.collection + t }

theorem transpose_section_moves_pitches (s : PassageSection) (t : PitchClass) :
    soundSection (transposeSection s t) =
      (soundSection s).map (fun p => p + t) := by
  change decodeSequence (s.collection + t) s.addresses =
    (decodeSequence s.collection s.addresses).map (fun p => p + t)
  exact transposition_moves_all_notes s.collection t s.addresses

/-- The modal home is NOT a transposition and is not a chord root. -/
theorem home_change_preserves_section (s : PassageSection) (newHome : Fin 7) :
    soundSection { s with modalHome := newHome } = soundSection s := by
  rfl

/-- A passage comprises multiple sections, each with its own header. -/
abbrev Passage := List PassageSection

def soundPassage (passage : Passage) : List (List PitchClass) :=
  passage.map soundSection

def reframePassage (passage : Passage) (newCollection : PitchClass) : Passage :=
  passage.map (fun section => reframeSection section newCollection)

def transposePassage (passage : Passage) (t : PitchClass) : Passage :=
  passage.map (fun section => transposeSection section t)

/-- Passive reframing preserves ordered sound across a multi-section passage. -/
theorem reframe_passage_preserves_pitches (passage : Passage)
    (newCollection : PitchClass) :
    soundPassage (reframePassage passage newCollection) =
      soundPassage passage := by
  have pointwise :
      (fun s : PassageSection => soundSection (reframeSection s newCollection)) =
      (fun s : PassageSection => soundSection s) := by
    funext s
    exact reframe_section_preserves_pitches s newCollection
  calc
    soundPassage (reframePassage passage newCollection)
        = passage.map (fun s => soundSection (reframeSection s newCollection)) := by
            simp only [soundPassage, reframePassage, List.map_map, Function.comp_def]
    _ = passage.map soundSection :=
          congrArg (fun f : PassageSection → List PitchClass => passage.map f) pointwise
    _ = soundPassage passage := rfl

/-- Transpose each section without rewriting the stored local addresses. -/
theorem transpose_passage_moves_pitches (passage : Passage)
    (t : PitchClass) :
    soundPassage (transposePassage passage t) =
      (soundPassage passage).map (fun notes => notes.map (fun p => p + t)) := by
  have pointwise :
      (fun s : PassageSection => soundSection (transposeSection s t)) =
      (fun s : PassageSection => (soundSection s).map (fun p => p + t)) := by
    funext s
    exact transpose_section_moves_pitches s t
  calc
    soundPassage (transposePassage passage t)
        = passage.map (fun s => soundSection (transposeSection s t)) := by
            simp only [soundPassage, transposePassage, List.map_map, Function.comp_def]
    _ = passage.map (fun s => (soundSection s).map (fun p => p + t)) :=
          congrArg (fun f : PassageSection → List PitchClass => passage.map f) pointwise
    _ = (soundPassage passage).map (fun notes => notes.map (fun p => p + t)) := by
          simp only [soundPassage, List.map_map, Function.comp_def]

/-- Applying active motion after a passive reframe preserves the source
music up to the chosen transposition. -/
theorem passive_then_active_section (s : PassageSection)
    (newCollection t : PitchClass) :
    soundSection (transposeSection (reframeSection s newCollection) t) =
      (soundSection s).map (fun p => p + t) := by
  rw [transpose_section_moves_pitches]
  rw [reframe_section_preserves_pitches]

/-- A change of representation does not create or delete sections. The
Python benchmark CHARGES each section header once for ALL compared systems. -/
theorem reframe_keeps_section_count (passage : Passage)
    (newCollection : PitchClass) :
    (reframePassage passage newCollection).length = passage.length := by
  simp [reframePassage]

theorem transpose_keeps_section_count (passage : Passage)
    (t : PitchClass) :
    (transposePassage passage t).length = passage.length := by
  simp [transposePassage]

/-- A transposition changes no relative-address list; only the shared
collection declaration changes. -/
theorem transpose_retains_relative_addresses (s : PassageSection)
    (t : PitchClass) :
    (transposeSection s t).addresses = s.addresses := by
  rfl

/-- The independently declared modal home is retained by both operations. -/
theorem reframe_retains_modal_home (s : PassageSection)
    (newCollection : PitchClass) :
    (reframeSection s newCollection).modalHome = s.modalHome := by
  rfl

theorem transpose_retains_modal_home (s : PassageSection)
    (t : PitchClass) :
    (transposeSection s t).modalHome = s.modalHome := by
  rfl

end V30
end MusicalCoordinates
