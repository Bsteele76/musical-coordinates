import MusicalCoordinates.FullInformationEquivalence
import Mathlib

/-!
# Research v0.34 — Directed regular stacks and typed chord modifications

This module proves properties of the mathematical construction core.
It DOES NOT prove that the Python text parser is Lean-verified, that its
bounded normal-form search is globally shortest among all possible grammars,
or that unresolved historical Excel `034` spellings have been decoded.
All counted steps are fixed seven-point SOLFA LOCATION displacements,
not semitones. Chromatic pitches are calculated only after a collection
rotation has been supplied. Registered octave movement is separate.
-/

namespace MusicalCoordinates
namespace V34

open V31

/-- Forward and reverse construction are equally valid directions. -/
inductive Direction where
  | clockwise
  | counterclockwise
  deriving DecidableEq
/-- A signed distance is a shift through fixed continental positions. -/
def atDistance (root : Point) (direction : Direction) (d : Point) : Point :=
  match direction with
  | .clockwise => root + d
  | .counterclockwise => root - d

/-- Two continental steps per regular stacking jump in the chosen direction. -/
def atJump (root : Point) (direction : Direction) (jump : Nat) : Point :=
  atDistance root direction (2 * (jump : Point))
/-- Include the starting point: j jumps make j+1 point occurrences. -/
def directedStack (root : Point) (direction : Direction) (jumps : Nat) : List Point :=
  (List.range (jumps + 1)).map (fun j => atJump root direction j)

/-- The established clockwise v0.31 construction has NOT changed. -/
theorem clockwise_agrees_with_v31 (root : Point) (jumps : Nat) :
    directedStack root .clockwise jumps = regularStack root jumps := by
  -- Use the list identity from Lean 4.36 rather than unrestricted simp.
  have singletonFlatMap :
      (List.range (jumps + 1)).flatMap (fun a : Nat => [(a : Point)]) =
        (List.range (jumps + 1)).map (fun a : Nat => (a : Point)) :=
    (List.map_eq_flatMap (f := fun a : Nat => (a : Point))
      (l := List.range (jumps + 1))).symm
  simp only [directedStack, atJump, atDistance, V31.regularStack,
    V31.endpointAfter, singletonFlatMap, ← List.map_eq_flatMap,
    List.map_map, Function.comp_apply, mul_comm]
/-- The counterclockwise point arithmetic is exactly the inverted sign. -/
theorem counterclockwise_location (root d : Point) :
    atDistance root .counterclockwise d = root - d := by
  rfl

/-- Moving forward and then backward by the same point distance is identity. -/
theorem clockwise_then_counterclockwise (root d : Point) :
    atDistance (atDistance root .clockwise d) .counterclockwise d = root := by
  simp [atDistance]
/-- Counterclockwise stack from Sol: Sol, Mi, Do, La. -/
example :
    directedStack (4 : Point) .counterclockwise 3 =
      [(4 : Point), (2 : Point), (0 : Point), (5 : Point)] := by
  decide

/-- Remove a chosen LOCATION, not an absolute star note such as D. -/
def removePoint (points : List Point) (point : Point) : List Point :=
  points.filter (fun p => p != point)
/-- From Sol, delete +4 from the forward seventh stack: Sol, Ti, Fa. -/
example :
    removePoint (directedStack (4 : Point) .clockwise 3)
      (atDistance (4 : Point) .clockwise (4 : Point)) =
      [(4 : Point), (6 : Point), (3 : Point)] := by
  decide
/-- From Sol, delete -4 from the backward stack: Sol, Mi, La. -/
example :
    removePoint (directedStack (4 : Point) .counterclockwise 3)
      (atDistance (4 : Point) .counterclockwise (4 : Point)) =
      [(4 : Point), (2 : Point), (5 : Point)] := by
  decide
/-- This is the concrete point-level equivalence behind `x3-4` and `x16`:
construct a Sol seventh, omit relative offset 4; or construct Sol with one
stacking jump and append relative offset 6. Both produce Sol–Ti–Fa. -/
theorem sol_omitted_fifth_equals_short_plus_six :
    removePoint (directedStack (4 : Point) .clockwise 3)
      (atDistance (4 : Point) .clockwise (4 : Point)) =
    directedStack (4 : Point) .clockwise 1 ++
      [atDistance (4 : Point) .clockwise (6 : Point)] := by
  decide
/-- The same spelling-equivalence works when ALL distances are inverted. -/
theorem sol_reverse_omission_equals_short_plus_six :
    removePoint (directedStack (4 : Point) .counterclockwise 3)
      (atDistance (4 : Point) .counterclockwise (4 : Point)) =
    directedStack (4 : Point) .counterclockwise 1 ++
      [atDistance (4 : Point) .counterclockwise (6 : Point)] := by
  decide
/-- Collection rotation converts any point sequence into absolute classes. -/
def soundPoints (collection : ZMod 12) (points : List Point) : List (ZMod 12) :=
  points.map (fun p => collection + pointSemitones p)
/-- Transposing the collection moves every sounded point equally,
independently of the selected construction direction. -/
theorem sounding_transposes (collection delta : ZMod 12) (points : List Point) :
    soundPoints (collection + delta) points =
      (soundPoints collection points).map (fun pitch => pitch + delta) := by
  simp [soundPoints, List.map_map, add_assoc, add_comm, add_left_comm]
/-- A voice has an address and a relative octave adjustment. -/
structure RelativeVoice where
  distance : Fin 7
  octaveAdjust : Int
  deriving DecidableEq

/-- Shift the REGISTER, without changing the fixed continental address. -/
def raiseOctave (voice : RelativeVoice) (octaves : Int) : RelativeVoice :=
  { voice with octaveAdjust := voice.octaveAdjust + octaves }
theorem octave_replacement_keeps_address (voice : RelativeVoice) (octaves : Int) :
    (raiseOctave voice octaves).distance = voice.distance := by
  rfl

/-- Replacement maps a selected distance to its new relative register. -/
def replaceOctave (voices : List RelativeVoice) (d : Fin 7)
    (octaves : Int) : List RelativeVoice :=
  voices.map (fun voice => if voice.distance = d then raiseOctave voice octaves else voice)
/-- Replacement never adds or removes a voice occurrence. -/
theorem replacement_preserves_voice_count (voices : List RelativeVoice)
    (d : Fin 7) (octaves : Int) :
    (replaceOctave voices d octaves).length = voices.length := by
  simp [replaceOctave]

/-- Duplication, by contrast, creates exactly one further occurrence. -/
def duplicate (voices : List RelativeVoice) (voice : RelativeVoice) : List RelativeVoice :=
  voices ++ [voice]
theorem doubling_adds_one_voice (voices : List RelativeVoice) (voice : RelativeVoice) :
    (duplicate voices voice).length = voices.length + 1 := by
  simp [duplicate]

/-- A typed instruction preserves the source method and the edit history,
even when its sounding notes coincide with another construction. -/
inductive BaseForm where
  | defaultTriad
  | jumpCount (jumps : Fin 7)
  | modalRange (endpoint : Point)
  deriving DecidableEq
inductive Edit where
  | add (distance : Fin 7)
  | remove (distance : Fin 7)
  | octaveReplace (distance : Fin 7) (octaves : Int)
  | duplicate (distance : Fin 7) (octaves : Int)
  deriving DecidableEq

structure Construction where
  root : Point
  direction : Direction
  base : BaseForm
  changes : List Edit
  deriving DecidableEq
/-- The base grammar differentiates an implicit triad from explicitly
requesting two jumps; the two may sound alike without sharing provenance. -/
theorem default_and_explicit_stack_are_distinct :
    BaseForm.defaultTriad ≠ BaseForm.jumpCount 2 := by
  decide

/-- We can preserve or replace an authored edit history without
silently moving the root or reversing construction direction. -/
def withEdits (c : Construction) (changes : List Edit) : Construction :=
  { c with changes := changes }
theorem changing_edits_keeps_root (c : Construction) (edits : List Edit) :
    (withEdits c edits).root = c.root := by
  rfl

theorem changing_edits_keeps_direction (c : Construction) (edits : List Edit) :
    (withEdits c edits).direction = c.direction := by
  rfl

end V34
end MusicalCoordinates
