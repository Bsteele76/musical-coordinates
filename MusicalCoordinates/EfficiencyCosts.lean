import Mathlib

/-!
# Musical Coordinates: conditional algorithm-cost theorems (v0.5)

These theorems formalize *named procedures*, not universal lower bounds on
conventional notation, computer runtime, or human mental effort.

For the ordinal chain, an endpoint correction means the explicit `-1` step
applied when joining two inclusive ordinal intervals. The direct-signed
procedure has no such operation. Optimized conventional notation can also
use direct signed internal arithmetic, so it has the same zero count.

For transposition, a rewritten label is one additional materialized **source**
event label, not a generated MIDI note or an on-screen rendered event.
-/

namespace MusicalCoordinates

/-- Number of additions in either literal linear interval-composition procedure. -/
def chainAdditions (segments : Nat) : Nat := segments - 1

/-- Number of explicit `-1` endpoint adjustments in literal ordinal chaining. -/
def literalOrdinalEndpointCorrections (segments : Nat) : Nat := segments - 1

/-- The signed-distance algorithm does not use ordinal endpoint adjustments. -/
def signedEndpointCorrections (_segments : Nat) : Nat := 0

/-- A conventional algorithm may also store signed distances internally. -/
def optimizedConventionalEndpointCorrections (_segments : Nat) : Nat := 0

/-- Joining `n+1` nonempty ordinal segments requires `n` endpoint adjustments
    under the specified literal chaining algorithm. -/
theorem literal_ordinal_successor_corrections (n : Nat) :
    literalOrdinalEndpointCorrections (n + 1) = n := by
  unfold literalOrdinalEndpointCorrections
  omega

/-- Direct signed-distance composition has no endpoint adjustments. -/
theorem signed_no_endpoint_corrections (segments : Nat) :
    signedEndpointCorrections segments = 0 := by
  rfl

/-- An optimized conventional implementation can achieve the same count. -/
theorem optimized_conventional_no_endpoint_corrections (segments : Nat) :
    optimizedConventionalEndpointCorrections segments = 0 := by
  rfl

/-- Both specified methods require the same number of additions. -/
theorem ordinal_signed_same_additions (segments : Nat) :
    chainAdditions segments = segments - 1 := by
  rfl

/-- The 32-segment example from the companion Python benchmark. -/
theorem thirtytwo_segment_example :
    literalOrdinalEndpointCorrections 32 = 31 ∧
    signedEndpointCorrections 32 = 0 ∧
    chainAdditions 32 = 31 := by
  decide

/-- Additional source-label occurrences if each of `events` absolute labels is
    written out separately in each of `keys - 1` other keys.
    This is *not* the cost of a deferred transposition instruction. -/
def materializedAbsoluteRewrites (events keys : Nat) : Nat :=
  events * (keys - 1)

/-- One common collection-relative source can be reused in each target key. -/
def collectionRelativeSourceRewrites (_events _keys : Nat) : Nat := 0

/-- Optimized conventional Roman/relative-quality sources have the same property. -/
def conventionalRelativeSourceRewrites (_events _keys : Nat) : Nat := 0

/-- A conventional absolute source paired with a deferred transpose parameter
    also avoids rewriting its *source* event labels. -/
def deferredAbsoluteSourceRewrites (_events _keys : Nat) : Nat := 0

/-- Algebraic rewrite count for one original key and `otherKeys` additional keys. -/
theorem materialized_rewrites_successor (events otherKeys : Nat) :
    materializedAbsoluteRewrites events (otherKeys + 1) = events * otherKeys := by
  simp [materializedAbsoluteRewrites]

/-- One frozen relative source means zero additional source-label rewrites. -/
theorem all_relative_and_deferred_zero (events keys : Nat) :
    collectionRelativeSourceRewrites events keys = 0 ∧
    conventionalRelativeSourceRewrites events keys = 0 ∧
    deferredAbsoluteSourceRewrites events keys = 0 := by
  simp [collectionRelativeSourceRewrites,
        conventionalRelativeSourceRewrites,
        deferredAbsoluteSourceRewrites]

/-- The reported 24-event/12-key example has 264 additional materialized labels. -/
theorem twentyfour_events_twelve_keys :
    materializedAbsoluteRewrites 24 12 = 264 := by
  decide

/-- A relative source advantage here is relative to *materialization*, not
    optimized absolute notation or optimized conventional relative notation. -/
theorem materialized_source_has_rewrites
    (events keys : Nat) (he : 0 < events) (hk : 1 < keys) :
    0 < materializedAbsoluteRewrites events keys := by
  unfold materializedAbsoluteRewrites
  exact Nat.mul_pos he (by omega)

/-- For concatenated independently coded root and suffix strings, the difference
    between two complete lengths decomposes into the two component differences.
    Work in Int to avoid Nat's saturating subtraction. -/
theorem additive_length_savings (absRoot relRoot qualitySuffix stackSuffix : Int) :
    (absRoot + qualitySuffix) - (relRoot + stackSuffix) =
      (absRoot - relRoot) + (qualitySuffix - stackSuffix) := by
  omega

/-- Four-arm factorial comparisons have zero *length* interaction if the grammar
    is exactly the concatenation of independent root and suffix encodings.
    This theorem does not apply to nonconcatenative compression or shared headers. -/
theorem concatenative_zero_interaction
    (absRoot relRoot qualitySuffix stackSuffix : Int) :
    (absRoot + qualitySuffix) + (relRoot + stackSuffix) =
      (relRoot + qualitySuffix) + (absRoot + stackSuffix) := by
  omega

end MusicalCoordinates
