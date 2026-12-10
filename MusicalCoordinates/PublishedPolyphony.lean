import MusicalCoordinates.LongFormBenchmarks

/-!
# v0.20 — source-agnostic theorems for independently published polyphonic notes

The Python benchmark imports a normalized published SATB chorale and uses the
previous ten-field encodings. Lean proves general transport and voice-stream
properties; it does NOT verify human score transcription, source attribution,
character totals, audio perception, or equivalence to every MusicXML field.
-/

namespace MusicalCoordinates
namespace V20

/-- Select notes for one independently labelled voice from an interleaved
    stream, without changing its onsets or pitches. -/
def selectVoice (voice : Nat) (xs : List V16.RegisteredEvent) :
    List V16.RegisteredEvent :=
  xs.filter (fun e => e.payload.voice == voice)

/-- Projection to a voice respects concatenation of consecutive passages.
    No other voice's events can change that projected subsequence. -/
theorem selectVoice_append (voice : Nat)
    (a b : List V16.RegisteredEvent) :
    selectVoice voice (a ++ b) =
      selectVoice voice a ++ selectVoice voice b := by
  simp [selectVoice, List.filter_append]

/-- Full-information typed passage transport preserves the events belonging
    to each voice, even when other voices are interleaved in the input. -/
theorem projected_voice_after_roundtrip (voice : Nat)
    (events : List V16.RegisteredEvent) :
    (V16.decodeRegistered (V16.encodeRegistered events)).map
      (selectVoice voice) = some (selectVoice voice events) := by
  rw [V16.registered_passage_roundtrip]
  rfl

/-- The full registered encoding does not conflate any two distinct SATB
    passages that are different as typed event lists. -/
theorem full_score_events_distinguishable :
    Function.Injective V16.encodeRegistered := by
  exact V16.registered_encoding_injective

/-- Splitting by voice and recombining one voice's events across chunks is
    equivalent to projecting the original consecutive stream. -/
theorem score_chunk_projection (voice : Nat)
    (a b : List V16.RegisteredEvent) :
    selectVoice voice (a ++ b) =
      selectVoice voice a ++ selectVoice voice b := by
  exact selectVoice_append voice a b

end V20
end MusicalCoordinates
