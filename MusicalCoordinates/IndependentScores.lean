import MusicalCoordinates.PublishedPolyphony

/-!
# v0.21 — Independent work aggregation

These source-agnostic Lean theorems apply to lists of typed events. They
prove no score attribution, musicological transcription, character counts,
or subjective efficiency result. Score provenance is a separate documented
obligation, and only the Python fixture contains the manual pitch samples.
-/

namespace MusicalCoordinates
namespace V21

/-- A corpus is a list of independent work-event lists. -/
def flattenWorks (works : List (List V16.RegisteredEvent)) :
    List V16.RegisteredEvent := works.flatten

/-- Concatenating two corpora has the same full event stream as
    separately flattening their work lists. -/
theorem flattenWorks_append (a b : List (List V16.RegisteredEvent)) :
    flattenWorks (a ++ b) = flattenWorks a ++ flattenWorks b := by
  simp [flattenWorks, List.flatten_append]

/-- For one work, the previous round-trip theorem preserves *all*
    registered event fields. It applies regardless of voice count. -/
theorem individual_work_roundtrip (work : List V16.RegisteredEvent) :
    V16.decodeRegistered (V16.encodeRegistered work) = some work := by
  exact V16.registered_passage_roundtrip work

/-- An independent voice can be selected from concatenated excerpts
    without mixing its event sequence with other voices. -/
theorem voice_projection_across_excerpts
    (voice : Nat) (a b : List V16.RegisteredEvent) :
    V20.selectVoice voice (a ++ b) =
      V20.selectVoice voice a ++ V20.selectVoice voice b := by
  exact V20.selectVoice_append voice a b

/-- The typed whole-passage encoding distinguishes different event lists. -/
theorem work_encoding_injective : Function.Injective V16.encodeRegistered := by
  exact V16.registered_encoding_injective

end V21
end MusicalCoordinates
