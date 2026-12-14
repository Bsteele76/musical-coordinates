import MusicalCoordinates.KnowledgeAcquisition

/-! v0.87: matched acquisition, conditional compatibility economics.
No theorem assigns human learning times or claims a universal curriculum optimum. -/
namespace MusicalCoordinates.V87

-- Same acquired knowledge implies the same prerequisite readiness.
theorem equal_knowledge_equal_readiness {K : Type} (a b required : Set K)
    (h : a = b) : (required ⊆ a) ↔ (required ⊆ b) := by rw [h]

-- Readiness persists under monotone retention.
theorem readiness_monotone {K : Type} (required known later : Set K)
    (h : required ⊆ known) (h' : known ⊆ later) : required ⊆ later := by
  intro x hx
  exact h' (h hx)

-- Known context makes a scoped absolute pitch codec reversible.
theorem alignment_roundtrip (p a : ℤ) (hp : 0 ≤ p) (hq : p < 12) :
    (((p+a)%12)-a)%12 = p := by omega

-- And likewise for a tonic-relative chromatic codec.
theorem home_roundtrip (p h : ℤ) (hp : 0 ≤ p) (hq : p < 12) :
    (((p-h)%12)+h)%12 = p := by omega

-- Equal local work cancels even if legacy literacy remains necessary forever.
theorem compatibility_break_even (legacyCore geoCore integration bridge legacySwitch geoSwitch localWork : ℤ) :
    geoCore+bridge+geoSwitch+localWork < legacyCore+integration+legacySwitch+localWork ↔
    geoCore-legacyCore+bridge < integration+legacySwitch-geoSwitch := by omega

-- Additional aid changes only the explicitly modeled bridge burden.
theorem aid_reduces_bridge (setup bridge aid other : ℤ) (h : 0 ≤ aid) :
    setup+(bridge-aid)+other ≤ setup+bridge+other := by omega

end MusicalCoordinates.V87
