import MusicalCoordinates.PentatonicRotation

/-!
# Two complete chromatic address enumerations

A `Fin 12` here indexes the exactly twelve VALID symbolic addresses.
`pentAddress` and `solfaAddress` give their real (point,inset) names.
The index is not a musical scale-degree; the pair is the musical address.
This approach ensures invalid pairs like P5 `2.2` cannot be constructed.
-/

namespace MusicalCoordinates

/-- Canonical order from v0.2: 1,1.1,2,2.1,3,3.1,3.2,
    4,4.1,5,5.1,5.2.  Insets are structural, not decimal fractions. -/
def pentAddress (a : Fin 12) : Nat × Nat :=
  match a.val with
  | 0 => (1,0)
  | 1 => (1,1)
  | 2 => (2,0)
  | 3 => (2,1)
  | 4 => (3,0)
  | 5 => (3,1)
  | 6 => (3,2)
  | 7 => (4,0)
  | 8 => (4,1)
  | 9 => (5,0)
  | 10 => (5,1)
  | _ => (5,2)

/-- Primary offsets in the five-point major-pentatonic frame. -/
def pentPrimaryOffset (point : Nat) : PitchClass :=
  match point with
  | 1 => 0
  | 2 => 2
  | 3 => 4
  | 4 => 7
  | 5 => 9
  | _ => 0  -- unreachable from canonical pentAddress

/-- Decode the structural address via its primary point and sand inset. -/
def pentOffset (a : Fin 12) : PitchClass :=
  pentPrimaryOffset (pentAddress a).1 + ((pentAddress a).2 : PitchClass)

/-- C-origin P5 addresses are all different sounding pitch classes. -/
theorem pent_addresses_injective : Function.Injective pentOffset := by
  decide

/-- Every chromatic pitch class has a P5 primary or sand address. -/
theorem pent_addresses_surjective : Function.Surjective pentOffset := by
  decide

/-- Explicit origin matters; the address's inset is structural. -/
def pentDecode (origin : PitchClass) (a : Fin 12) : PitchClass :=
  origin + pentOffset a

/-- Injectivity survives all twelve origin rotations. -/
theorem pent_decode_injective (origin : PitchClass) :
    Function.Injective (pentDecode origin) := by
  intro a b h
  exact pent_addresses_injective (add_left_cancel h)

/-- The twelve valid P5 addresses cover all pitches at every origin. -/
theorem pent_decode_surjective (origin : PitchClass) :
    Function.Surjective (pentDecode origin) := by
  intro p
  obtain ⟨a, ha⟩ := pent_addresses_surjective (p - origin)
  refine ⟨a, ?_⟩
  calc
    pentDecode origin a = origin + pentOffset a := rfl
    _ = origin + (p - origin) := congrArg (fun x => origin + x) ha
    _ = p := by ring

/-- Canonical S7 address order: 1,1.,2,2.,3,4,4.,5,5.,6,6.,7. -/
def solfaAddress (a : Fin 12) : Nat × Nat :=
  match a.val with
  | 0 => (1,0)
  | 1 => (1,1)
  | 2 => (2,0)
  | 3 => (2,1)
  | 4 => (3,0)
  | 5 => (4,0)
  | 6 => (4,1)
  | 7 => (5,0)
  | 8 => (5,1)
  | 9 => (6,0)
  | 10 => (6,1)
  | _ => (7,0)

/-- Primary offsets of Do..Ti. -/
def solfaPrimaryOffset (point : Nat) : PitchClass :=
  match point with
  | 1 => 0
  | 2 => 2
  | 3 => 4
  | 4 => 5
  | 5 => 7
  | 6 => 9
  | 7 => 11
  | _ => 0  -- unreachable from canonical solfaAddress

def solfaOffset (a : Fin 12) : PitchClass :=
  solfaPrimaryOffset (solfaAddress a).1 + ((solfaAddress a).2 : PitchClass)

theorem solfa_addresses_injective : Function.Injective solfaOffset := by
  decide

theorem solfa_addresses_surjective : Function.Surjective solfaOffset := by
  decide

def solfaDecode (origin : PitchClass) (a : Fin 12) : PitchClass :=
  origin + solfaOffset a

theorem solfa_decode_injective (origin : PitchClass) :
    Function.Injective (solfaDecode origin) := by
  intro a b h
  exact solfa_addresses_injective (add_left_cancel h)

theorem solfa_decode_surjective (origin : PitchClass) :
    Function.Surjective (solfaDecode origin) := by
  intro p
  obtain ⟨a, ha⟩ := solfa_addresses_surjective (p - origin)
  refine ⟨a, ?_⟩
  calc
    solfaDecode origin a = origin + solfaOffset a := rfl
    _ = origin + (p - origin) := congrArg (fun x => origin + x) ha
    _ = p := by ring

end MusicalCoordinates
