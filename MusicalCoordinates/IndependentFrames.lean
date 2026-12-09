import MusicalCoordinates.PassageFrames

/-!
# v0.14 — independent collection / modal-center inheritance

The previous v0.13 typed stream omitted an entire frame only when both
components matched the previous event. Here each component is independently
reusable. Every packet preserves its payload; the first event must declare
both components. The packet round-trip is formalized for arbitrary payloads
and arbitrarily long event sequences.

The proof concerns TYPED packet semantics, not the Python textual parser,
its character-count benchmark, the adequacy of the musical event model, or
human reading/learning effects.
-/
namespace MusicalCoordinates
namespace V14

abbrev Frame := V13.Frame
abbrev Event (α : Type) := V13.Event α

inductive Packet (α : Type) where
  | full (frame : Frame) (payload : α)
  | collectionOnly (collection : Nat) (payload : α)
  | modalOnly (modal : Nat) (payload : α)
  | inheritBoth (payload : α)

def encodeOne {α : Type} (prior : Option Frame) (e : Event α) : Packet α :=
  match prior with
  | none => .full e.frame e.payload
  | some old =>
      if old.1 = e.frame.1 then
        if old.2 = e.frame.2 then .inheritBoth e.payload
        else .modalOnly e.frame.2 e.payload
      else
        if old.2 = e.frame.2 then .collectionOnly e.frame.1 e.payload
        else .full e.frame e.payload

def decodeOne {α : Type} (prior : Option Frame) (packet : Packet α) :
    Option (Event α) :=
  match packet with
  | .full frame x => some ⟨frame, x⟩
  | .collectionOnly collection x =>
      prior.map (fun old => ⟨(collection, old.2), x⟩)
  | .modalOnly modal x =>
      prior.map (fun old => ⟨(old.1, modal), x⟩)
  | .inheritBoth x => prior.map (fun old => ⟨old, x⟩)

/-- Independent inheritance preserves the entire typed event for every
    preceding state, including the unknown initial state. -/
theorem decode_encode_one {α : Type} (prior : Option Frame) (e : Event α) :
    decodeOne prior (encodeOne prior e) = some e := by
  cases e with
  | mk frame x =>
      cases frame with
      | mk c m =>
          cases prior with
          | none => rfl
          | some old =>
              cases old with
              | mk pc pm =>
                  by_cases hc : pc = c
                  · by_cases hm : pm = m
                    · simp [encodeOne, decodeOne, hc, hm]
                    · simp [encodeOne, decodeOne, hc, hm]
                  · by_cases hm : pm = m
                    · simp [encodeOne, decodeOne, hc, hm]
                    · simp [encodeOne, decodeOne, hc, hm]

/-- Neither coordinate may be inherited without a preceding event. -/
theorem first_is_full {α : Type} (e : Event α) :
    encodeOne none e = .full e.frame e.payload := by
  rfl

/-- If both components agree, the next packet inherits both. -/
theorem same_frame_inherits_both {α : Type} (e : Event α) :
    encodeOne (some e.frame) e = .inheritBoth e.payload := by
  simp [encodeOne]

/-- A modal-center change need not repeat the unchanged collection. -/
theorem modal_only_when_collection_fixed {α : Type}
    (old : Frame) (e : Event α)
    (hc : old.1 = e.frame.1) (hm : old.2 ≠ e.frame.2) :
    encodeOne (some old) e = .modalOnly e.frame.2 e.payload := by
  simp [encodeOne, hc, hm]

/-- A collection change need not repeat the unchanged modal center. -/
theorem collection_only_when_modal_fixed {α : Type}
    (old : Frame) (e : Event α)
    (hc : old.1 ≠ e.frame.1) (hm : old.2 = e.frame.2) :
    encodeOne (some old) e = .collectionOnly e.frame.1 e.payload := by
  simp [encodeOne, hc, hm]

/-- If both components change, the entire new frame is transmitted. -/
theorem both_changed_requires_full {α : Type}
    (old : Frame) (e : Event α)
    (hc : old.1 ≠ e.frame.1) (hm : old.2 ≠ e.frame.2) :
    encodeOne (some old) e = .full e.frame e.payload := by
  simp [encodeOne, hc, hm]

/-- Partial tokens cannot decode as the first event. -/
theorem initial_modal_only_rejected {α : Type} (m : Nat) (x : α) :
    decodeOne none (.modalOnly m x) = none := rfl

theorem initial_collection_only_rejected {α : Type} (c : Nat) (x : α) :
    decodeOne none (.collectionOnly c x) = none := rfl

theorem initial_inheritance_rejected {α : Type} (x : α) :
    decodeOne none (.inheritBoth x) = none := rfl

def encodeAux {α : Type} (prior : Option Frame) :
    List (Event α) → List (Packet α)
  | [] => []
  | e :: rest => encodeOne prior e :: encodeAux (some e.frame) rest

def decodeAux {α : Type} (prior : Option Frame) :
    List (Packet α) → Option (List (Event α))
  | [] => some []
  | packet :: rest =>
      match decodeOne prior packet with
      | none => none
      | some e => (decodeAux (some e.frame) rest).map (fun xs => e :: xs)

/-- Every finite sequence of independently declared frames/payloads
    round-trips, including sequences of zero or one event. -/
theorem decode_encode_aux {α : Type} (prior : Option Frame)
    (events : List (Event α)) :
    decodeAux prior (encodeAux prior events) = some events := by
  induction events generalizing prior with
  | nil => rfl
  | cons e rest ih =>
      simp [encodeAux, decodeAux, decode_encode_one, ih]

def encodePassage {α : Type} (events : List (Event α)) : List (Packet α) :=
  encodeAux none events

def decodePassage {α : Type} (packets : List (Packet α)) :
    Option (List (Event α)) :=
  decodeAux none packets

theorem passage_roundtrip {α : Type} (events : List (Event α)) :
    decodePassage (encodePassage events) = some events := by
  exact decode_encode_aux none events

/-- Exact reconstruction implies injectivity of the typed packet encoder. -/
theorem passage_encoding_injective {α : Type} :
    Function.Injective (encodePassage (α := α)) := by
  intro a b h
  have d := congrArg (decodePassage (α := α)) h
  simpa [passage_roundtrip] using d

end V14
end MusicalCoordinates
