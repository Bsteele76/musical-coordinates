import Mathlib
import MusicalCoordinates.RemedyKnowledgeAudit

/-! v0.58: integration of the point codec, distance codec, and cost ledger.
The finite Python census is independent, not a certified compiler or a claim
about the minimum cost of all musical languages. -/
namespace MusicalCoordinates
namespace V58

-- Reconstruct every ordered registered voice, including duplicate voices.
def reconstruct (p : Int) (ds : List Int) : List Int := ds.map (fun d => p + d)

def communicate (v : V57.View) (b : Bool) (a h p : Int) (ds : List Int) : List Int :=
  reconstruct (V57.decodePoint v a h (V57.encodePoint v a h p))
    (ds.map (fun d => V57.decodeDistance b (V57.encodeDistance b d)))

theorem distance_list_roundtrip (b : Bool) (ds : List Int) :
    ds.map (fun d => V57.decodeDistance b (V57.encodeDistance b d)) = ds := by
  induction ds with
  | nil => rfl
  | cons d ds ih =>
    change V57.decodeDistance b (V57.encodeDistance b d) ::
      ds.map (fun x => V57.decodeDistance b (V57.encodeDistance b x)) = d :: ds
    rw [V57.distance_roundtrip b d, ih]

theorem registered_communication (v : V57.View) (b : Bool) (a h p : Int) (ds : List Int) :
    communicate v b a h p ds = reconstruct p ds := by
  unfold communicate
  rw [V57.point_roundtrip v a h p, distance_list_roundtrip b ds]

theorem local_policy_parity (v w : V57.View) (b c : Bool) (a h p : Int) (ds : List Int) :
    communicate v b a h p ds = communicate w c a h p ds := by
  calc
    communicate v b a h p ds = reconstruct p ds := registered_communication v b a h p ds
    _ = communicate w c a h p ds := (registered_communication w c a h p ds).symm

-- Membership and any other deterministic observation are preserved.
theorem observation_parity {α : Type*} (obsFn : List Int → α) (v : V57.View) (b : Bool)
    (a h p : Int) (ds : List Int) :
    obsFn (communicate v b a h p ds) = obsFn (reconstruct p ds) := by
  exact congrArg obsFn (registered_communication v b a h p ds)

-- Independent shared signed templates can bypass inclusive distance fields.
def distanceResidual (useDirect useTemplate : Bool) (n : Nat) : Nat :=
  if useDirect || useTemplate then 0 else n

theorem distance_residual_bound (useDirect useTemplate : Bool) (n : Nat) :
    distanceResidual useDirect useTemplate n ≤ n := by
  cases useDirect <;> cases useTemplate <;> simp [distanceResidual]

theorem shared_bypass (useDirect : Bool) (n : Nat) : distanceResidual useDirect true n = 0 := by
  cases useDirect <;> simp [distanceResidual]

theorem native_bypass (useTemplate : Bool) (n : Nat) : distanceResidual true useTemplate n = 0 := by
  cases useTemplate <;> simp [distanceResidual]

-- A limited frame remedy may overlap with another limited remedy and a full
-- one. Two identical masks do not provide two distinct credits.
def frameResidual (usePartial useAlternate useComplete : Bool) (chord other : Nat) : Nat :=
  if useComplete then 0 else (if usePartial || useAlternate then 0 else chord) + other

theorem duplicate_partial (usePartial useComplete : Bool) (chord other : Nat) :
    frameResidual usePartial usePartial useComplete chord other = frameResidual usePartial false useComplete chord other := by
  cases usePartial <;> cases useComplete <;> simp [frameResidual]

theorem frame_bound (usePartial useAlternate useComplete : Bool) (chord other : Nat) :
    frameResidual usePartial useAlternate useComplete chord other ≤ chord + other := by
  cases usePartial <;> cases useAlternate <;> cases useComplete <;> simp [frameResidual] <;> omega

theorem full_frame_saturation (usePartial useAlternate : Bool) (chord other : Nat) :
    frameResidual usePartial useAlternate true chord other = 0 := by
  simp [frameResidual]

-- Shared template and signed-distance savings cover the same distance work.
theorem distance_overlap (n : Nat) :
    (n - distanceResidual true false n) + (n - distanceResidual false true n) =
      (n - distanceResidual true true n) + n := by
  simp only [native_bypass, shared_bypass, Nat.sub_zero]

-- After applying a fixed common weighting, keep each source of cost separate.
-- credit is a genuine additional source-only advantage, not negative overhead.
theorem integrated_threshold (common residual oldAdmin newAdmin credit : Nat) :
    common + newAdmin + credit ≤ common + residual + oldAdmin ↔
      newAdmin + credit ≤ residual + oldAdmin := by omega

theorem saturated_tie (common admin : Nat) :
    common + 0 + admin = common + admin := by omega

theorem saturated_strict (common oldAdmin newAdmin : Nat) (h : newAdmin < oldAdmin) :
    common + newAdmin < common + oldAdmin := by omega

theorem exclusive_credit_counterexample : ¬ ((100 : Nat) + 6 ≤ 100 + 2 + 3) := by decide

-- A template can reduce fields while adding accesses. No unconditional scalar
-- preference follows without a weighting for these different resources.
theorem template_tradeoff (fields dictionary payload accesses : Nat)
    (h : dictionary + payload ≤ fields) :
    dictionary + payload + accesses ≤ fields ↔ accesses ≤ fields - (dictionary + payload) := by omega

end V58
end MusicalCoordinates
