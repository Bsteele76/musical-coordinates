import MusicalCoordinates.CompactConstruction

/-!
# v0.13 — inherited frame declarations across ordered passages

A frame is declared on the first event and whenever it changes. Otherwise a
`reused` token inherits the preceding frame. The abstract packet round-trip
below holds for arbitrary payloads. Separately, v0.12 compact chord packets
round-trip arbitrary lists of musical meanings.

The Python implementation serializes actual event strings, tests canonical
parsing, and measures codepoints. This Lean module is NOT a proof of its text
parser, its character counts, or human reading/learning improvements.
-/
namespace MusicalCoordinates
namespace V13

abbrev Frame := Nat × Nat

structure Event (α : Type) where
  frame : Frame
  payload : α

inductive Packet (α : Type) where
  | declared (frame : Frame) (payload : α)
  | reused (payload : α)

def encodeOne {α : Type} (previous : Option Frame) (e : Event α) : Packet α :=
  if previous = some e.frame then .reused e.payload
  else .declared e.frame e.payload

def decodeOne {α : Type} (previous : Option Frame) (p : Packet α) :
    Option (Event α) :=
  match p with
  | .declared f x => some ⟨f, x⟩
  | .reused x => previous.map (fun f => ⟨f, x⟩)

/-- A frame is omitted only when it is supplied by the immediately previous
    event. Both explicit and inherited alternatives decode losslessly. -/
theorem decode_encode_one {α : Type} (previous : Option Frame) (e : Event α) :
    decodeOne previous (encodeOne previous e) = some e := by
  cases e with
  | mk f x =>
    by_cases h : previous = some f
    · simp [encodeOne, decodeOne, h]
    · simp [encodeOne, decodeOne, h]


/-- An initial event necessarily identifies its frame. -/
theorem first_packet_declared {α : Type} (e : Event α) :
    encodeOne none e = .declared e.frame e.payload := by
  simp [encodeOne]

/-- When the frame matches, only the payload needs retransmission. -/
theorem same_frame_reuses {α : Type} (e : Event α) :
    encodeOne (some e.frame) e = .reused e.payload := by
  simp [encodeOne]

/-- A changed or unknown frame must be explicitly declared. -/
theorem changed_frame_declared {α : Type} (previous : Option Frame)
    (e : Event α) (h : previous ≠ some e.frame) :
    encodeOne previous e = .declared e.frame e.payload := by
  simp [encodeOne, h]

def encodeAux {α : Type} (previous : Option Frame) :
    List (Event α) → List (Packet α)
  | [] => []
  | e :: rest => encodeOne previous e :: encodeAux (some e.frame) rest

def decodeAux {α : Type} (previous : Option Frame) :
    List (Packet α) → Option (List (Event α))
  | [] => some []
  | p :: rest =>
    match decodeOne previous p with
    | none => none
    | some e => (decodeAux (some e.frame) rest).map (fun xs => e :: xs)

/-- Every sequence of arbitrary frame/payload events survives frame elision. -/
theorem decode_encode_aux {α : Type} (previous : Option Frame)
    (events : List (Event α)) :
    decodeAux previous (encodeAux previous events) = some events := by
  induction events generalizing previous with
  | nil => rfl
  | cons e rest ih =>
    simp [encodeAux, decodeAux, decode_encode_one, ih]

def encodePassage {α : Type} (events : List (Event α)) : List (Packet α) :=
  encodeAux none events

def decodePassage {α : Type} (events : List (Packet α)) :
    Option (List (Event α)) :=
  decodeAux none events

theorem passage_roundtrip {α : Type} (events : List (Event α)) :
    decodePassage (encodePassage events) = some events := by
  exact decode_encode_aux none events


/-- No two distinct typed passages can receive the same packet sequence. -/
theorem passage_encoding_injective {α : Type} :
    Function.Injective (encodePassage (α := α)) := by
  intro a b h
  have d := congrArg (decodePassage (α := α)) h
  simpa [passage_roundtrip] using d

/-- Independently, the existing v0.12 compact typed chord packet is lossless
    over an arbitrary ordered passage of complete musical meanings. -/
def compactChordPassage (ms : List V11.Meaning) :
    List V12.CompactMessage := ms.map V12.encodeCompact

def expandChordPassage (ms : List V12.CompactMessage) :
    List V11.Meaning := ms.map V12.decodeCompact

theorem compact_chord_passage_roundtrip (ms : List V11.Meaning) :
    expandChordPassage (compactChordPassage ms) = ms := by
  simp [expandChordPassage, compactChordPassage, List.map_map,
    Function.comp_def, V12.compact_roundtrip]

end V13
end MusicalCoordinates
