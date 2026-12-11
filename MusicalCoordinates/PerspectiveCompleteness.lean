import MusicalCoordinates.SemanticRuleBridge
import Mathlib

/-!
# Research v0.27 — Perspective-complete musical coordinates

The mathematical claims here are exact claims about the defined 12-pitch,
seven-continent and five-ocean coordinate maps.  They do NOT show that a
conventional system cannot implement the same transformations; nor do they
prove cognitive advantage, compositional intention, or a historical chord
shorthand decoder.  Source mode letters i d p y x a n were supplied by the
user; `v` is NOT among the seven and remains an uninterpreted older artifact.
-/

namespace MusicalCoordinates
namespace V27

abbrev PitchClass := ZMod 12

/-- A collection's reference origin is a pitch class. Encoding selects an
    address relative to that origin, including all five ocean addresses. -/
def address (collection pitch : PitchClass) : PitchClass := pitch - collection

def sounding (collection relativeAddress : PitchClass) : PitchClass :=
  collection + relativeAddress

/-- Perspective completeness: EVERY pitch class has an address in EVERY
    collection, without assuming that the pitch is in the seven-note set. -/
theorem decode_encode_any_pitch (collection pitch : PitchClass) :
    sounding collection (address collection pitch) = pitch := by
  unfold sounding address
  abel

/-- The address of a decoded note returns exactly the supplied address. -/
theorem encode_decode_any_address (collection a : PitchClass) :
    address collection (sounding collection a) = a := by
  unfold sounding address
  abel

/-- The change of collection frame is passive: notes don't move. -/
def reframe (oldCollection newCollection a : PitchClass) : PitchClass :=
  address newCollection (sounding oldCollection a)

theorem reframe_preserves_sound (oldCollection newCollection a : PitchClass) :
    sounding newCollection (reframe oldCollection newCollection a) =
      sounding oldCollection a := by
  unfold reframe
  rw [decode_encode_any_pitch]

theorem reframe_roundtrip (oldCollection newCollection a : PitchClass) :
    reframe newCollection oldCollection (reframe oldCollection newCollection a) = a := by
  unfold reframe
  rw [decode_encode_any_pitch, encode_decode_any_address]

/-- Every one of the twelve positions may be chosen as a measuring anchor,
    regardless of continent/ocean membership in the collection. -/
theorem any_anchor_recovers_target (anchor target : PitchClass) :
    anchor + (target - anchor) = target := by
  abel

/-- Exact chromatic interval is invariant under any passive frame change. -/
theorem relative_chromatic_distance (collection p q : PitchClass) :
    address collection q - address collection p = q - p := by
  unfold address
  abel

/-- Active transposition: retain the relative address and move the frame. -/
theorem transpose_collection_moves_sound (collection a t : PitchClass) :
    sounding (collection + t) a = sounding collection a + t := by
  unfold sounding
  abel

/-- Modal-home selection is metadata, not an alteration of pitch addresses. -/
structure Frame where
  collection : PitchClass
  modalHome : Fin 7
  deriving DecidableEq

def soundInFrame (f : Frame) (a : PitchClass) : PitchClass :=
  sounding f.collection a

theorem changing_home_preserves_note (f : Frame) (newHome : Fin 7)
    (a : PitchClass) :
    soundInFrame { f with modalHome := newHome } a = soundInFrame f a := by
  rfl

/-- The same universal round-trip holds for sequences, not just notes. -/
def encodeSequence (collection : PitchClass) (ps : List PitchClass) :
    List PitchClass := ps.map (address collection)

def decodeSequence (collection : PitchClass) (rs : List PitchClass) :
    List PitchClass := rs.map (sounding collection)

theorem all_sequences_recover (collection : PitchClass)
    (ps : List PitchClass) :
    decodeSequence collection (encodeSequence collection ps) = ps := by
  induction ps with
  | nil => rfl
  | cons p rest ih =>
      change sounding collection (address collection p) ::
        decodeSequence collection (encodeSequence collection rest) = p :: rest
      rw [decode_encode_any_pitch]
      exact congrArg (List.cons p) ih

/-- The seven permanently named continent offsets (C-reference pitch classes). -/
def continentSemitones : Nat → Nat
  | 0 => 0   -- Do / Ionian
  | 1 => 2   -- Re / Dorian
  | 2 => 4   -- Mi / Phrygian
  | 3 => 5   -- Fa / Lydian
  | 4 => 7   -- Sol / Mixolydian
  | 5 => 9   -- La / Aeolian
  | 6 => 11  -- Ti / Locrian
  | _ => 0

def continentOffset (i : Fin 7) : PitchClass :=
  (continentSemitones i.val : PitchClass)

/-- Zero-based internally; the user-facing permanent addresses are 1..7. -/
def advanceContinent (start : Fin 7) (steps : Nat) : Fin 7 :=
  ⟨(start.val + steps) % 7, Nat.mod_lt _ (by decide)⟩

/-- A regular continental step count uniquely determines a semitone
    difference when its starting continent is specified. -/
def continentInterval (start : Fin 7) (steps : Nat) : PitchClass :=
  continentOffset (advanceContinent start steps) - continentOffset start

/-- The starting point, continental step count, and fixed map determine
    the exact sounding pitch-class displacement with no quality label. -/
theorem continent_distance_decodes (collection : PitchClass)
    (start : Fin 7) (steps : Nat) :
    sounding collection (continentOffset (advanceContinent start steps)) =
      sounding collection (continentOffset start) +
        continentInterval start steps := by
  unfold sounding continentInterval
  abel

/-- Full continental cycle returns to the same pitch class. -/
theorem seven_steps_return (start : Fin 7) :
    advanceContinent start 7 = start := by
  fin_cases start <;> decide

/-- The asymmetric map yields exactly two lengths for each nonzero
    forward step count (a finite fact, not a universal interval claim). -/
theorem one_step_short_or_long (start : Fin 7) :
    continentInterval start 1 = 1 ∨ continentInterval start 1 = 2 := by
  fin_cases start <;> decide

theorem two_steps_short_or_long (start : Fin 7) :
    continentInterval start 2 = 3 ∨ continentInterval start 2 = 4 := by
  fin_cases start <;> decide

theorem three_steps_short_or_long (start : Fin 7) :
    continentInterval start 3 = 5 ∨ continentInterval start 3 = 6 := by
  fin_cases start <;> decide

theorem four_steps_short_or_long (start : Fin 7) :
    continentInterval start 4 = 6 ∨ continentInterval start 4 = 7 := by
  fin_cases start <;> decide

theorem five_steps_short_or_long (start : Fin 7) :
    continentInterval start 5 = 8 ∨ continentInterval start 5 = 9 := by
  fin_cases start <;> decide

theorem six_steps_short_or_long (start : Fin 7) :
    continentInterval start 6 = 10 ∨ continentInterval start 6 = 11 := by
  fin_cases start <;> decide

/-- Positive octave-aware lift: after seven steps, add exactly twelve
    registered semitones. Negative steps are handled separately by signed
    registered-distance arithmetic, not by this Nat-only function. -/
def liftedContinent (start : Fin 7) (steps : Nat) : Nat :=
  12 * ((start.val + steps) / 7) +
    continentSemitones ((start.val + steps) % 7)

theorem seven_steps_one_octave (start : Fin 7) :
    liftedContinent start 7 = liftedContinent start 0 + 12 := by
  fin_cases start <;> decide

/-- The five chromatic oceans are the remaining offsets in the same
    twelve-location collection: De, Ri, Fo, Sa, Li. -/
def oceanSemitones : Nat → Nat
  | 0 => 1
  | 1 => 3
  | 2 => 6
  | 3 => 8
  | 4 => 10
  | _ => 0

def oceanOffset (i : Fin 5) : PitchClass :=
  (oceanSemitones i.val : PitchClass)

/-- The next encountered continent moving upward from an ocean. -/
def nextContinent (o : Fin 5) : Fin 7 :=
  match o.val with
  | 0 => ⟨1, by decide⟩  -- De -> Re
  | 1 => ⟨2, by decide⟩  -- Ri -> Mi
  | 2 => ⟨4, by decide⟩  -- Fo -> Sol
  | 3 => ⟨5, by decide⟩  -- Sa -> La
  | _ => ⟨6, by decide⟩  -- Li -> Ti

/-- Ocean-origin CONVENTION: 0 is the ocean itself, +1 is the next
    continent, +2 the one after that. This is not 7-ocean cyclic stepping. -/
def oceanDestination (o : Fin 5) (steps : Nat) : PitchClass :=
  if steps = 0 then oceanOffset o
  else continentOffset (advanceContinent (nextContinent o) (steps - 1))

def oceanInterval (o : Fin 5) (steps : Nat) : PitchClass :=
  oceanDestination o steps - oceanOffset o

theorem ocean_distance_decodes (collection : PitchClass)
    (o : Fin 5) (steps : Nat) :
    sounding collection (oceanDestination o steps) =
      sounding collection (oceanOffset o) + oceanInterval o steps := by
  unfold sounding oceanInterval
  abel

theorem ocean_zero_is_origin (o : Fin 5) :
    oceanDestination o 0 = oceanOffset o := by
  simp [oceanDestination]

theorem first_ocean_step_is_one_semitone (o : Fin 5) :
    oceanInterval o 1 = 1 := by
  fin_cases o <;> decide

/-- User-authored permanent mode letters, not an inferred chord grammar. -/
def modeLetter (p : Fin 7) : String :=
  match p.val with
  | 0 => "i"   -- Ionian
  | 1 => "d"   -- Dorian
  | 2 => "p"   -- Phrygian
  | 3 => "y"   -- Lydian
  | 4 => "x"   -- Mixolydian
  | 5 => "a"   -- Aeolian
  | _ => "n"   -- Locrian

def modeFromLetter (s : String) : Option (Fin 7) :=
  if s == "i" then some ⟨0, by decide⟩
  else if s == "d" then some ⟨1, by decide⟩
  else if s == "p" then some ⟨2, by decide⟩
  else if s == "y" then some ⟨3, by decide⟩
  else if s == "x" then some ⟨4, by decide⟩
  else if s == "a" then some ⟨5, by decide⟩
  else if s == "n" then some ⟨6, by decide⟩
  else none

theorem every_mode_letter_roundtrips (p : Fin 7) :
    modeFromLetter (modeLetter p) = some p := by
  fin_cases p <;> decide

theorem v_is_not_a_mode_letter : modeFromLetter "v" = none := by rfl

/-- A construction records the viewpoint (starting continent) and
    its exact steps, NOT just the sounding pitch classes. -/
structure ContinentalConstruction where
  viewpoint : Fin 7
  offsets : List Nat
  deriving DecidableEq

def soundConstruction (collection : PitchClass)
    (c : ContinentalConstruction) : List PitchClass :=
  c.offsets.map (fun d => collection + continentOffset (advanceContinent c.viewpoint d))

theorem transposing_construction (collection t : PitchClass)
    (c : ContinentalConstruction) :
    soundConstruction (collection + t) c =
      (soundConstruction collection c).map (fun p => p + t) := by
  simp [soundConstruction, List.map_map, add_assoc, add_comm, add_left_comm]

/-- C-E-G measured from Do (0, +2, +4 continental steps). -/
def doView : ContinentalConstruction :=
  ⟨⟨0, by decide⟩, [0, 2, 4]⟩

/-- The same C-E-G measured from Mi (+5, 0, +2 continental steps).
    This is a possible analytic viewpoint, not an attribution of intention. -/
def miView : ContinentalConstruction :=
  ⟨⟨2, by decide⟩, [5, 0, 2]⟩

theorem perspectives_are_distinct : doView ≠ miView := by decide

theorem perspectives_same_sounding_C :
    soundConstruction 0 doView = soundConstruction 0 miView := by decide

theorem do_view_c_major_pitch_classes :
    soundConstruction 0 doView = [0, 4, 7] := by decide

/-- The underlying author-chosen construction can be recovered when kept
    as typed data: decoding pitches alone is NOT claimed to be injective. -/
structure AnnotatedSound where
  construction : ContinentalConstruction
  notes : List PitchClass
  deriving DecidableEq

def preserveView (collection : PitchClass)
    (c : ContinentalConstruction) : AnnotatedSound :=
  ⟨c, soundConstruction collection c⟩

theorem preserve_viewpoint (collection : PitchClass)
    (c : ContinentalConstruction) :
    (preserveView collection c).construction = c := by rfl

theorem same_notes_do_not_fix_viewpoint :
    (preserveView 0 doView).notes = (preserveView 0 miView).notes ∧
    (preserveView 0 doView).construction ≠
      (preserveView 0 miView).construction := by
  constructor
  · exact perspectives_same_sounding_C
  · exact perspectives_are_distinct

end V27
end MusicalCoordinates
