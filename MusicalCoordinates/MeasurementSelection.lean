import Mathlib

/-! # v0.41 — Stage I-C: measurement-selection complexity
A local twelve-semitone geometry, without absolute pitch or collection orientation.
The canonical vocabulary encodes chromatic distance, not an author's diatonic
spelling. Spelling is an independent field when it is required. The finite
traditional grammar includes singly augmented/diminished simple intervals 1–8,
with nonnegative distances through 12 semitones. No universal CPU or cognitive
cost lower bound is inferred from the number of aliases.
-/
namespace MusicalCoordinates
namespace V41

set_option maxHeartbeats 2000000

inductive Measure where
  | zero | short1 | long1 | short2 | long2 | long3
  | tritone | long4 | short5 | long5 | short6 | long6
  deriving DecidableEq, Repr

def decode : Measure → Fin 12
  | .zero => 0
  | .short1 => 1
  | .long1 => 2
  | .short2 => 3
  | .long2 => 4
  | .long3 => 5
  | .tritone => 6
  | .long4 => 7
  | .short5 => 8
  | .long5 => 9
  | .short6 => 10
  | .long6 => 11

def encode (d : Fin 12) : Measure :=
  match d.val with
  | 0 => .zero
  | 1 => .short1
  | 2 => .long1
  | 3 => .short2
  | 4 => .long2
  | 5 => .long3
  | 6 => .tritone
  | 7 => .long4
  | 8 => .short5
  | 9 => .long5
  | 10 => .short6
  | _ => .long6

theorem decode_encode (d : Fin 12) : decode (encode d) = d := by
  fin_cases d <;> decide

theorem encode_decode (m : Measure) : encode (decode m) = m := by
  cases m <;> decide

theorem canonical_unique : Function.Injective decode := by
  intro a b h
  have h' := congrArg encode h
  simpa only [encode_decode] using h'

theorem canonical_complete (d : Fin 12) : ∃ m : Measure, decode m = d :=
  ⟨encode d, decode_encode d⟩

/-- Euclidean decomposition is used internally; the public registered code
uses sign plus nonnegative magnitude. No octave wraps are lost. -/
def residue (d : Int) : Fin 12 := ⟨(d % 12).toNat, by omega⟩

def magnitudeCode (d : Int) : Int × Measure := (d / 12, encode (residue d))

def magnitudeValue (c : Int × Measure) : Int := 12 * c.1 + (decode c.2).val

theorem magnitude_roundtrip (d : Int) : magnitudeValue (magnitudeCode d) = d := by
  simp only [magnitudeValue, magnitudeCode, decode_encode, residue]
  omega

structure RegisteredMeasure where
  negative : Bool
  magnitude : Int × Measure
  deriving DecidableEq, Repr

def encodeRegistered (d : Int) : RegisteredMeasure :=
  if d < 0 then ⟨true, magnitudeCode (-d)⟩ else ⟨false, magnitudeCode d⟩

def decodeRegistered (r : RegisteredMeasure) : Int :=
  if r.negative then -(magnitudeValue r.magnitude) else magnitudeValue r.magnitude

theorem registered_roundtrip (d : Int) : decodeRegistered (encodeRegistered d) = d := by
  unfold encodeRegistered
  split_ifs <;> simp [decodeRegistered, magnitude_roundtrip]

theorem registered_injective : Function.Injective encodeRegistered := by
  intro a b h
  have h' := congrArg decodeRegistered h
  simpa only [registered_roundtrip] using h'

theorem octave_extension (d : Int) : magnitudeCode (d + 12) =
    ((magnitudeCode d).1 + 1, (magnitudeCode d).2) := by
  have hq : (d + 12) / 12 = d / 12 + 1 := by omega
  have hr : residue (d + 12) = residue d := by
    apply Fin.ext
    simp only [residue]
    omega
  simp only [magnitudeCode, hq, hr]

inductive Quality where
  | perfect | major | minor | augmented | diminished
  deriving DecidableEq, Repr

structure Spelling where
  steps : Fin 8 -- zero-based diatonic span; conventional number is steps + 1
  quality : Quality
  deriving DecidableEq, Repr

def baseline (s : Fin 8) : Int :=
  match s.val with
  | 0 => 0 | 1 => 2 | 2 => 4 | 3 => 5
  | 4 => 7 | 5 => 9 | 6 => 11 | _ => 12

def perfectFamily (s : Fin 8) : Bool :=
  s.val == 0 || s.val == 3 || s.val == 4 || s.val == 7

def adjustment (s : Fin 8) (q : Quality) : Option Int :=
  if perfectFamily s then
    match q with
    | .perfect => some 0 | .augmented => some 1 | .diminished => some (-1)
    | _ => none
  else
    match q with
    | .major => some 0 | .minor => some (-1) | .augmented => some 1
    | .diminished => some (-2) | _ => none

def sounding (s : Spelling) : Option Int :=
  (adjustment s.steps s.quality).map (fun a => baseline s.steps + a)

def bounded (s : Spelling) : Bool :=
  match sounding s with
  | none => false
  | some d => decide (0 ≤ d ∧ d ≤ 12)

def qualities : List Quality := [.perfect, .major, .minor, .augmented, .diminished]
def spans : List (Fin 8) := [0, 1, 2, 3, 4, 5, 6, 7]
def vocabulary : List Spelling :=
  (spans.flatMap fun s => qualities.map fun q => (⟨s,q⟩ : Spelling)).filter bounded

def aliases (d : Int) : List Spelling := vocabulary.filter (fun s => sounding s == some d)

theorem bounded_vocabulary_count : vocabulary.length = 26 := by decide

/-- An exhaustive finite census of magnitudes, including zero and octave.
The bounds exclude doubly altered and compound spellings. -/
theorem bounded_alias_census :
    ([0,1,2,3,4,5,6,7,8,9,10,11,12] : List Int).map (fun d => (aliases d).length) =
    List.replicate 13 2 := by decide

/-- Different spellings may have the same sound. This does not make their
spelling information false or useless; it is a projection collision. -/
theorem spelling_collision :
    (⟨2, .major⟩ : Spelling) ≠ ⟨3, .diminished⟩ ∧
    sounding ⟨2, .major⟩ = some 4 ∧ sounding ⟨3, .diminished⟩ = some 4 := by decide

theorem tritone_collision :
    (⟨3, .augmented⟩ : Spelling) ≠ ⟨4, .diminished⟩ ∧
    sounding ⟨3, .augmented⟩ = some 6 ∧ sounding ⟨4, .diminished⟩ = some 6 := by decide

/-- No function of sounding displacement alone can recover both intended
spellings in this explicit collision. -/
theorem no_sound_only_spelling_decoder (f : Int → Spelling) :
    ¬ (f 4 = ⟨2, .major⟩ ∧ f 4 = ⟨3, .diminished⟩) := by
  intro h
  exact spelling_collision.1 (h.1.symm.trans h.2)

/-- For a fixed diatonic span, every valid quality has a different displacement.
Thus (distance, span) is sufficient to reconstruct spelling in this grammar. -/
theorem span_and_sound_determine_quality (s : Fin 8) (a b : Quality) (d : Int)
    (ha : sounding ⟨s,a⟩ = some d) (hb : sounding ⟨s,b⟩ = some d) : a = b := by
  have heq : sounding ⟨s,a⟩ = sounding ⟨s,b⟩ := ha.trans hb.symm
  have hne : sounding ⟨s,a⟩ ≠ none := by rw [ha]; simp
  clear ha hb
  revert heq hne
  fin_cases s <;> cases a <;> cases b <;> decide

/-- A concrete selector matching the Python rule benchmark. The count is
one interval-family test plus each visited equality test. Baseline lookup
and subtraction are separate operations. -/
def selectionTrace (s : Fin 8) (d : Int) : Option Quality × Nat :=
  let delta := d - baseline s
  if perfectFamily s then
    if delta == 0 then (some .perfect, 2)
    else if delta == 1 then (some .augmented, 3)
    else if delta == -1 then (some .diminished, 4)
    else (none, 4)
  else
    if delta == 0 then (some .major, 2)
    else if delta == -1 then (some .minor, 3)
    else if delta == 1 then (some .augmented, 4)
    else if delta == -2 then (some .diminished, 5)
    else (none, 5)

def selectionValid (s : Spelling) : Bool :=
  match sounding s with
  | some d => decide ((selectionTrace s.steps d).1 = some s.quality)
  | none => false

def selectionTests (s : Spelling) : Nat :=
  match sounding s with
  | some d => (selectionTrace s.steps d).2
  | none => 0

theorem finite_selector_correct : vocabulary.all selectionValid = true := by decide

theorem finite_selection_test_count : (vocabulary.map selectionTests).sum = 85 := by decide

/-- Cost of one explicit spelling-selection trace: a shared measurement plus
additional nonnegative work. These counts are conditional on the trace, not
on the surface vocabulary. A canonical traditional lookup can tie. -/
def traceCost (n extra : Nat) : Nat := n + extra

theorem no_extra_cost_when_canonical (n : Nat) : traceCost n 0 = n := by simp [traceCost]
theorem explicit_selection_cost (n extra : Nat) : n ≤ traceCost n extra := by
  unfold traceCost
  omega

theorem strict_trace_overhead (n extra : Nat) (h : 0 < extra) : n < traceCost n extra := by
  unfold traceCost
  omega

end V41
end MusicalCoordinates
