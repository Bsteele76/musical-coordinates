import MusicalCoordinates.IndependentScores

/-!
# Research v0.22 — Twelve-address reframing and implementation-cost boundaries

Addresses are chromatic **offsets within the declared collection**, rather than
absolute pitches or tonic-relative ordinal degree spellings. In the author's
12-place vocabulary, offsets 0,2,4,5,7,9,11 are Do Re Mi Fa Sol La Ti;
1,3,6,8,10 are the named oceans De Ri Fo Sa Li.

A home is one of the seven stable diatonic points. `relativeChromatic` gives a
12-semitone *distance* from the home, not an enharmonic spelling or an ordinal.
These theorems prove reversibility of re-expressing an address, invariance of
parent-point attributes, and the count for one deliberately eager labeling
algorithm. They do not prove learning superiority, a universal computational
speedup, or correctness of the source-score transcriptions.
-/

namespace MusicalCoordinates
namespace V22

abbrev Address := Fin 12
abbrev Home := V17.Point

/-- Fixed diatonic home offset inside the 12-address collection. -/
def homeOffset (home : Home) : Nat := V17.parentSemitone home

/-- Offset from selected home, modulo twelve, while retaining original collection. -/
def relativeChromatic (home : Home) (address : Address) : Address :=
  ⟨(address.val + 12 - homeOffset home) % 12,
   Nat.mod_lt _ (by decide : 0 < 12)⟩

/-- Recover the fixed collection address from relative offset and the home. -/
def recoverAddress (home : Home) (distance : Address) : Address :=
  ⟨(distance.val + homeOffset home) % 12,
   Nat.mod_lt _ (by decide : 0 < 12)⟩

/-- Both the seven continent points and the five oceans round-trip. -/
theorem address_roundtrip :
    ∀ home : Home, ∀ address : Address,
      recoverAddress home (relativeChromatic home address) = address := by
  decide

/-- Any relative chromatic position is likewise recovered exactly. -/
theorem relative_roundtrip :
    ∀ home : Home, ∀ distance : Address,
      relativeChromatic home (recoverAddress home distance) = distance := by
  decide

/-- Convert one chromatic-distance label to a different modal home. -/
def convertFrame (fromHome toHome : Home) (relative : Address) : Address :=
  relativeChromatic toHome (recoverAddress fromHome relative)

/-- Changing homes and changing back preserves all twelve possible addresses. -/
theorem convertFrame_back (a b : Home) (relative : Address) :
    convertFrame b a (convertFrame a b relative) = relative := by
  simp [convertFrame, address_roundtrip, relative_roundtrip]

/-- Reframing through an intermediate home equals direct reframing. -/
theorem convertFrame_compose (a b c : Home) (relative : Address) :
    convertFrame b c (convertFrame a b relative) =
      convertFrame a c relative := by
  simp [convertFrame, address_roundtrip]

/-- Pitch class is determined by collection origin and fixed address.
    MIDI register and exact spelling are deliberately outside this definition. -/
def pitchClass (collection address : Address) : Address :=
  ⟨(collection.val + address.val) % 12,
   Nat.mod_lt _ (by decide : 0 < 12)⟩

/-- Relative labels reconstruct the same pitch class given their home. -/
theorem relative_frame_preserves_pitch_class
    (collection address : Address) (home : Home) :
    pitchClass collection (recoverAddress home (relativeChromatic home address)) =
      pitchClass collection address := by
  rw [address_roundtrip]

/-- The existing seven-point triad-quality function extended to 12 slots.
    An ocean address is `none`, not a guessed diatonic chord quality. -/
def triadQualityOrOcean (address : Address) : Option Nat :=
  match address.val with
  | 0 => some 0  -- Do: major
  | 2 => some 1  -- Re: minor
  | 4 => some 1  -- Mi: minor
  | 5 => some 0  -- Fa: major
  | 7 => some 0  -- Sol: major
  | 9 => some 1  -- La: minor
  | 11 => some 2 -- Ti: diminished
  | _ => none

/-- A relative interface can use precisely the same seven-point map. -/
def optimizedRelativeQuality (home : Home) (relative : Address) : Option Nat :=
  triadQualityOrOcean (recoverAddress home relative)

/-- Neither approach has exclusive access to the shared parent-point map. -/
theorem optimized_lookup_matches_stable
    (home : Home) (address : Address) :
    optimizedRelativeQuality home (relativeChromatic home address) =
      triadQualityOrOcean address := by
  simp [optimizedRelativeQuality, address_roundtrip]

/-- Eager relative-label materialization contains twelve slots per home. -/
def allAddresses : List Address :=
  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

def materializedRelativeLabels (home : Home) : List Address :=
  allAddresses.map (relativeChromatic home)

theorem materialized_label_table_size (home : Home) :
    (materializedRelativeLabels home).length = 12 := by
  simp [materializedRelativeLabels, allAddresses]

/-- A changed home relabels each chromatic address in the eager scheme. -/
theorem every_relative_label_changes :
    ∀ oldHome newHome : Home, oldHome ≠ newHome →
      ∀ address : Address,
        relativeChromatic oldHome address ≠ relativeChromatic newHome address := by
  decide

/-- The earlier 42 distinct ordered home transitions require 504 rewritten
    labels if every transition eagerly rewrites all 12 chromatic slots. -/
def eagerLabelWritesForAllTransitions : Nat :=
  V17.modalTransitions.length * allAddresses.length

theorem eager_label_write_count : eagerLabelWritesForAllTransitions = 504 := by
  simp [eagerLabelWritesForAllTransitions, V17.modal_transition_count,
    allAddresses]

/-- The same unqualified lookup operation may be implemented by an optimized
    conventional dictionary that shares the immutable parent map. -/
def optimizedConventionalAddressLookup (address : Address) : Option Nat :=
  triadQualityOrOcean address

theorem optimized_shared_map_has_equal_lookup
    (address : Address) :
    optimizedConventionalAddressLookup address = triadQualityOrOcean address := by
  rfl

end V22
end MusicalCoordinates
