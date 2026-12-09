import MusicalCoordinates.SemanticEquivalence

/-!
# v0.8: expressive pitch-content coverage and reference-frame round trips

The domain here is a twelve-pitch-class Boolean mask together with an
independently declared parent collection, modal center, sounding root,
onset tick and *tagged* construction intent. The pitch-class mask may contain
chromatic pitches outside the declared diatonic parent collection.

The program DOES NOT claim to prove that an unfinished natural-language
construction grammar can express every conceivable composition algorithm.
It proves lossless conversion of a precisely typed musical event record.

A separate exact-register model preserves an ordered list of integer pitches,
including repeated pitches, plus onset/duration; it makes no human-learning
claim and is not a formal MIDI-file serialization theorem.

No proof placeholders or unchecked external oracles are used.
-/

namespace MusicalCoordinates
namespace V08

/-- Construction intent is metadata, distinct from the sounding result.
    The arbitrary-offset form is an escape hatch for finite pitch offsets;
    it is not an assertion that every possible compositional plan is encoded. -/
inductive Instruction where
  | unspecified
  | regularStack (steps : Nat)
  | transplantedShape (sourcePoint : Fin 7) (steps : Nat)
  | explicitDistances (signedSemitones : List Int)
  deriving DecidableEq, Repr

/-- Absolute pitch-class membership as a Boolean function, translated into
    coordinates relative to the declared collection origin. -/
def relativeMask (origin : PitchClass) (absolute : PitchClass → Bool) :
    PitchClass → Bool :=
  fun displacement => absolute (origin + displacement)

/-- Decode a relative Boolean mask back into the absolute star frame. -/
def absoluteMask (origin : PitchClass) (relative : PitchClass → Bool) :
    PitchClass → Bool :=
  fun pitch => relative (pitch - origin)

/-- Every possible twelve-pitch-class membership function round-trips.
    This statement includes chromatic non-diatonic sets and the empty set. -/
theorem absolute_relative_mask (origin : PitchClass)
    (absolute : PitchClass → Bool) :
    absoluteMask origin (relativeMask origin absolute) = absolute := by
  funext pitch
  change absolute (origin + (pitch - origin)) = absolute pitch
  congr 1
  ring

/-- Reverse round-trip, so every relative mask is meaningful as well. -/
theorem relative_absolute_mask (origin : PitchClass)
    (relative : PitchClass → Bool) :
    relativeMask origin (absoluteMask origin relative) = relative := by
  funext displacement
  change relative ((origin + displacement) - origin) = relative displacement
  congr 1
  ring

/-- Moving the collection and all absolute pitches together leaves the
    relative mask unchanged. -/
theorem relative_mask_transposition_invariant (origin shift : PitchClass)
    (absolute : PitchClass → Bool) :
    relativeMask (origin + shift) (fun pitch => absolute (pitch - shift)) =
      relativeMask origin absolute := by
  funext displacement
  change absolute ((origin + shift + displacement) - shift) =
    absolute (origin + displacement)
  congr 1
  ring

/-- Pitch-class event record, with independent parent and modal center.
    Root membership in the sounding set is a separate validity condition. -/
structure PitchMeaning where
  collection : PitchClass
  modalCenter : Fin 7
  sounding : PitchClass → Bool
  root : PitchClass
  onsetTick : Nat
  instruction : Instruction

/-- Same event encoded in relative pitch and root coordinates. -/
structure RelativePitchMessage where
  collection : PitchClass
  modalCenter : Fin 7
  offsets : PitchClass → Bool
  rootOffset : PitchClass
  onsetTick : Nat
  instruction : Instruction

def encodePitch (event : PitchMeaning) : RelativePitchMessage :=
  ⟨event.collection, event.modalCenter,
   relativeMask event.collection event.sounding,
   event.root - event.collection,
   event.onsetTick, event.instruction⟩

def decodePitch (message : RelativePitchMessage) : PitchMeaning :=
  ⟨message.collection, message.modalCenter,
   absoluteMask message.collection message.offsets,
   message.collection + message.rootOffset,
   message.onsetTick, message.instruction⟩

/-- Full event round-trip preserves every declared field, including chosen
    root, arbitrary pitch mask, modal center, time and instruction tag. -/
theorem decode_encode_pitch (event : PitchMeaning) :
    decodePitch (encodePitch event) = event := by
  cases event with
  | mk collection modalCenter sounding root onsetTick instruction =>
    change PitchMeaning.mk collection modalCenter
      (absoluteMask collection (relativeMask collection sounding))
      (collection + (root - collection)) onsetTick instruction =
      PitchMeaning.mk collection modalCenter sounding root onsetTick instruction
    have hroot : collection + (root - collection) = root := by ring
    simp only [absolute_relative_mask, hroot]

/-- The inverse round-trip: relative messages do not have unreachable masks. -/
theorem encode_decode_pitch (message : RelativePitchMessage) :
    encodePitch (decodePitch message) = message := by
  cases message with
  | mk collection modalCenter offsets rootOffset onsetTick instruction =>
    change RelativePitchMessage.mk collection modalCenter
      (relativeMask collection (absoluteMask collection offsets))
      ((collection + rootOffset) - collection) onsetTick instruction =
      RelativePitchMessage.mk collection modalCenter offsets rootOffset onsetTick instruction
    have hroot : (collection + rootOffset) - collection = rootOffset := by ring
    simp only [relative_absolute_mask, hroot]

/-- No two distinct full event meanings map to the same coordinate message. -/
theorem encode_pitch_injective : Function.Injective encodePitch := by
  intro a b h
  have hd := congrArg decodePitch h
  simpa only [decode_encode_pitch] using hd

/-- All relative messages are decodable from a corresponding full event. -/
theorem encode_pitch_surjective : Function.Surjective encodePitch := by
  intro message
  exact ⟨decodePitch message, encode_decode_pitch message⟩

theorem encode_pitch_bijective : Function.Bijective encodePitch :=
  ⟨encode_pitch_injective, encode_pitch_surjective⟩

/-- Sounding-root membership is preserved by a reference-frame change. -/
theorem sounding_root_membership_preserved (event : PitchMeaning) :
    (encodePitch event).offsets (encodePitch event).rootOffset =
      event.sounding event.root := by
  change event.sounding (event.collection + (event.root - event.collection)) =
    event.sounding event.root
  congr 1
  ring

/-- A declared modal center is preserved, without reassigning point names. -/
theorem modal_center_preserved (event : PitchMeaning) :
    (encodePitch event).modalCenter = event.modalCenter := rfl

/-- The declared construction perspective is not inferred from sound. -/
theorem instruction_preserved (event : PitchMeaning) :
    (encodePitch event).instruction = event.instruction := rfl

/-- The onset timestamp survives the coordinate transform. -/
theorem onset_preserved (event : PitchMeaning) :
    (encodePitch event).onsetTick = event.onsetTick := rfl

/-- A direct signed-offset list is a constructive fallback for any finite
    ordered selection of pitch classes, including duplicates. -/
def listOffsets (root : PitchClass) (pitches : List PitchClass) :
    List PitchClass := pitches.map (fun p => p - root)

def decodeOffsets (root : PitchClass) (offsets : List PitchClass) :
    List PitchClass := offsets.map (fun d => root + d)

theorem arbitrary_pitch_list_roundtrip (root : PitchClass)
    (pitches : List PitchClass) :
    decodeOffsets root (listOffsets root pitches) = pitches := by
  induction pitches with
  | nil => rfl
  | cons p ps ih =>
    change (root + (p - root)) :: decodeOffsets root (listOffsets root ps)
      = p :: ps
    have h : root + (p - root) = p := by ring
    simp only [h, ih]

/-- Exact integer pitch register is translated using signed distances;
    map preserves ordering and duplicates, not just a pitch-class set. -/
def relativeRegistered (anchor : Int) (notes : List Int) : List Int :=
  notes.map (fun n => n - anchor)

def absoluteRegistered (anchor : Int) (offsets : List Int) : List Int :=
  offsets.map (fun d => anchor + d)

theorem registered_roundtrip (anchor : Int) (notes : List Int) :
    absoluteRegistered anchor (relativeRegistered anchor notes) = notes := by
  induction notes with
  | nil => rfl
  | cons n ns ih =>
    change (anchor + (n - anchor)) ::
      absoluteRegistered anchor (relativeRegistered anchor ns) = n :: ns
    have h : anchor + (n - anchor) = n := by ring
    simp only [h, ih]

theorem registered_reverse_roundtrip (anchor : Int) (offsets : List Int) :
    relativeRegistered anchor (absoluteRegistered anchor offsets) = offsets := by
  induction offsets with
  | nil => rfl
  | cons d ds ih =>
    change ((anchor + d) - anchor) ::
      relativeRegistered anchor (absoluteRegistered anchor ds) = d :: ds
    have h : (anchor + d) - anchor = d := by ring
    simp only [h, ih]

/-- Integer-register event for a DAW-style event data record. -/
structure RegisteredMeaning where
  collection : PitchClass
  modalCenter : Fin 7
  rootAnchor : Int
  notes : List Int
  onsetTick : Nat
  durationTicks : Nat
  instruction : Instruction

structure RelativeRegisteredMessage where
  collection : PitchClass
  modalCenter : Fin 7
  rootAnchor : Int
  signedOffsets : List Int
  onsetTick : Nat
  durationTicks : Nat
  instruction : Instruction

def encodeRegistered (event : RegisteredMeaning) : RelativeRegisteredMessage :=
  ⟨event.collection, event.modalCenter, event.rootAnchor,
   relativeRegistered event.rootAnchor event.notes,
   event.onsetTick, event.durationTicks, event.instruction⟩

def decodeRegistered (message : RelativeRegisteredMessage) : RegisteredMeaning :=
  ⟨message.collection, message.modalCenter, message.rootAnchor,
   absoluteRegistered message.rootAnchor message.signedOffsets,
   message.onsetTick, message.durationTicks, message.instruction⟩

theorem decode_encode_registered (event : RegisteredMeaning) :
    decodeRegistered (encodeRegistered event) = event := by
  cases event with
  | mk collection modalCenter rootAnchor notes onsetTick durationTicks instruction =>
    change RegisteredMeaning.mk collection modalCenter rootAnchor
      (absoluteRegistered rootAnchor (relativeRegistered rootAnchor notes))
      onsetTick durationTicks instruction =
      RegisteredMeaning.mk collection modalCenter rootAnchor notes
      onsetTick durationTicks instruction
    simp only [registered_roundtrip]

theorem encode_decode_registered (message : RelativeRegisteredMessage) :
    encodeRegistered (decodeRegistered message) = message := by
  cases message with
  | mk collection modalCenter rootAnchor signedOffsets onsetTick durationTicks instruction =>
    change RelativeRegisteredMessage.mk collection modalCenter rootAnchor
      (relativeRegistered rootAnchor (absoluteRegistered rootAnchor signedOffsets))
      onsetTick durationTicks instruction =
      RelativeRegisteredMessage.mk collection modalCenter rootAnchor
        signedOffsets onsetTick durationTicks instruction
    simp only [registered_reverse_roundtrip]

/-- Exact registered descriptions are injective, including duplicate notes. -/
theorem registered_encoding_injective : Function.Injective encodeRegistered := by
  intro a b h
  have hd := congrArg decodeRegistered h
  simpa only [decode_encode_registered] using hd

/-- Arithmetic scope of the model, not a proof of universal naming grammar. -/
theorem chromatic_nonempty_subsets : 2^12 - 1 = 4095 := by decide

theorem three_to_seven_subsets :
    Nat.choose 12 3 + Nat.choose 12 4 + Nat.choose 12 5 +
      Nat.choose 12 6 + Nat.choose 12 7 = 3223 := by decide

theorem diatonic_three_to_seven_subsets :
    Nat.choose 7 3 + Nat.choose 7 4 + Nat.choose 7 5 +
      Nat.choose 7 6 + Nat.choose 7 7 = 99 := by decide

theorem chromatic_three_to_seven_contextual_cases : 3223 * 12 * 7 = 270732 := by
  decide

theorem chromatic_nonempty_contextual_cases : 4095 * 12 * 7 = 343980 := by
  decide

theorem strictly_diatonic_three_to_seven_contextual_cases :
    99 * 12 * 7 = 8316 := by decide

/-- Count each selected root within each sounding set; no instruction tags. -/
theorem rooted_chromatic_three_to_seven_contextual_cases :
    (3 * Nat.choose 12 3 + 4 * Nat.choose 12 4 +
      5 * Nat.choose 12 5 + 6 * Nat.choose 12 6 +
      7 * Nat.choose 12 7) * 12 * 7 = 1485792 := by decide

end V08
end MusicalCoordinates
