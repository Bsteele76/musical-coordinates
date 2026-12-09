import MusicalCoordinates.IndependentFrames

/-!
# v0.15 — typed proof boundaries for real-score reductions

The external scores are represented in Python by ANALYST-SELECTED reduced
pitch-class messages. The typed v0.14 packet grammar preserves those messages.
It does not reproduce the original note-by-note scores. This module
formalizes that exact preservation and illustrates why a pitch-class set cannot
recover a melody's note order. The ABC parser and character totals are
executable Python tests, NOT theorems proved here.
-/
namespace MusicalCoordinates
namespace V15

abbrev ReducedEvent := V14.Event (List Nat)

/-- Every finite passage of explicitly chosen reduced score-event payloads
is recovered completely by the independently inherited frame grammar. -/
theorem analyzed_passage_roundtrip (events : List ReducedEvent) :
    V14.decodePassage (V14.encodePassage events) = some events := by
  exact V14.passage_roundtrip events

/-- Not even a particular notated melody can be recovered from its mere
pitch-class membership: two distinct orders have the same pitch members. -/
theorem differently_ordered_notes :
    ([0, 4, 7] : List Nat) ≠ [7, 4, 0] := by
  decide

/-- Membership alone is insensitive to these two different orderings.
Thus the v0.15 'melody windows' are openly described as reductions, not
lossless encodings of the original source score. -/
theorem same_pitch_class_membership (pc : Nat) :
    (pc = 0 ∨ pc = 4 ∨ pc = 7) ↔
    (pc = 7 ∨ pc = 4 ∨ pc = 0) := by
  constructor
  · intro h
    rcases h with h0 | h4 | h7
    · exact Or.inr (Or.inr h0)
    · exact Or.inr (Or.inl h4)
    · exact Or.inl h7
  · intro h
    rcases h with h7 | h4 | h0
    · exact Or.inr (Or.inr h7)
    · exact Or.inr (Or.inl h4)
    · exact Or.inl h0

/-- When one score passage keeps its declared reference frame, every
subsequent event may inherit both coordinates without erasing its payload. -/
theorem repeated_frame_reuses_header (payload : List Nat) (c m : Nat) :
    V14.encodeOne (some (c, m))
      (⟨(c, m), payload⟩ : ReducedEvent) = .inheritBoth payload := by
  exact V14.same_frame_inherits_both (⟨(c, m), payload⟩ : ReducedEvent)

end V15
end MusicalCoordinates
