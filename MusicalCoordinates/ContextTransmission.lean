import MusicalCoordinates.CollectionTransitions

/-! Stage II-C. Registered pitches and authored collection/home declarations.
No ordinal labels are used. List structure preserves event boundaries, order
and repeated pitches. This is not a model of rhythm or full score notation. -/
namespace MusicalCoordinates
namespace V44

structure Section where
  anchor : Int
  home : Option Nat
  events : List (List Int)
  deriving DecidableEq, Repr

/-- An independently declared anchor and home with relative payload. -/
structure PlanetSection where
  anchor : Int
  home : Option Nat
  events : List (List Int)
  deriving DecidableEq, Repr

def toPlanet (s : Section) : PlanetSection :=
  ⟨s.anchor, s.home, s.events.map (fun ev => ev.map (fun p => p - s.anchor))⟩

def toStar (s : PlanetSection) : Section :=
  ⟨s.anchor, s.home, s.events.map (fun ev => ev.map (fun p => s.anchor + p))⟩

theorem notes_star_roundtrip (a : Int) (xs : List Int) :
    (xs.map (fun p => p - a)).map (fun p => a + p) = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.map_cons, ih]
    have hx : a + (x - a) = x := by omega
    rw [hx]

theorem notes_planet_roundtrip (a : Int) (xs : List Int) :
    (xs.map (fun p => a + p)).map (fun p => p - a) = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.map_cons, ih]
    have hx : a + x - a = x := by omega
    rw [hx]

theorem events_star_roundtrip (a : Int) (xs : List (List Int)) :
    (xs.map (fun ev => ev.map (fun p => p - a))).map
      (fun ev => ev.map (fun p => a + p)) = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [List.map_cons, notes_star_roundtrip, ih]

theorem events_planet_roundtrip (a : Int) (xs : List (List Int)) :
    (xs.map (fun ev => ev.map (fun p => a + p))).map
      (fun ev => ev.map (fun p => p - a)) = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [List.map_cons, notes_planet_roundtrip, ih]

theorem star_roundtrip (s : Section) : toStar (toPlanet s) = s := by
  cases s with
  | mk a h es =>
    simp only [toStar, toPlanet, events_star_roundtrip]

theorem planet_roundtrip (s : PlanetSection) : toPlanet (toStar s) = s := by
  cases s with
  | mk a h es =>
    simp only [toStar, toPlanet, events_planet_roundtrip]

theorem planet_encoding_injective : Function.Injective toPlanet := by
  intro x y h
  have h' := congrArg toStar h
  simpa only [star_roundtrip] using h'

def encodePassage (xs : List Section) : List PlanetSection := xs.map toPlanet
def decodePassage (xs : List PlanetSection) : List Section := xs.map toStar

theorem passage_roundtrip (xs : List Section) : decodePassage (encodePassage xs) = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    change toStar (toPlanet x) :: decodePassage (encodePassage xs) = x :: xs
    rw [star_roundtrip, ih]

/-- Even this stronger pitch-only projection retains section and event boundaries. -/
def forgetContext (xs : List Section) : List (List (List Int)) :=
  xs.map Section.events

def emC : Section := ⟨60, some 0, [[64, 67, 71]]⟩
def emG : Section := ⟨55, some 0, [[64, 67, 71]]⟩
def emD : Section := ⟨62, some 0, [[64, 67, 71]]⟩

theorem collection_collision : forgetContext [emC] = forgetContext [emG] := by rfl

theorem distinct_collections : [emC] ≠ [emG] := by decide

theorem home_collision :
    forgetContext [emC] = forgetContext [⟨60, some 5, [[64,67,71]]⟩] := by rfl

theorem home_distinct : emC ≠ ⟨60, some 5, [[64,67,71]]⟩ := by decide

theorem change_schedule_collision :
    forgetContext [emC,emG,emD] = forgetContext [emC,emC,emC] := by rfl

theorem change_schedule_distinct : [emC,emG,emD] ≠ [emC,emC,emC] := by decide

theorem no_pitch_only_decoder :
    ¬ ∃ decode : List (List (List Int)) → List Section,
        ∀ xs, decode (forgetContext xs) = xs := by
  rintro ⟨decode, h⟩
  apply distinct_collections
  calc
    [emC] = decode (forgetContext [emC]) := (h _).symm
    _ = decode (forgetContext [emG]) := congrArg decode collection_collision
    _ = [emG] := h _

/-- If metadata repairs a lossy projection, it must distinguish collisions. -/
theorem metadata_must_distinguish {α : Type} (meta : List Section → α)
    (decode : List (List (List Int)) × α → List Section)
    (correct : ∀ xs, decode (forgetContext xs, meta xs) = xs)
    (x y : List Section) (same : forgetContext x = forgetContext y)
    (different : x ≠ y) : meta x ≠ meta y := by
  intro hm
  apply different
  calc
    x = decode (forgetContext x, meta x) := (correct x).symm
    _ = decode (forgetContext y, meta y) := by rw [same, hm]
    _ = y := correct y

/-- No change to registered interval distances when context changes. -/
theorem displacement_preserved (a x y : Int) : (y-a)-(x-a) = y-x := by omega

/-- For a fixed list of voices, repeated queries of the opposite frame
can be served by converting each voice once and retaining its result. -/
def repeatedConversions (voices rounds : Nat) : Nat := voices * rounds
def retainedConversions (voices : Nat) : Nat := voices

theorem repeated_query_bound (voices extraRounds : Nat) :
    retainedConversions voices ≤ repeatedConversions voices (extraRounds + 1) := by
  unfold retainedConversions repeatedConversions
  rw [Nat.mul_add, Nat.mul_one]
  omega

theorem repeated_query_strict (voices extraRounds : Nat) (h : 0 < voices) :
    retainedConversions voices < repeatedConversions voices (extraRounds + 1 + 1) := by
  unfold retainedConversions repeatedConversions
  rw [Nat.mul_succ, Nat.mul_succ]
  omega

end V44
end MusicalCoordinates
