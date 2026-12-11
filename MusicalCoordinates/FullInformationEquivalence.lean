import MusicalCoordinates.ExtendedChordConstruction
import Mathlib

/-!
# v0.33 — Full information versus sounding/registered projections

The formal object keeps independent construction provenance, deliberate
omission indices and a list of authored, indexed registered voices. It is
important to distinguish an exact *typed record* from an encoded string.

These results establish structural information loss and exact transport of
annotated records. They DO NOT certify that conventional chord symbols alone
can carry construction provenance, or that the Python parsers are machine
verified. They also do not certify that an arbitrary authored voice list
satisfies a particular chord: that check is performed by the Python model.
-/

namespace MusicalCoordinates
namespace V33

/-- An emitted note retains its index within the author's source stack. -/
structure Voice where
  toneIndex : Nat
  midi : Nat
  deriving DecidableEq

/-- A full authored chord keeps the existing v0.32 collection/home and
construction record, the deliberate omissions, and the sounding voices. -/
structure FullChord where
  frame : V32.ExtendedFrame
  omittedIndices : List Nat
  emitted : List Voice
  deriving DecidableEq

/-- Pitch-class projection discards register, original tone index,
omission instructions, and author-declared construction. -/
def pitchClasses (c : FullChord) : List (ZMod 12) :=
  c.emitted.map (fun v => (v.midi : ZMod 12))

/-- Registered projection retains exact note order and MIDI pitches, but
not the author's source tone indices or original construction. -/
def registeredNotes (c : FullChord) : List Nat :=
  c.emitted.map (fun v => v.midi)

/-- Replace a declared construction instruction without moving its sounds.
This is a metadata edit, not a musical recomputation. -/
def withConstruction (c : FullChord)
    (instruction : V31.ConstructionInstruction) : FullChord :=
  { c with frame := { c.frame with declaredConstruction := instruction } }

theorem pitch_projection_ignores_construction (c : FullChord)
    (instruction : V31.ConstructionInstruction) :
    pitchClasses (withConstruction c instruction) = pitchClasses c := by
  rfl

theorem registered_projection_ignores_construction (c : FullChord)
    (instruction : V31.ConstructionInstruction) :
    registeredNotes (withConstruction c instruction) = registeredNotes c := by
  rfl

theorem source_instruction_preserved (c : FullChord)
    (instruction : V31.ConstructionInstruction) :
    (withConstruction c instruction).frame.declaredConstruction = instruction := by
  rfl

/-- Exactly the same registered voices can accompany two distinct explicitly
recorded construction instructions. The source tag is not inferable from sound. -/
theorem identical_voices_can_have_distinct_sources (c : FullChord)
    (a b : V31.ConstructionInstruction) (h : a ≠ b) :
    (withConstruction c a).emitted = (withConstruction c b).emitted ∧
      withConstruction c a ≠ withConstruction c b := by
  constructor
  · rfl
  · intro hEqual
    have hTag := congrArg (fun obj : FullChord => obj.frame.declaredConstruction) hEqual
    exact h (by simpa [withConstruction] using hTag)

/-- An octave displacement can preserve the pitch class while changing
its exact registered MIDI note. -/
example : ((60 : Nat) : ZMod 12) = ((72 : Nat) : ZMod 12) := by decide
example : (60 : Nat) ≠ (72 : Nat) := by decide

/-- Fixed, typed relative-point and annotated-absolute records can transport
all required information, provided each carries the COMPLETE contract.
These are abstract envelopes, NOT conventional chord-label decoders. -/
structure CoordinateEnvelope where
  content : FullChord
  deriving DecidableEq

structure AnnotatedAbsoluteEnvelope where
  content : FullChord
  deriving DecidableEq

def toAnnotated (x : CoordinateEnvelope) : AnnotatedAbsoluteEnvelope :=
  ⟨x.content⟩

def toCoordinate (x : AnnotatedAbsoluteEnvelope) : CoordinateEnvelope :=
  ⟨x.content⟩

theorem coordinate_full_round_trip (x : CoordinateEnvelope) :
    toCoordinate (toAnnotated x) = x := by
  rfl

theorem annotated_full_round_trip (x : AnnotatedAbsoluteEnvelope) :
    toAnnotated (toCoordinate x) = x := by
  rfl

/-- Omissions, doubled-note source indices, octave choices and melodic
order are retained by an *annotated full-information* round trip. -/
theorem full_record_retains_omissions (x : CoordinateEnvelope) :
    (toCoordinate (toAnnotated x)).content.omittedIndices =
      x.content.omittedIndices := by
  rfl

theorem full_record_retains_voices (x : CoordinateEnvelope) :
    (toCoordinate (toAnnotated x)).content.emitted =
      x.content.emitted := by
  rfl

end V33
end MusicalCoordinates
