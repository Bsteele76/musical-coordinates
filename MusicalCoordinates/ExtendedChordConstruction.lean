import MusicalCoordinates.ModalRangeAndDefaults
import Mathlib

/-!
# v0.32 — Extended chord construction: pitch, provenance and register

A tone stores a permanent continental point, a chromatic pitch-class
alteration, and a separately typed octave displacement. A modal home is
also independent. A two-jump stack is a triad, three jumps a seventh,
four a ninth, five an eleventh and six a thirteenth in the defined
*unomitted, regularly stacked* construction vocabulary.

This is a formal core for the explicitly declared model; it does NOT
certify the experimental Python serialization, conventional chord-symbol
coverage, human learning, or original unresolved `034` codes. Inversions
and exact registered MIDI voicings are finite Python conformance tests.
-/

namespace MusicalCoordinates
namespace V32

open V31

abbrev Class := ZMod 12

/-- An authored tone retains its continental point, chromatic modification,
and independent register displacement. -/
structure Tone where
  point : Point
  alteration : Class
  octaveShift : Int
  deriving DecidableEq

/-- Sounding pitch class ignores register, as it must. -/
def soundTone (collection : Class) (tone : Tone) : Class :=
  collection + pointSemitones tone.point + tone.alteration

/-- Entire ordered sequence of sounding pitch classes. -/
def soundTones (collection : Class) (tones : List Tone) : List Class :=
  tones.map (soundTone collection)

/-- Construct the full regular stack without omitting any stacked tones. -/
def regularTones (root : Point) (jumps : Nat) : List Tone :=
  (regularStack root jumps).map (fun p => ⟨p, 0, 0⟩)

/-- The extended zero-alteration model agrees with verified v0.31 stacks. -/
theorem regular_agrees_v31 (collection : Class) (root : Point) (jumps : Nat) :
    soundTones collection (regularTones root jumps) =
      soundRegular collection root jumps := by
  simp [soundTones, regularTones, soundRegular, List.map_map, soundTone]

/-- Raising a tone chromatically affects pitch class by precisely that amount. -/
def alterTone (tone : Tone) (delta : Class) : Tone :=
  { tone with alteration := tone.alteration + delta }

theorem alteration_changes_pitch (collection : Class) (tone : Tone) (delta : Class) :
    soundTone collection (alterTone tone delta) =
      soundTone collection tone + delta := by
  simp [soundTone, alterTone, add_assoc]

/-- Change octave register without moving any pitch class. -/
def shiftOctave (tone : Tone) (octaves : Int) : Tone :=
  { tone with octaveShift := tone.octaveShift + octaves }

theorem octave_shift_preserves_class (collection : Class) (tone : Tone)
    (octaves : Int) :
    soundTone collection (shiftOctave tone octaves) =
      soundTone collection tone := by
  rfl

/-- Point/class content is independent of a separate modal-home choice. -/
structure ExtendedFrame where
  collection : Class
  home : Fin 7
  declaredConstruction : ConstructionInstruction
  tones : List Tone
  deriving DecidableEq

def soundFrame (frame : ExtendedFrame) : List Class :=
  soundTones frame.collection frame.tones

/-- Change home while leaving collection, point address, and voicing alone. -/
def setHome (frame : ExtendedFrame) (newHome : Fin 7) : ExtendedFrame :=
  { frame with home := newHome }

theorem home_independent (frame : ExtendedFrame) (newHome : Fin 7) :
    soundFrame (setHome frame newHome) = soundFrame frame := by
  rfl

/-- Keep the relative tones and declared construction, but move the collection. -/
def transposeFrame (frame : ExtendedFrame) (delta : Class) : ExtendedFrame :=
  { frame with collection := frame.collection + delta }

/-- Transposition moves every sounding pitch by the same chromatic amount. -/
theorem transpose_all_classes (collection delta : Class) (tones : List Tone) :
    soundTones (collection + delta) tones =
      (soundTones collection tones).map (fun p => p + delta) := by
  simp [soundTones, soundTone, List.map_map, add_assoc, add_comm, add_left_comm]

theorem transpose_frame_sound (frame : ExtendedFrame) (delta : Class) :
    soundFrame (transposeFrame frame delta) =
      (soundFrame frame).map (fun p => p + delta) := by
  exact transpose_all_classes frame.collection delta frame.tones

/-- Altering the tonal home or actual chromatic positions never silently
changes which author-declared construction was recorded. -/
theorem transpose_preserves_source (frame : ExtendedFrame) (delta : Class) :
    (transposeFrame frame delta).declaredConstruction = frame.declaredConstruction := by
  rfl

theorem home_change_preserves_source (frame : ExtendedFrame) (newHome : Fin 7) :
    (setHome frame newHome).declaredConstruction = frame.declaredConstruction := by
  rfl

/-- An explicit octave-only edit does not change a pitch-class sequence. -/
def shiftEveryOctave (tones : List Tone) (octaves : Int) : List Tone :=
  tones.map (fun t => shiftOctave t octaves)

theorem octave_shifts_preserve_all_classes (collection : Class)
    (tones : List Tone) (octaves : Int) :
    soundTones collection (shiftEveryOctave tones octaves) =
      soundTones collection tones := by
  induction tones with
  | nil => rfl
  | cons tone remaining ih =>
      change soundTone collection (shiftOctave tone octaves) ::
        soundTones collection (shiftEveryOctave remaining octaves) =
          soundTone collection tone :: soundTones collection remaining
      rw [octave_shift_preserves_class]
      exact congrArg (List.cons (soundTone collection tone)) ih

end V32
end MusicalCoordinates
