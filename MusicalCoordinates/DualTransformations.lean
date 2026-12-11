import MusicalCoordinates.PerspectiveParity
import Mathlib

/-!
# Research v0.29 — Dual musical transformations

This module separates PASSIVE reframing (pitch classes unchanged) from
ACTIVE transposition (relative construction unchanged). It uses the
already-verified v0.27 address, sound, and construction mathematics.

It makes NO claim that conventional notation cannot implement these maps.
Source perspective is deliberately stored rather than inferred from audio.
The user's unresolved historical `034` suffix is NOT decoded here.
-/

namespace MusicalCoordinates
namespace V29

open V27

/-- Re-encode a complete relative note sequence into a different collection
frame. This is a PASSIVE change of observation perspective. -/
def reframeNotes (oldFrame newFrame : PitchClass)
    (addresses : List PitchClass) : List PitchClass :=
  addresses.map (reframe oldFrame newFrame)

/-- Passive reframing preserves EVERY sounded pitch, in order. -/
theorem reframe_preserves_all_notes (oldFrame newFrame : PitchClass)
    (addresses : List PitchClass) :
    decodeSequence newFrame (reframeNotes oldFrame newFrame addresses) =
      decodeSequence oldFrame addresses := by
  induction addresses with
  | nil => rfl
  | cons a rest ih =>
      change sounding newFrame (reframe oldFrame newFrame a) ::
        decodeSequence newFrame (reframeNotes oldFrame newFrame rest) =
          sounding oldFrame a :: decodeSequence oldFrame rest
      rw [reframe_preserves_sound]
      exact congrArg (List.cons (sounding oldFrame a)) ih

/-- Moving a collection while retaining every relative address is ACTIVE
transposition: every sounded note moves by the same chromatic amount. -/
theorem transposition_moves_all_notes (oldFrame t : PitchClass)
    (addresses : List PitchClass) :
    decodeSequence (oldFrame + t) addresses =
      (decodeSequence oldFrame addresses).map (fun p => p + t) := by
  induction addresses with
  | nil => rfl
  | cons a rest ih =>
      change sounding (oldFrame + t) a ::
        decodeSequence (oldFrame + t) rest =
          (sounding oldFrame a + t) ::
            (decodeSequence oldFrame rest).map (fun p => p + t)
      rw [transpose_collection_moves_sound]
      exact congrArg (List.cons (sounding oldFrame a + t)) ih

/-- Applying an active rotation to BOTH frames does not affect the passive
relative-coordinate translation. -/
theorem frame_change_commutes_with_joint_transposition
    (oldFrame newFrame t a : PitchClass) :
    reframe (oldFrame + t) (newFrame + t) a =
      reframe oldFrame newFrame a := by
  unfold reframe address sounding
  abel

/-- After passive reframing, active transposition moves the original star
pitch by precisely t. -/
theorem passive_then_active (oldFrame newFrame t a : PitchClass) :
    sounding (newFrame + t) (reframe oldFrame newFrame a) =
      sounding oldFrame a + t := by
  rw [transpose_collection_moves_sound]
  rw [reframe_preserves_sound]

/-- The regular 'p2' construction, under the explicitly documented
root + two repeated +2-continent jumps rule. The seven-point mode index is
zero based internally (index 2 = Mi/Phrygian). -/
def phrygianTwo : ContinentalConstruction :=
  ⟨⟨2, by decide⟩, [0, 2, 4]⟩

/-- C collection = origin C (pitch class 0), E-G-B = 4,7,11. -/
theorem p2_in_C_is_E_G_B :
    soundConstruction 0 phrygianTwo = [4, 7, 11] := by
  decide

/-- D collection = origin D (pitch class 2), F#-A-C# = 6,9,1. -/
theorem p2_in_D_is_Fsharp_A_Csharp :
    soundConstruction 2 phrygianTwo = [6, 9, 1] := by
  decide

/-- The same E in C is Mi (point 3), but in D it is Re (point 2).
The star E is unchanged under PASSIVE reframing. -/
theorem E_has_different_continent_address_in_C_and_D :
    address 0 4 = continentOffset ⟨2, by decide⟩ ∧
      address 2 4 = continentOffset ⟨1, by decide⟩ := by
  decide

/-- Witness that the two operations are not interchangeable: the relative
Mi address sounds E in C but F# in D when held fixed. -/
theorem active_Mi_in_D_is_Fsharp : sounding 2 4 = 6 := by
  decide

/-- Passive reframing, by contrast, keeps star E in its original place. -/
theorem passive_E_from_C_to_D_still_E :
    sounding 2 (reframe 0 2 4) = 4 := by
  decide

/-- Every collection shift preserves the authored p2 construction and
chromatically shifts each resulting note. -/
theorem p2_transposes_in_any_collection (collection t : PitchClass) :
    soundConstruction (collection + t) phrygianTwo =
      (soundConstruction collection phrygianTwo).map (fun p => p + t) := by
  exact transposing_construction collection t phrygianTwo

/-- A fixed star chord can be represented in EVERY chosen frame, including
frames in which one or more points are oceans. -/
def fixedEGB : List PitchClass := [4, 7, 11]

theorem EGB_roundtrips_in_any_frame (collection : PitchClass) :
    decodeSequence collection (encodeSequence collection fixedEGB) =
      fixedEGB := by
  exact all_sequences_recover collection fixedEGB

/-- Observation metadata is separate from original construction metadata.
Reframing cannot retroactively change the author's saved construction. -/
structure ConstructionObservation where
  originalFrame : PitchClass
  originalInstruction : ContinentalConstruction
  observedFrame : PitchClass
  observedAddresses : List PitchClass
  deriving DecidableEq

def observeConstruction (originalFrame observedFrame : PitchClass)
    (instruction : ContinentalConstruction) : ConstructionObservation :=
  ⟨originalFrame, instruction, observedFrame,
    encodeSequence observedFrame (soundConstruction originalFrame instruction)⟩

/-- Passive observation preserves the original sounding construction. -/
theorem observe_preserves_sound (originalFrame observedFrame : PitchClass)
    (instruction : ContinentalConstruction) :
    decodeSequence observedFrame
      (observeConstruction originalFrame observedFrame instruction).observedAddresses =
        soundConstruction originalFrame instruction := by
  exact all_sequences_recover observedFrame
    (soundConstruction originalFrame instruction)

/-- The source perspective is explicitly retained, not invented from pitch
content, even if the observed frame changes. -/
theorem observe_preserves_instruction (originalFrame observedFrame : PitchClass)
    (instruction : ContinentalConstruction) :
    (observeConstruction originalFrame observedFrame instruction).originalInstruction =
      instruction := by
  rfl

/-- Changing the independently declared modal home does not change the
sounding pitches of the observed construction. -/
theorem modal_home_is_not_transposition (frame : Frame)
    (newHome : Fin 7) (a : PitchClass) :
    soundInFrame {frame with modalHome := newHome} a =
      soundInFrame frame a := by
  exact changing_home_preserves_note frame newHome a

/-- Two different authored perspectives can sound the same in a chosen
frame; one cannot recover intention from the pitches alone. -/
theorem source_origin_not_determined_by_notes :
    soundConstruction 0 doView = soundConstruction 0 miView ∧
    doView ≠ miView := by
  exact ⟨perspectives_same_sounding_C, perspectives_are_distinct⟩

end V29
end MusicalCoordinates
