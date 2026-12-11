import MusicalCoordinates.PassagePerspective
import Mathlib

/-!
# Research v0.31 — Point-default triads and bounded modal ranges

One of seven permanent continent points may serve as a root. A regular
stack advances two continent points at a time. For jump counts 0..6,
the start and endpoint identify the number of jumps uniquely because
2 has inverse 4 modulo 7. Endpoint-only notation is ambiguous for
unbounded numbers of jumps; register and direction must be specified
before extending the grammar to longer stacks.

These are proofs of the typed construction model, NOT Lean certification
of the Python string/character benchmarks, cognitive superiority, or any
historical `034` code. No conjectural legacy code is interpreted.
-/

namespace MusicalCoordinates
namespace V31

/-- Zero-based permanent continent address; 0=Do, 2=Mi, 5=La. -/
abbrev Point := ZMod 7

/-- One regular jump advances exactly TWO continent positions. -/
def endpointAfter (root jumpCount : Point) : Point :=
  root + 2 * jumpCount

/-- Given an endpoint, recover the unique jump count in ZMod 7.
The inverse of two modulo seven is four. -/
def jumpsUntil (root endpoint : Point) : Point :=
  4 * (endpoint - root)

private theorem inverse_two_four : (2 : Point) * 4 = 1 := by decide
private theorem inverse_four_two : (4 : Point) * 2 = 1 := by decide

/-- Start + endpoint uniquely identifies the regular +2 jump count,
provided that jump count is interpreted in the canonical range 0..6. -/
theorem jump_count_recovered (root jumps : Point) :
    jumpsUntil root (endpointAfter root jumps) = jumps := by
  unfold jumpsUntil endpointAfter
  calc
    4 * ((root + 2 * jumps) - root) = (4 * 2) * jumps := by ring
    _ = 1 * jumps := by rw [inverse_four_two]
    _ = jumps := by ring

/-- Starting point plus the recovered number of jumps returns the
original endpoint. The endpoint can be ANY of the seven points. -/
theorem endpoint_recovered (root endpoint : Point) :
    endpointAfter root (jumpsUntil root endpoint) = endpoint := by
  unfold jumpsUntil endpointAfter
  calc
    root + 2 * (4 * (endpoint - root)) = root + (2 * 4) * (endpoint - root) := by ring
    _ = root + 1 * (endpoint - root) := by rw [inverse_two_four]
    _ = endpoint := by ring

/-- An explicitly listed regular stack. The number of sounding point
occurrences is jumpCount+1, including its starting point. -/
def regularStack (root : Point) (jumpCount : Nat) : List Point :=
  (List.range (jumpCount + 1)).map (fun k => endpointAfter root (k : Point))

/-- A *bounded* modal-range construction: start and final endpoint;
take every other continent until the endpoint is reached, using the
unique count from 0 to 6. -/
def modalRangeStack (root endpoint : Point) : List Point :=
  regularStack root (jumpsUntil root endpoint).val

/-- The two descriptions construct the SAME ordered continental points. -/
theorem range_equals_regular (root jumps : Point) :
    modalRangeStack root (endpointAfter root jumps) =
      regularStack root jumps.val := by
  unfold modalRangeStack
  rw [jump_count_recovered]

/-- Each continent in the seven-point collection has its fixed semitone
offset. The final branch is unreachable for a valid ZMod 7 value. -/
def pointSemitones (p : Point) : ZMod 12 :=
  match p.val with
  | 0 => 0
  | 1 => 2
  | 2 => 4
  | 3 => 5
  | 4 => 7
  | 5 => 9
  | 6 => 11
  | _ => 0

/-- Every collection shares the same relative construction; only the
absolute star rotation changes its sounded pitches. -/
def soundRegular (collection : ZMod 12) (root : Point)
    (jumpCount : Nat) : List (ZMod 12) :=
  (regularStack root jumpCount).map (fun p => collection + pointSemitones p)

def soundRange (collection : ZMod 12) (root endpoint : Point) : List (ZMod 12) :=
  (modalRangeStack root endpoint).map (fun p => collection + pointSemitones p)

/-- Point-and-jump and modal-range constructions also produce identical
sounding pitches in every one of the twelve collection rotations. -/
theorem range_sound_equals_regular (collection : ZMod 12)
    (root jumps : Point) :
    soundRange collection root (endpointAfter root jumps) =
      soundRegular collection root jumps.val := by
  change (modalRangeStack root (endpointAfter root jumps)).map
      (fun p => collection + pointSemitones p) =
    (regularStack root jumps.val).map
      (fun p => collection + pointSemitones p)
  rw [range_equals_regular]

/-- Active collection rotation adds the same chromatic displacement to
every sounding pitch but does not change the relative construction. -/
theorem regular_stack_transposes (collection delta : ZMod 12)
    (root : Point) (jumps : Nat) :
    soundRegular (collection + delta) root jumps =
      (soundRegular collection root jumps).map (fun pitch => pitch + delta) := by
  simp [soundRegular, List.map_map, add_assoc, add_comm, add_left_comm]

/-- Modal home is independent of chord root and construction instructions. -/
structure ConstructionFrame where
  collection : ZMod 12
  home : Fin 7
  root : Point
  jumps : Point
  deriving DecidableEq

def soundFrame (f : ConstructionFrame) : List (ZMod 12) :=
  soundRegular f.collection f.root f.jumps.val

theorem home_does_not_change_chord (f : ConstructionFrame)
    (nextHome : Fin 7) :
    soundFrame { f with home := nextHome } = soundFrame f := by
  rfl

/-- Plain point-only shorthand is a DEFINED default of two +2 jumps,
not an assertion that historical undefined codes mean this. -/
def defaultTriad (collection : ZMod 12) (root : Point) : List (ZMod 12) :=
  soundRegular collection root 2

theorem default_is_two_jumps (collection : ZMod 12) (root : Point) :
    defaultTriad collection root = soundRegular collection root 2 := by
  rfl

/-- Retain HOW a construction was declared even if the notes coincide.
The constructor tag is intentional semantic provenance. -/
inductive ConstructionInstruction where
  | defaultTriad (root : Point)
  | jumpCount (root jumps : Point)
  | modalRange (root endpoint : Point)
  deriving DecidableEq

def soundInstruction (collection : ZMod 12) :
    ConstructionInstruction → List (ZMod 12)
  | .defaultTriad root => defaultTriad collection root
  | .jumpCount root jumps => soundRegular collection root jumps.val
  | .modalRange root endpoint => soundRange collection root endpoint

/-- Two syntactically distinct author-declared instructions may produce
identical pitches. A pitch-only decoder cannot reconstruct the tag. -/
theorem count_and_range_sounds_match (collection : ZMod 12)
    (root jumps : Point) :
    soundInstruction collection (.jumpCount root jumps) =
      soundInstruction collection (.modalRange root (endpointAfter root jumps)) := by
  change soundRegular collection root jumps.val =
    soundRange collection root (endpointAfter root jumps)
  exact (range_sound_equals_regular collection root jumps).symm

theorem count_and_range_are_distinct (root jumps : Point) :
    (ConstructionInstruction.jumpCount root jumps) ≠
      ConstructionInstruction.modalRange root (endpointAfter root jumps) := by
  simp

/-- One more full cycle in the step count has the same point endpoint.
Thus an endpoint alone cannot recover unbounded counts or register. -/
theorem endpoint_7_jumps_repeats_start (root : Point) :
    endpointAfter root (7 : Point) = endpointAfter root (0 : Point) := by
  have h : (7 : Point) = 0 := by decide
  simp only [h]
  rfl

end V31
end MusicalCoordinates
