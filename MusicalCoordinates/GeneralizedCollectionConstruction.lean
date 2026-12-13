import Mathlib

/-! v0.55. Ordered registered point walks, unrestricted signed offsets,
optional analytical context, and separate root/reference transformations.
The finite census and operation counters are independently implemented in Python. -/
namespace MusicalCoordinates
namespace V55

-- A lifted ordered collection is supplied as an integer-indexed coordinate map.
-- Actual cyclic lifts use a residue and period quotient (Python implementation).
def stackAt (liftPoint : Int → Int) (r s : Int) (k : Nat) : Int :=
  liftPoint (r + (k : Int) * s)

def parallelAt (liftPoint : Int → Int) (root source stride : Int) (k : Nat) : Int :=
  root + (stackAt liftPoint source stride k - liftPoint source)

theorem stack_starts (f : Int → Int) (r s : Int) : stackAt f r s 0 = f r := by
  simp [stackAt]

theorem parallel_starts (f : Int → Int) (r q s : Int) : parallelAt f r q s 0 = r := by
  simp [parallelAt, stackAt]

theorem parallel_native (f : Int → Int) (q s : Int) (k : Nat) :
    parallelAt f (f q) q s k = stackAt f q s k := by
  unfold parallelAt
  omega

theorem parallel_translation (f : Int → Int) (r q s delta : Int) (k : Nat) :
    parallelAt f (r + delta) q s k = parallelAt f r q s k + delta := by
  unfold parallelAt
  ring

-- Any ordered registered integer list, including negative distances and doublings,
-- can be reconstructed without a diatonic or tonal assumption.
def offsets (r : Int) (vs : List Int) : List Int := vs.map (fun v => v - r)
def realize (r : Int) (ds : List Int) : List Int := ds.map (fun d => r + d)

theorem offset_roundtrip (r : Int) (vs : List Int) : realize r (offsets r vs) = vs := by
  induction vs with
  | nil => rfl
  | cons v vs ih =>
    change (r + (v - r)) :: realize r (offsets r vs) = v :: vs
    have hv : r + (v - r) = v := by omega
    rw [ih, hv]

theorem realize_roundtrip (r : Int) (ds : List Int) : offsets r (realize r ds) = ds := by
  induction ds with
  | nil => rfl
  | cons d ds ih =>
    change (r + d - r) :: offsets r (realize r ds) = d :: ds
    have hd : r + d - r = d := by omega
    rw [ih, hd]

theorem realize_transpose (r delta : Int) (ds : List Int) :
    realize (r + delta) ds = (realize r ds).map (fun v => v + delta) := by
  induction ds with
  | nil => rfl
  | cons d ds ih =>
    change (r + delta + d) :: realize (r + delta) ds =
      (r + d + delta) :: (realize r ds).map (fun v => v + delta)
    have hd : r + delta + d = r + d + delta := by omega
    rw [ih, hd]

def toStar (a p : Int) : Int := a + p
def toPlanet (a v : Int) : Int := v - a
def toHome (h p : Int) : Int := p - h
def fromHome (h d : Int) : Int := h + d

theorem star_roundtrip (a p : Int) : toPlanet a (toStar a p) = p := by
  unfold toStar toPlanet
  omega

theorem home_roundtrip (h p : Int) : fromHome h (toHome h p) = p := by
  unfold fromHome toHome
  omega

theorem native_identity (p h1 h2 : Int) :
    fromHome h1 (toHome h1 p) = fromHome h2 (toHome h2 p) := by
  simp only [home_roundtrip]

-- Context-free results do not assert ocean membership, even if the reference
-- coordinate happens to equal a C-based conventional naming orientation.
def oceanMask (membership : Option (Int → Bool)) (vs : List Int) : Option (List Bool) :=
  membership.map (fun land => vs.map (fun v => !(land v)))

theorem no_context_no_mask (vs : List Int) : oceanMask none vs = none := rfl

theorem context_mask (land : Int → Bool) (vs : List Int) :
    oceanMask (some land) vs = some (vs.map (fun v => !(land v))) := rfl

def diaMember (v : Int) : Bool := [0,2,4,5,7,9,11].contains (v % 12)

theorem blues_geography :
    oceanMask (some diaMember) (realize 0 [0,4,7,10]) = some [false,false,false,true] ∧
    oceanMask (some diaMember) (realize 5 [0,4,7,10]) = some [false,false,false,true] ∧
    oceanMask (some diaMember) (realize 7 [0,4,7,10]) = some [false,false,false,false] := by decide

theorem la_major_geography :
    oceanMask (some diaMember) (realize 9 [0,4,7]) = some [false,true,false] := by decide

-- A template alias and an explicit offset vector have the same semantics.
-- Different authored template selections can collide in sounding output.
def minorAlias (source : Bool) : List Int := if source then [0,3,7] else [0,3,7]

theorem source_collision : realize 9 (minorAlias true) = realize 9 (minorAlias false) := by decide

theorem no_source_decoder : ¬ ∃ d : List Int → Bool, ∀ b, d (realize 9 (minorAlias b)) = b := by
  rintro ⟨d, hd⟩
  have h : true = false := calc
    true = d (realize 9 (minorAlias true)) := (hd true).symm
    _ = d (realize 9 (minorAlias false)) := congrArg d source_collision
    _ = false := hd false
  cases h

-- Concrete cyclic examples; the general gcd formula is given with an ordinary
-- arithmetic proof in the report and checked over the finite Python domain.
def orbitResidues (n stride count : Nat) : List Nat := (List.range count).map (fun k => (k * stride) % n)

theorem chromatic_stride_two : orbitResidues 12 2 6 = [0,2,4,6,8,10] := by decide

theorem diatonic_stride_two : orbitResidues 7 2 7 = [0,2,4,6,1,3,5] := by decide

theorem pentatonic_stride_two : orbitResidues 5 2 5 = [0,2,4,1,3] := by decide

end V55
end MusicalCoordinates
