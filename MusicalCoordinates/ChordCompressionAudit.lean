import Mathlib
import MusicalCoordinates.RuleComplexity
import MusicalCoordinates.SinglePlaneDistanceAlgebra
import MusicalCoordinates.ModalKnowledgeReuse

/-! v0.54: exact registered interval pairs, reversible bass-relative views,
shared chord palettes and noninjective abbreviated labels. The finite Python
slot optimizer is independent of these generic Lean lemmas. -/
namespace MusicalCoordinates
namespace V54

abbrev Tone := Int × Int

def toBass (b v : Tone) : Tone := (v.1 - b.1, v.2 - b.2)
def fromBass (b f : Tone) : Tone := (b.1 + f.1, b.2 + f.2)

theorem bass_roundtrip (b v : Tone) : fromBass b (toBass b v) = v := by
  rcases b with ⟨bd, bs⟩
  rcases v with ⟨vd, vs⟩
  change (bd + (vd - bd), bs + (vs - bs)) = (vd, vs)
  apply Prod.ext
  · change bd + (vd - bd) = vd
    omega
  · change bs + (vs - bs) = vs
    omega

theorem bass_reverse (b f : Tone) : toBass b (fromBass b f) = f := by
  rcases b with ⟨bd, bs⟩
  rcases f with ⟨fd, fs⟩
  change (bd + fd - bd, bs + fs - bs) = (fd, fs)
  apply Prod.ext
  · change bd + fd - bd = fd
    omega
  · change bs + fs - bs = fs
    omega

def toFigure (b v : Tone) : Tone :=
  (V39.encodeOrdinal (v.1 - b.1), v.2 - b.2)
def fromFigure (b f : Tone) : Tone :=
  (b.1 + V39.decodeOrdinal f.1, b.2 + f.2)

theorem figure_roundtrip (b v : Tone) : fromFigure b (toFigure b v) = v := by
  rcases b with ⟨bd, bs⟩
  rcases v with ⟨vd, vs⟩
  change (bd + V39.decodeOrdinal (V39.encodeOrdinal (vd - bd)), bs + (vs - bs)) = (vd, vs)
  rw [V39.decode_encode]
  apply Prod.ext
  · change bd + (vd - bd) = vd
    omega
  · change bs + (vs - bs) = vs
    omega

theorem figure_matches_bass (b v : Tone) :
    fromFigure b (toFigure b v) = fromBass b (toBass b v) := by
  rw [figure_roundtrip, bass_roundtrip]

theorem figure_list_roundtrip (b : Tone) (vs : List Tone) :
    (vs.map (toFigure b)).map (fromFigure b) = vs := by
  induction vs with
  | nil => rfl
  | cons v vs ih => simp only [List.map_cons, figure_roundtrip, ih]

def sounding (a r : Int) (v : Tone) : Int := a + V37.lift r + v.2

theorem transpose_sound (a r delta : Int) (v : Tone) :
    sounding (a + delta) r v = sounding a r v + delta := by
  unfold sounding
  ring

def octaveUp (v : Tone) : Tone := (v.1 + 7, v.2 + 12)

theorem octave_sound (a r : Int) (v : Tone) :
    sounding a r (octaveUp v) = sounding a r v + 12 := by
  change a + V37.lift r + (v.2 + 12) = a + V37.lift r + v.2 + 12
  omega

theorem octave_spelling_shift (v : Tone) : (octaveUp v).1 = v.1 + 7 := rfl

def pc (v : Tone) : Int := v.2 % 12

theorem octave_pc (v : Tone) : pc (octaveUp v) = pc v := by
  change (v.2 + 12) % 12 = v.2 % 12
  omega

-- A plain pitch-class quality projection cannot recover exact register.
theorem quality_collision :
    ([((0 : Int), (0 : Int)), (2, 4), (4, 7)] : List Tone).map pc =
      ([((0 : Int), (0 : Int)), (9, 16), (4, 7)] : List Tone).map pc ∧
    ([((0 : Int), (0 : Int)), (2, 4), (4, 7)] : List Tone) ≠
      ([((0 : Int), (0 : Int)), (9, 16), (4, 7)] : List Tone) := by decide

theorem no_exact_quality_decoder :
    ¬ ∃ f : List Int → List Tone, ∀ vs : List Tone, f (vs.map pc) = vs := by
  rintro ⟨f, hf⟩
  have h := congrArg f quality_collision.1
  simp only [hf] at h
  exact quality_collision.2 h

-- Same finite shorthand and fallback options can be granted to either surface.
def paletteCost (explicitCost stackCost qualityCost : Nat) : Nat :=
  min (min explicitCost stackCost) qualityCost

theorem union_le_stack (e s q : Nat) : paletteCost e s q ≤ min e s := by
  simp only [paletteCost, min_def]
  split_ifs <;> omega

theorem union_le_quality (e s q : Nat) : paletteCost e s q ≤ min e q := by
  simp only [paletteCost, min_def]
  split_ifs <;> omega

theorem union_reconciles (e s q : Nat) :
    paletteCost e s q = min (min e s) (min e q) := by
  simp only [paletteCost, min_def]
  split_ifs <;> omega

-- Shared root-relative construction inherits the earlier verified template theorem.
theorem conventional_triad_shared (r : Fin 7) :
    V38.signature r 2 = V38.triadTemplate r := V38.triads_derived r

theorem conventional_seventh_shared (r : Fin 7) :
    V38.signature r 3 = V38.seventhTemplate r := V38.sevenths_derived r

end V54
end MusicalCoordinates
