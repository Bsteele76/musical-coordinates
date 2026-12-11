import MusicalCoordinates.ChordGrammar

/-!
Research v0.24 — evidence-gated interpretation of historical chord codes.

Only the string "62" has a documented construction rule: start at fixed
La (point 6) and make two regular +2-point jumps, yielding La–Do–Mi.
Other strings such as "y034" and "a#/y034" MUST remain uninterpreted.
The slash in an unknown string is not assumed to be slash-bass.

The Lean theorems below certify typed string/semantic distinctions, the
closed six-two pitch-class example, and preservation of the earlier v0.23
registered chord object when a label is parsed and restored. They do NOT
certify the Python MC24L UTF-8 parser or any unconfirmed historical syntax.
-/

namespace MusicalCoordinates
namespace V24

inductive LegacyMeaning where
  | sixTwo
  | opaque (raw : String)
  deriving DecidableEq, Repr

def interpret (raw : String) : LegacyMeaning :=
  if raw = "62" then LegacyMeaning.sixTwo else LegacyMeaning.opaque raw

def render : LegacyMeaning → String
  | .sixTwo => "62"
  | .opaque raw => raw

/-- Classifying a spelling and rendering it never changes its text. -/
theorem render_interpret (raw : String) : render (interpret raw) = raw := by
  by_cases h : raw = "62"
  · subst raw
    simp [interpret, render]
  · simp [interpret, render, h]

/-- Distinct user spellings cannot be collapsed by our evidence gate. -/
theorem interpret_injective : Function.Injective interpret := by
  intro a b h
  have hr := congrArg render h
  simpa only [render_interpret] using hr

/-- Every string except the one confirmed instruction stays opaque. -/
theorem unknown_stays_opaque (raw : String) (h : raw ≠ "62") :
    interpret raw = .opaque raw := by
  simp [interpret, h]

def interpretOptional : Option String → Option LegacyMeaning
  | none => none
  | some raw => some (interpret raw)

def renderOptional : Option LegacyMeaning → Option String
  | none => none
  | some meaning => some (render meaning)

/-- Absence of a label differs from a present, potentially empty label. -/
theorem optional_label_roundtrip (label : Option String) :
    renderOptional (interpretOptional label) = label := by
  cases label with
  | none => rfl
  | some raw =>
      simp [interpretOptional, renderOptional, render_interpret]

/-- Review and reserialization change no chord-construction or MIDI fields. -/
def reviewAndRestore (chord : V23.FullChordEvent) : V23.FullChordEvent :=
  { chord with legacyLabel := renderOptional (interpretOptional chord.legacyLabel) }

theorem reviewAndRestore_eq (chord : V23.FullChordEvent) :
    reviewAndRestore chord = chord := by
  simp only [reviewAndRestore, optional_label_roundtrip]
  cases chord
  rfl

theorem review_preserves_registered_notes (chord : V23.FullChordEvent) :
    (reviewAndRestore chord).registeredNotes = chord.registeredNotes := by
  rw [reviewAndRestore_eq]

theorem review_preserves_construction (chord : V23.FullChordEvent) :
    (reviewAndRestore chord).core = chord.core := by
  rw [reviewAndRestore_eq]

/-- Fixed one-based solfa continent address after n +2-point jumps. -/
def regularPoint (root jumpNumber : Nat) : Nat :=
  ((root - 1 + 2 * jumpNumber) % 7) + 1

def sixTwoPoints : List Nat :=
  [regularPoint 6 0, regularPoint 6 1, regularPoint 6 2]

/-- The user-defined code 62 traverses La, Do, Mi (points 6,1,3). -/
theorem sixTwo_point_path : sixTwoPoints = [6, 1, 3] := by
  decide

/-- Point offsets in the seven-point collection, in semitones. -/
def pointOffset : Nat → Nat
  | 1 => 0
  | 2 => 2
  | 3 => 4
  | 4 => 5
  | 5 => 7
  | 6 => 9
  | 7 => 11
  | _ => 0

def sixTwoOffsets : List Nat := sixTwoPoints.map pointOffset

theorem sixTwo_offset_path : sixTwoOffsets = [9, 0, 4] := by
  decide

def sixTwoPitchClasses (collectionOrigin : Nat) : List Nat :=
  sixTwoOffsets.map (fun x => (collectionOrigin + x) % 12)

/-- Concrete pitch classes use C=0 convention; there is no stored voicing. -/
theorem sixTwo_C_collection : sixTwoPitchClasses 0 = [9, 0, 4] := by
  decide

theorem sixTwo_D_collection : sixTwoPitchClasses 2 = [11, 2, 6] := by
  decide

/-- Changing only the modal home cannot change these constructed pitches. -/
def sixTwoAtHome (collectionOrigin home : Nat) : List Nat :=
  sixTwoPitchClasses collectionOrigin

theorem sixTwo_home_independent (collectionOrigin oldHome newHome : Nat) :
    sixTwoAtHome collectionOrigin oldHome = sixTwoAtHome collectionOrigin newHome := by
  rfl

end V24
end MusicalCoordinates
