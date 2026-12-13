import MusicalCoordinates.RemedyKnowledgeAudit

/-! v0.58: integration of the point codec, distance codec, and cost ledger.
The finite Python census is independent, not a certified compiler or a claim
about the minimum cost of all musical languages. -/
namespace MusicalCoordinates
namespace V58

open V57

-- Reconstruct every ordered registered voice, including duplicate voices.
def reconstruct (p : Int) (ds : List Int) : List Int := ds.map (fun d => p + d)

def communicate (v : View) (b : Bool) (a h p : Int) (ds : List Int) : List Int :=
  reconstruct (decodePoint v a h (encodePoint v a h p))
    (ds.map (fun d => decodeDistance b (encodeDistance b d)))

theorem distance_list_roundtrip (b : Bool) (ds : List Int) :
    ds.map (fun d => decodeDistance b (encodeDistance b d)) = ds := by
  induction ds with
  | nil => rfl
  | cons d ds ih => simp only [List.map_cons, distance_roundtrip, ih]

theorem registered_communication (v : View) (b : Bool) (a h p : Int) (ds : List Int) :
    communicate v b a h p ds = reconstruct p ds := by
  simp only [communicate, point_roundtrip, distance_list_roundtrip]

theorem local_policy_parity (v w : View) (b c : Bool) (a h p : Int) (ds : List Int) :
    communicate v b a h p ds = communicate w c a h p ds := by
  simp only [registered_communication]

-- Membership and any other deterministic observation are preserved.
theorem observation_parity (observe : List Int → α) (v : View) (b : Bool)
    (a h p : Int) (ds : List Int) :
    observe (communicate v b a h p ds) = observe (reconstruct p ds) := by
  rw [registered_communication]

-- Independent shared signed templates can bypass inclusive distance fields.
def distanceResidual (native shared : Bool) (n : Nat) : Nat :=
  if native || shared then 0 else n

theorem distance_residual_bound (native shared : Bool) (n : Nat) :
    distanceResidual native shared n ≤ n := by
  cases native <;> cases shared <;> simp [distanceResidual]

theorem shared_bypass (native : Bool) (n : Nat) : distanceResidual native true n = 0 := by
  cases native <;> rfl

theorem native_bypass (shared : Bool) (n : Nat) : distanceResidual true shared n = 0 := rfl

-- A limited frame remedy may overlap with another limited remedy and a full
-- one. Two identical masks do not provide two distinct credits.
def frameResidual (limited alternate full : Bool) (chord other : Nat) : Nat :=
  if full then 0 else (if limited || alternate then 0 else chord) + other

theorem duplicate_partial (limited full : Bool) (chord other : Nat) :
    frameResidual limited limited full chord other = frameResidual limited false full chord other := by
  cases limited <;> cases full <;> rfl

theorem frame_bound (limited alternate full : Bool) (chord other : Nat) :
    frameResidual limited alternate full chord other ≤ chord + other := by
  cases limited <;> cases alternate <;> cases full <;> simp [frameResidual] <;> omega

theorem full_frame_saturation (limited alternate : Bool) (chord other : Nat) :
    frameResidual limited alternate true chord other = 0 := rfl

-- Shared template and signed-distance savings cover the same distance work.
theorem distance_overlap (n : Nat) :
    (n - distanceResidual true false n) + (n - distanceResidual false true n) =
      (n - distanceResidual true true n) + n := by
  simp [distanceResidual]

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
