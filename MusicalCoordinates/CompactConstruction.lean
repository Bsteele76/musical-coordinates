import MusicalCoordinates.GeneralChordConstruction

/-!
# v0.12 — default-step and zero-alteration elision, typed proof layer

This module proves a reversible DEFAULT/OVERRIDE representation for each
v0.11 author-declared tone instruction. The position `i` (1-based) supplies
the regular diatonic step +2*i and zero chromatic alteration unless explicitly
overridden. A distinct authored step is preserved, even when the audible pitch
is unchanged or the diatonic step wraps modulo seven.

Python supplies the separate text grammar: choose the shorter of indexed
sparse overrides and a trailing-trimmed positional syntax; parse both back
into the same v0.11 meaning. Its character-count results are finite Python
measurements, NOT Lean theorems about the text parser or optimal coding.
The construction remains a pitch-class model, not registered DAW voicing.
-/

namespace MusicalCoordinates
namespace V12

/-- Default authored tone from the chosen source: regular +2-point jumps,
    with no chromatic alteration. `i=1` means the second sounding tone. -/
def defaultInstruction (i : Nat) : V11.ToneInstruction :=
  ⟨(2 * i : Nat), 0⟩

/-- `none` represents a default instruction at a known list position.
    Any changed step or nonzero adjustment remains explicitly present. -/
def compressSlot (i : Nat) (tone : V11.ToneInstruction) :
    Option V11.ToneInstruction :=
  if tone = defaultInstruction i then none else some tone

def expandSlot (i : Nat) (slot : Option V11.ToneInstruction) :
    V11.ToneInstruction :=
  slot.getD (defaultInstruction i)

/-- A default tone can be carried by its position instead of another token. -/
theorem default_instruction_elided (i : Nat) :
    compressSlot i (defaultInstruction i) = none := by
  simp [compressSlot]

/-- Every authored tone instruction survives default elision. -/
theorem expand_compress_slot (i : Nat) (tone : V11.ToneInstruction) :
    expandSlot i (compressSlot i tone) = tone := by
  by_cases h : tone = defaultInstruction i
  · simp [expandSlot, compressSlot, h]
  · simp [expandSlot, compressSlot, h]

/-- The typed representation stores one default-or-override slot per tone.
    The concrete Python SERIALIZER omits default slots and their indexes. -/
def compressSlots : Nat → List V11.ToneInstruction →
    List (Option V11.ToneInstruction)
  | _, [] => []
  | i, tone :: rest => compressSlot i tone :: compressSlots (i + 1) rest

def expandSlots : Nat → List (Option V11.ToneInstruction) →
    List V11.ToneInstruction
  | _, [] => []
  | i, slot :: rest => expandSlot i slot :: expandSlots (i + 1) rest

/-- Every list of arbitrary authored steps and alterations round-trips. -/
theorem expand_compress_slots (i : Nat) (instructions : List V11.ToneInstruction) :
    expandSlots i (compressSlots i instructions) = instructions := by
  induction instructions generalizing i with
  | nil => rfl
  | cons tone rest ih =>
    change expandSlot i (compressSlot i tone) ::
      expandSlots (i + 1) (compressSlots (i + 1) rest) = tone :: rest
    rw [expand_compress_slot, ih (i + 1)]

/-- Explicit length is retained in the typed representation. The text
    serialization need not emit the absent defaults. -/
theorem compress_slots_length (i : Nat) (instructions : List V11.ToneInstruction) :
    (compressSlots i instructions).length = instructions.length := by
  induction instructions generalizing i with
  | nil => rfl
  | cons tone rest ih =>
    simp only [compressSlots, List.length_cons, ih]

/-- Context contains parent collection, independent modal center, root,
    source perspective and onset tick; duration is carried separately. -/
structure CompactMessage where
  context : V09.PerspectiveMessage
  slots : List (Option V11.ToneInstruction)
  durationTicks : Nat
  deriving DecidableEq

def compactMessage (full : V11.Message) : CompactMessage :=
  ⟨full.context, compressSlots 1 full.instructions, full.durationTicks⟩

def expandMessage (compact : CompactMessage) : V11.Message :=
  ⟨compact.context, expandSlots 1 compact.slots, compact.durationTicks⟩

/-- The typed default/override layer loses none of the full instructions. -/
theorem expand_compact_message (full : V11.Message) :
    expandMessage (compactMessage full) = full := by
  cases full with
  | mk context instructions duration =>
    simp [expandMessage, compactMessage, expand_compress_slots]

def encodeCompact (m : V11.Meaning) : CompactMessage :=
  compactMessage (V11.encode m)

def decodeCompact (m : CompactMessage) : V11.Meaning :=
  V11.decode (expandMessage m)

/-- Collection, modal center, time, source, root, every authored diatonic
    step and every chromatically adjusted sounding pitch all round-trip. -/
theorem compact_roundtrip (m : V11.Meaning) :
    decodeCompact (encodeCompact m) = m := by
  calc
    decodeCompact (encodeCompact m) =
        V11.decode (expandMessage (compactMessage (V11.encode m))) := rfl
    _ = V11.decode (V11.encode m) := by rw [expand_compact_message]
    _ = m := V11.decode_encode m

theorem compact_encoding_injective : Function.Injective encodeCompact := by
  intro a b h
  have hd := congrArg decodeCompact h
  simpa only [compact_roundtrip] using hd

/-- Arbitrary redundant `some default` slots normalize to canonical forms.
    We intentionally do not claim every arbitrary CompactMessage is canonical. -/
def normalizeMessage (c : CompactMessage) : CompactMessage :=
  compactMessage (expandMessage c)

theorem normalize_idempotent (c : CompactMessage) :
    normalizeMessage (normalizeMessage c) = normalizeMessage c := by
  simp [normalizeMessage, expand_compact_message]

end V12
end MusicalCoordinates
