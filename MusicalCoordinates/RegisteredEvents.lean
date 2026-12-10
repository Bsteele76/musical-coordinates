import MusicalCoordinates.RealPassageReductions

/-!
# v0.16 — typed transport of registered multi-voice note events

This adds identity, exact MIDI register, onset, duration, voice, channel,
velocity and construction-source information to the v0.14 passage payload.
The existing independently inherited collection/modal frame is kept.

These theorems establish that the TYPED packet encoder and decoder retain
all fields of an arbitrary event passage, including multiple simultaneous or
identically pitched notes with distinct identities. They do not prove the
Python text parser, octave-offset arithmetic, MIDI file exporter, numerical
character counts, or universal notation efficiency.
-/

namespace MusicalCoordinates
namespace V16

structure RegisteredNote where
  noteId : Nat
  midiPitch : Nat
  onsetTick : Nat
  durationTicks : Nat
  voice : Nat
  channel : Nat
  velocity : Nat
  sourcePoint : Nat
  deriving Repr, DecidableEq

abbrev RegisteredEvent := V14.Event RegisteredNote
abbrev Packet := V14.Packet RegisteredNote

def encodeRegistered (events : List RegisteredEvent) : List Packet :=
  V14.encodePassage events

def decodeRegistered (packets : List Packet) : Option (List RegisteredEvent) :=
  V14.decodePassage packets

/-- Full event semantics—including exact register, timing, voice, and ID—
round-trip through the typed inherited-frame encoding for any finite list. -/
theorem registered_passage_roundtrip (events : List RegisteredEvent) :
    decodeRegistered (encodeRegistered events) = some events := by
  exact V14.passage_roundtrip events

/-- Consequently, two distinct typed note passages cannot have identical
encoded packet streams. -/
theorem registered_encoding_injective :
    Function.Injective encodeRegistered := by
  intro a b h
  have sameDecoded := congrArg decodeRegistered h
  simpa [registered_passage_roundtrip] using sameDecoded

/-- The first note carries the collection/modal frame explicitly. -/
theorem registered_first_explicit (e : RegisteredEvent) :
    V14.encodeOne none e = .full e.frame e.payload := by
  exact V14.first_is_full e

/-- Two note objects sounding the exact same MIDI pitch may nevertheless be
independent musical events with different identities or voices. -/
private def voiceOneNote : RegisteredNote :=
  ⟨1, 60, 0, 48, 1, 0, 90, 1⟩

private def voiceTwoNote : RegisteredNote :=
  ⟨2, 60, 0, 48, 2, 0, 90, 1⟩

theorem identical_pitch_different_note_identity :
    voiceOneNote.midiPitch = voiceTwoNote.midiPitch ∧
    voiceOneNote ≠ voiceTwoNote := by
  decide

/-- The source-perspective field is also part of the transported payload. -/
private def otherSourceNote : RegisteredNote :=
  ⟨1, 60, 0, 48, 1, 0, 90, 4⟩

theorem construction_perspective_is_distinguishable :
    voiceOneNote.midiPitch = otherSourceNote.midiPitch ∧
    voiceOneNote ≠ otherSourceNote := by
  decide

end V16
end MusicalCoordinates
