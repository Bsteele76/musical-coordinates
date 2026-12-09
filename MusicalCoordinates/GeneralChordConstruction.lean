import MusicalCoordinates.EqualInformationCosts

/-!
# v0.11 — constructive, source-relative chord instructions

A chord has an independently chosen collection, modal center, sounding root,
author-declared source point, onset and duration. Each additional tone is
identified by a diatonic step from the selected source point plus a chromatic
alteration in ZMod 12. In particular, any list of additional pitch classes,
with a chosen root, can be constructed from EVERY source perspective.

The `indexedStack` constructor assigns the default +2,+4,+6,... steps to the
additional tones. Other step assignments remain legal and semantically distinct.
This is a general, explicit construction grammar, not a proof of brevity or of
all conceivable historical/compositional procedures. The sounding result is
pitch-class based; registered notes/voicings require a separate information tier.
-/

namespace MusicalCoordinates
namespace V11

/-- Sounding target pitch with an author-selected diatonic step. -/
structure IndexedPitch where
  step : Int
  pitch : PitchClass
  deriving DecidableEq

/-- A constructive instruction: diatonic step and chromatic alteration. -/
structure ToneInstruction where
  step : Int
  alteration : PitchClass
  deriving DecidableEq

/-- A chosen source can be any of the seven permanent diatonic points.
    Steps beyond six wrap in pitch class; octave/register is not encoded. -/
def templateOffset (source : Fin 7) (step : Int) : PitchClass :=
  s7OffsetAt (source.val + (step % 7).toNat) - s7OffsetAt source.val

def realizeTone (root : PitchClass) (source : Fin 7)
    (instruction : ToneInstruction) : PitchClass :=
  root + templateOffset source instruction.step + instruction.alteration

def offsetFor (root : PitchClass) (source : Fin 7)
    (step : Int) (pitch : PitchClass) : PitchClass :=
  pitch - (root + templateOffset source step)

/-- Any pitch can be reached by a declared step plus a chromatic adjustment. -/
theorem realize_offsetFor (root : PitchClass) (source : Fin 7)
    (step : Int) (pitch : PitchClass) :
    realizeTone root source ⟨step, offsetFor root source step pitch⟩ = pitch := by
  simp only [realizeTone, offsetFor]
  ring

/-- Chromatic adjustment is preserved by constructing and recovering a tone. -/
theorem offsetFor_realize (root : PitchClass) (source : Fin 7)
    (step : Int) (alteration : PitchClass) :
    offsetFor root source step (realizeTone root source ⟨step, alteration⟩) =
      alteration := by
  simp only [realizeTone, offsetFor]
  ring

def encodeTones (root : PitchClass) (source : Fin 7)
    (notes : List IndexedPitch) : List ToneInstruction :=
  notes.map (fun n => ⟨n.step, offsetFor root source n.step n.pitch⟩)

def decodeTones (root : PitchClass) (source : Fin 7)
    (instructions : List ToneInstruction) : List IndexedPitch :=
  instructions.map (fun i => ⟨i.step, realizeTone root source i⟩)

/-- No indexed sounding pitch is lost in the forward construction. -/
theorem decode_encode_tones (root : PitchClass) (source : Fin 7)
    (notes : List IndexedPitch) :
    decodeTones root source (encodeTones root source notes) = notes := by
  induction notes with
  | nil => rfl
  | cons n ns ih =>
    -- Unfold a single list cell instead of asking `simp` to rewrite a
    -- composed map across the entire tail. The induction hypothesis then
    -- identifies the tail, while `realize_offsetFor` handles the head.
    change (⟨n.step,
       realizeTone root source
         ⟨n.step, offsetFor root source n.step n.pitch⟩⟩ : IndexedPitch)
       :: decodeTones root source (encodeTones root source ns) = n :: ns
    rw [ih]
    cases n with
    | mk step pitch =>
      simp only [realize_offsetFor]

/-- No author-selected diatonic step or alteration is lost in the reverse. -/
theorem encode_decode_tones (root : PitchClass) (source : Fin 7)
    (instructions : List ToneInstruction) :
    encodeTones root source (decodeTones root source instructions) = instructions := by
  induction instructions with
  | nil => rfl
  | cons i is ih =>
    -- A single decoded instruction expands to one list cell. Prove the
    -- tail via induction and recover the head's alteration algebraically.
    change (⟨i.step,
       offsetFor root source i.step (realizeTone root source i)⟩ : ToneInstruction)
       :: encodeTones root source (decodeTones root source is) = i :: is
    rw [ih]
    cases i with
    | mk step alteration =>
      simp only [offsetFor_realize]

/-- Full intended chord: the selected source point is not inferred from sound. -/
structure Meaning where
  context : V09.PerspectiveMeaning
  extraTones : List IndexedPitch
  durationTicks : Nat
  deriving DecidableEq

/-- Source-relative construction packet; collection, mode, root and onset are
    carried by the existing verified V09 perspective packet. -/
structure Message where
  context : V09.PerspectiveMessage
  instructions : List ToneInstruction
  durationTicks : Nat
  deriving DecidableEq

def encode (m : Meaning) : Message :=
  ⟨V09.encode m.context,
   encodeTones m.context.root m.context.sourcePoint m.extraTones,
   m.durationTicks⟩

def decode (m : Message) : Meaning :=
  let context := V09.decode m.context
  ⟨context, decodeTones context.root context.sourcePoint m.instructions,
   m.durationTicks⟩

/-- All declared fields and all per-tone construction choices round-trip. -/
theorem decode_encode (m : Meaning) : decode (encode m) = m := by
  cases m with
  | mk context extraTones durationTicks =>
    simp [encode, decode, V09.decode_encode, decode_encode_tones]

theorem encode_decode (m : Message) : encode (decode m) = m := by
  cases m with
  | mk context instructions durationTicks =>
    simp [encode, decode, V09.encode_decode, encode_decode_tones]

theorem encoding_injective : Function.Injective encode := by
  intro a b hab
  have hd := congrArg decode hab
  simpa only [decode_encode] using hd

theorem encoding_surjective : Function.Surjective encode := by
  intro m
  exact ⟨decode m, encode_decode m⟩

/-- Assign the +2,+4,+6,... regular stack step skeleton to any extra tones.
    Per-tone alterations can then reach any desired pitch classes. -/
def indexedStack : Nat → List PitchClass → List IndexedPitch
  | _, [] => []
  | i, p :: ps => ⟨2 * (i : Int), p⟩ :: indexedStack (i + 1) ps

theorem indexedStack_pitches (i : Nat) (pitches : List PitchClass) :
    (indexedStack i pitches).map IndexedPitch.pitch = pitches := by
  induction pitches generalizing i with
  | nil => rfl
  | cons p ps ih =>
    simp [indexedStack, ih]

def canonicalMeaning (context : V09.PerspectiveMeaning)
    (extra : List PitchClass) (durationTicks : Nat) : Meaning :=
  ⟨context, indexedStack 1 extra, durationTicks⟩

def sounding (m : Meaning) : List PitchClass :=
  m.context.root :: m.extraTones.map IndexedPitch.pitch

/-- For every parent, modal center, ROOT, source point and selected list of
    extra sounding pitches, there exists a losslessly decoded construction.
    In particular this holds for all 3–7-note sets with a chosen sounding root
    (extra length 2–6, distinct extras, no root duplication). -/
theorem every_source_can_construct
    (context : V09.PerspectiveMeaning) (extra : List PitchClass)
    (durationTicks : Nat) :
    sounding (decode (encode (canonicalMeaning context extra durationTicks))) =
      context.root :: extra := by
  rw [decode_encode]
  simp [sounding, canonicalMeaning, indexedStack_pitches]

/-- Same sound need not determine the chosen construction source. -/
def ionianIntent : Meaning :=
  ⟨V09.ionianIntent, indexedStack 1 [1, 4], 48⟩

def lydianIntent : Meaning :=
  ⟨V09.lydianIntent, indexedStack 1 [1, 4], 48⟩

theorem example_intents_differ : ionianIntent ≠ lydianIntent := by decide

theorem example_sounds_equal : sounding ionianIntent = sounding lydianIntent := by
  decide

theorem sounding_not_injective : ¬ Function.Injective sounding := by
  intro h
  exact example_intents_differ (h example_sounds_equal)

/-- Number of contextual, rooted 3–7-note descriptions after multiplying
    by seven independently chosen source perspectives. Other choices of
    per-tone steps create MORE possible construction descriptions. -/
theorem seven_source_contextual_case_count :
    (3 * Nat.choose 12 3 + 4 * Nat.choose 12 4 +
     5 * Nat.choose 12 5 + 6 * Nat.choose 12 6 +
     7 * Nat.choose 12 7) * 12 * 7 * 7 = 10400544 := by
  decide

end V11
end MusicalCoordinates
