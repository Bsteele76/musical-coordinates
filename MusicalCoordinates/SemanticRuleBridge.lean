import MusicalCoordinates.LegacySurfaceGrammar

/-!
Research v0.26 — a *finite, evidence-tagged* semantic bridge.

The only strongly confirmed historical code is `62`. The additional
preexisting, sourced examples (`63`, `53`, `6/12`, `6/42`) are tagged
`documented` or `experimental`, NOT promoted to user-ratified universal
rules. Opaque strings (including `y034`, `a#/y034`, `v034`, `i/y034`,
`i/v034`, `4:4034`) are not interpreted as instructions.

These theorems concern the exact Lean definitions below. Python has a
separately implemented transport and mapping; tests compare examples.
-/

namespace MusicalCoordinates
namespace V26

inductive Evidence where
  | confirmedExample
  | documentedBlueprint
  | experimentalBlueprint
  deriving DecidableEq, Repr

structure Rule where
  spelling : String
  rootPoint : Nat
  sourcePoint : Nat
  stepOffsets : List Nat
  evidence : Evidence
  deriving DecidableEq, Repr

/-- Only spellings with explicit source examples receive semantics here. -/
def ruleFor (s : String) : Option Rule :=
  if s == "62" then
    some ⟨s, 6, 6, [2, 4], .confirmedExample⟩
  else if s == "63" then
    some ⟨s, 6, 6, [2, 4, 6], .documentedBlueprint⟩
  else if s == "53" then
    some ⟨s, 5, 5, [2, 4, 6], .documentedBlueprint⟩
  else if s == "6/12" then
    some ⟨s, 6, 1, [2, 4], .experimentalBlueprint⟩
  else if s == "6/42" then
    some ⟨s, 6, 4, [2, 4], .experimentalBlueprint⟩
  else none

/-- Offsets in a single seven-point diatonic collection, modulo 12. -/
def offset : Nat → Nat
  | 1 => 0
  | 2 => 2
  | 3 => 4
  | 4 => 5
  | 5 => 7
  | 6 => 9
  | 7 => 11
  | _ => 0

/-- One-based seven-location cyclic step, used only for listed rules. -/
def shiftedPoint (source step : Nat) : Nat :=
  ((source - 1 + step) % 7) + 1

/-- The source point determines the borrowed *shape*; the root is independent. -/
def pitchClasses (collectionOrigin : Nat) (r : Rule) : List Nat :=
  let rootPitch := (collectionOrigin + offset r.rootPoint) % 12
  rootPitch :: r.stepOffsets.map (fun step =>
    (rootPitch + 12 + offset (shiftedPoint r.sourcePoint step) -
      offset r.sourcePoint) % 12)

/-- Semantic output includes provenance and the authored spelling. -/
structure Interpreted where
  rule : Rule
  home : Nat
  deriving DecidableEq, Repr

def interpret (s : String) (home : Nat) : Option Interpreted :=
  (ruleFor s).map (fun r => ⟨r, home⟩)

/-- Changing the home does not alter a construction's pitch-class list. -/
theorem changing_home_preserves_sounding
    (r : Rule) (origin homeA homeB : Nat) :
    pitchClasses origin (Interpreted.mk r homeA).rule =
    pitchClasses origin (Interpreted.mk r homeB).rule := by
  rfl

/-- Neither an unresolved prefix nor a slash receives inferred semantics. -/
theorem unknown_y034 : ruleFor "y034" = none := by rfl
theorem unknown_a_sharp_slash_y034 : ruleFor "a#/y034" = none := by rfl
theorem unknown_v034 : ruleFor "v034" = none := by rfl
theorem unknown_i_slash_v034 : ruleFor "i/v034" = none := by rfl
theorem unknown_i_slash_y034 : ruleFor "i/y034" = none := by rfl
theorem unknown_colon_4034 : ruleFor "4:4034" = none := by rfl

/-- Source-authored examples: the diatonic stack is the declared operation. -/
theorem rule_62_has_two_jumps :
    (ruleFor "62").map (fun r => r.stepOffsets) = some [2, 4] := by rfl

theorem rule_63_has_three_jumps :
    (ruleFor "63").map (fun r => r.stepOffsets) = some [2, 4, 6] := by rfl

theorem rule_53_has_three_jumps :
    (ruleFor "53").map (fun r => r.stepOffsets) = some [2, 4, 6] := by rfl

/-- The two *experimental* shape sources are authored differently. -/
theorem parallel_sources_are_distinct :
    (ruleFor "6/12").map (fun r => r.sourcePoint) ≠
    (ruleFor "6/42").map (fun r => r.sourcePoint) := by decide

/-- Despite differing source instructions, C-collection pitch classes coincide. -/
theorem parallel_sources_same_sounding_C :
    (ruleFor "6/12").map (pitchClasses 0) =
    (ruleFor "6/42").map (pitchClasses 0) := by decide

/-- Distinct authored codes are not reconstructible from sounding notes alone. -/
theorem parallel_sources_spelling_distinct :
    "6/12" ≠ "6/42" := by decide

/-- The documented C-collection examples have fixed, testable meanings. -/
theorem six_two_C_pitch_classes :
    (ruleFor "62").map (pitchClasses 0) = some [9, 0, 4] := by decide

theorem six_three_C_pitch_classes :
    (ruleFor "63").map (pitchClasses 0) = some [9, 0, 4, 7] := by decide

theorem five_three_C_pitch_classes :
    (ruleFor "53").map (pitchClasses 0) = some [7, 11, 2, 5] := by decide

/-- Attaching a semantic review cannot mutate an independently registered chord. -/
structure ReviewedChord where
  chord : V23.FullChordEvent
  lexical : List V25.ClassifiedChar
  assignedRule : Option Rule

def attachReview (chord : V23.FullChordEvent) (text : List Char)
    (raw : String) : ReviewedChord :=
  ⟨chord, V25.lexChars text, ruleFor raw⟩

def eraseReview (r : ReviewedChord) : V23.FullChordEvent := r.chord

theorem erase_attachReview (chord : V23.FullChordEvent)
    (chars : List Char) (raw : String) :
    eraseReview (attachReview chord chars raw) = chord := by rfl

theorem review_preserves_registered_notes (chord : V23.FullChordEvent)
    (chars : List Char) (raw : String) :
    (eraseReview (attachReview chord chars raw)).registeredNotes =
      chord.registeredNotes := by rfl

theorem review_preserves_bass (chord : V23.FullChordEvent)
    (chars : List Char) (raw : String) :
    (eraseReview (attachReview chord chars raw)).bassAddress =
      chord.bassAddress := by rfl

end V26
end MusicalCoordinates
