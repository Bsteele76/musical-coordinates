import MusicalCoordinates.ArchitecturalDominance

/-! v0.48: exact fusion identities and limitations of fixed-policy dominance.
The finite Python scheduler and cache search are independently tested, not
formalized here. These results do not modify V47's theorem or cost model. -/
namespace MusicalCoordinates
namespace V48

def bias (d : Int) : Int := if d < 0 then -1 else 1

theorem ordinal_bias (d : Int) : V39.encodeOrdinal d = d + bias d := by
  unfold V39.encodeOrdinal bias
  split_ifs <;> omega

/-- Raw label sums can be corrected once using the total sign bias. -/
theorem fused_sum (ds : List Int) :
    (ds.map V39.encodeOrdinal).sum = ds.sum + (ds.map bias).sum := by
  induction ds with
  | nil => simp
  | cons d ds ih =>
    simp only [List.map_cons, List.sum_cons, ordinal_bias, ih]
    omega

theorem fused_decode (ds : List Int) :
    (ds.map V39.encodeOrdinal).sum - (ds.map bias).sum = ds.sum := by
  rw [fused_sum]
  omega

/-- Uniform nonnegative groups need only the count as total bias. -/
theorem nonnegative_bias (ds : List Int) (h : ∀ d ∈ ds, 0 ≤ d) :
    (ds.map bias).sum = (ds.length : Int) := by
  induction ds with
  | nil => simp
  | cons d ds ih =>
    have hd := h d (by simp)
    have ht : ∀ x ∈ ds, 0 ≤ x := by
      intro x hx
      exact h x (by simp [hx])
    have hb : bias d = 1 := by simp [bias, not_lt.mpr hd]
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.cast_add, Nat.cast_one, hb, ih ht]
    omega

/-- Signed chromatic translations commute with frame conversion in both directions. -/
theorem star_fusion (a s d : Int) : a + (s - a + d) = s + d := by omega

theorem planet_fusion (a p d : Int) : a + p + d - a = p + d := by omega

/-- Both kinds of simplification can be fused in the same expression. -/
theorem combined_fusion (a s : Int) (ds : List Int) :
    a + (s - a + ((ds.map V39.encodeOrdinal).sum - (ds.map bias).sum)) =
      s + ds.sum := by
  rw [fused_decode]
  omega

/-- A source policy with a fused chromatic operation can beat the specific
unfused corrected policy; the same fusion is available to the corrected policy. -/
def unfused : List V47.Event := [⟨.chromatic .planet 4, []⟩]
def fused : List V47.Event := [⟨.chromatic .star 4, []⟩]

theorem fused_beats_unfused : V47.cost V47.unitWeights .star true true fused <
    V47.cost V47.unitWeights .star false false unfused := by decide

theorem shared_fusion_ties : V47.cost V47.unitWeights .star true true fused =
    V47.cost V47.unitWeights .star false false fused := by decide

/-- Charging a positive migration fee can reverse a baseline tie. -/
theorem adapter_reverses_tie (base fee : Nat) (h : 0 < fee) :
    base < base + fee := by omega

theorem budget_exact (old new fee : Nat) (h : new ≤ old) :
    new + fee ≤ old ↔ fee ≤ old - new := V47.adapter_bound old new fee h

/-- Granting the same additional strategy to both sides preserves an
existing pointwise dominance relation for the two candidate costs. -/
theorem shared_choice (a d a' d' : Nat) (h : d ≤ a) (h' : d' ≤ a') :
    min d d' ≤ min a a' := by
  exact le_min (le_trans (min_le_left _ _) h) (le_trans (min_le_right _ _) h')

end V48
end MusicalCoordinates
