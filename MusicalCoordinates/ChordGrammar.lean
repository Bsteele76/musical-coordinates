import MusicalCoordinates.AddressWorkloads
import MusicalCoordinates.CompactConstruction
import MusicalCoordinates.RegisteredEvents

/-!
# Research v0.23 — an information-preserving typed chord grammar extension

The pre-existing v0.11/v0.12 construction contains the chosen parent
collection, independent modal home, sounding root, diatonic construction
source, authored construction steps, chromatic alterations, and event context.
We retain that proved meaning exactly and add optional explicitly authored
bass address, independently registered performance events, and an opaque
legacy annotation. None of these additions is inferred from chord sound.

A legacy spelling such as `y034` is an uninterpreted annotation until the
user's full code vocabulary is formally specified. The Python text grammar
is separately parsed and finite-tested; this Lean file does not certify that
external parser, its byte size, MIDI transcription, or human learning costs.
-/

namespace MusicalCoordinates
namespace V23

/-- Semantic record BEFORE compression. The note-list fields preserve
    identities, MIDI register, timing, velocity, channel and voice. -/
structure FullChordEvent where
  core : V11.Message
  bassAddress : Option V22.Address
  registeredNotes : List V16.RegisteredNote
  legacyLabel : Option String

/-- The previous v0.12 compact construction, plus independent authored data. -/
structure PackedChordEvent where
  core : V12.CompactMessage
  bassAddress : Option V22.Address
  registeredNotes : List V16.RegisteredNote
  legacyLabel : Option String

/-- Compress only default construction steps/alterations; do not invent
    bass, voicing, or meaning for legacy chord-construction text. -/
def pack (e : FullChordEvent) : PackedChordEvent :=
  ⟨V12.compactMessage e.core, e.bassAddress, e.registeredNotes, e.legacyLabel⟩

def unpack (e : PackedChordEvent) : FullChordEvent :=
  ⟨V12.expandMessage e.core, e.bassAddress, e.registeredNotes, e.legacyLabel⟩

/-- Arbitrary typed chord construction and all extra annotations survive. -/
theorem unpack_pack (e : FullChordEvent) : unpack (pack e) = e := by
  cases e with
  | mk core bassAddress registeredNotes legacyLabel =>
    simp [pack, unpack, V12.expand_compact_message]

/-- Distinct full chord records never collapse to the same packed record. -/
theorem pack_injective : Function.Injective pack := by
  intro a b h
  have hu := congrArg unpack h
  simpa only [unpack_pack] using hu

/-- The prior construction semantics are unaffected by the extra fields. -/
theorem core_survives (e : FullChordEvent) :
    (unpack (pack e)).core = e.core := by
  rw [unpack_pack]

/-- The full MIDI event list is not inferred from the chord pitch classes. -/
theorem registered_performance_survives (e : FullChordEvent) :
    (unpack (pack e)).registeredNotes = e.registeredNotes := by
  rw [unpack_pack]

/-- Optional bass is a separately authored part of the chord meaning. -/
theorem authored_bass_survives (e : FullChordEvent) :
    (unpack (pack e)).bassAddress = e.bassAddress := by
  rw [unpack_pack]

/-- Unrecognized user spelling is preserved exactly, not interpreted. -/
theorem opaque_label_survives (e : FullChordEvent) :
    (unpack (pack e)).legacyLabel = e.legacyLabel := by
  rw [unpack_pack]

/-- An annotation edit is not a note edit. -/
def withLegacyLabel (e : FullChordEvent) (label : Option String) : FullChordEvent :=
  { e with legacyLabel := label }

theorem changing_legacy_does_not_change_performance
    (e : FullChordEvent) (label : Option String) :
    (withLegacyLabel e label).registeredNotes = e.registeredNotes := by
  rfl

theorem changing_legacy_does_not_change_construction
    (e : FullChordEvent) (label : Option String) :
    (withLegacyLabel e label).core = e.core := by
  rfl

/-- A slash-bass instruction, if supplied, need not overwrite any of the
    other recorded pitches or the construction. -/
def withBass (e : FullChordEvent) (bass : Option V22.Address) : FullChordEvent :=
  { e with bassAddress := bass }

theorem changing_bass_does_not_change_performance
    (e : FullChordEvent) (bass : Option V22.Address) :
    (withBass e bass).registeredNotes = e.registeredNotes := by
  rfl

end V23
end MusicalCoordinates
