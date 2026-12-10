import MusicalCoordinates.VoiceRelativeReuse

/-!
# v0.19 — algebra of long-form, interleaved voice streams

The extended benchmark uses complete ten-field NoteEvents and compares seven
ASCII representations of identical events. Lean's job here is not to certify
source-music transcription or Python-reported character counts.

The new substantive theorem is a streaming compositionality property: when a
voice-relative encoded passage is divided into consecutive chunks, the second
chunk must inherit the updated state of EVERY voice from the first. The same
resulting tokens are obtained whether notes are encoded in one large batch or
in consecutive chunks with the correct carried state.

An optimized conventional delta codec can exploit exactly this same lemma.
No unique notation advantage or musical listening-performance claim follows.
-/

namespace MusicalCoordinates
namespace V19

/-- The last pitch seen in each voice after processing a finite event chunk.
    This state is part of the coder; the music's modal center is independent. -/
def advanceVoiceState (s : V18.VoiceState) : List (Nat × Nat) → V18.VoiceState
  | [] => s
  | (voice, pitch) :: rest =>
    advanceVoiceState (V18.updateVoice s voice pitch) rest

/-- Encoding two contiguous chunks with inherited per-voice state produces
    precisely the same tokens as encoding their concatenation at once. -/
theorem encode_chunks_compose (s : V18.VoiceState)
    (first second : List (Nat × Nat)) :
    V18.encodeVoices s (first ++ second) =
      V18.encodeVoices s first ++
        V18.encodeVoices (advanceVoiceState s first) second := by
  induction first generalizing s with
  | nil => rfl
  | cons head tail ih =>
    rcases head with ⟨voice, pitch⟩
    simp only [List.cons_append, V18.encodeVoices, advanceVoiceState]
    rw [ih (V18.updateVoice s voice pitch)]

/-- Consequently a lossless decoder reproduces the full ordered voice stream
    even when it was encoded in separate chunks. Note that the decoder needs
    the first chunk's carried voice state, NOT an unseeded second chunk. -/
theorem decode_concatenated_chunks (s : V18.VoiceState)
    (first second : List (Nat × Nat)) :
    V18.decodeVoices s
        (V18.encodeVoices s first ++
          V18.encodeVoices (advanceVoiceState s first) second) =
      some (first ++ second) := by
  rw [← encode_chunks_compose]
  exact V18.voices_roundtrip s (first ++ second)

/-- In a sequence of changes of modal home, a fixed diatonic parent point
    retains its regular parent-collection triad-quality code. -/
theorem stable_point_quality_across_many_homes
    (point : V17.Point) (centers : List V17.Point) :
    centers.map (fun center =>
      V17.relativeTriadQuality center (V17.relativeDegree point center)) =
    centers.map (fun _ => V17.triadQuality point) := by
  induction centers with
  | nil => rfl
  | cons center rest ih =>
    simp only [List.map_cons]
    rw [V17.triad_properties_are_point_invariant point center, ih]

/-- Complete registered note events, not just pitch deltas, retain all typed
    metadata when encoded using the preceding verified frame transport. -/
theorem full_registered_events_still_roundtrip
    (events : List V16.RegisteredEvent) :
    V16.decodeRegistered (V16.encodeRegistered events) = some events := by
  exact V16.registered_passage_roundtrip events

end V19
end MusicalCoordinates
