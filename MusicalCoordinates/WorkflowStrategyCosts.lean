import MusicalCoordinates.SharedTaskInformation

/-! v0.82: conditional operation-cost comparisons. No cost weights are
empirically calibrated; theorems are identities and thresholds over a
specified ledger, not a claim about human cognition. -/
namespace MusicalCoordinates.V82

structure Ledger where
  acquire : Nat
  compute : Nat
  access : Nat
  storage : Nat
  setup : Nat

def cost (v w : Ledger) : Nat :=
  v.acquire*w.acquire + v.compute*w.compute + v.access*w.access +
  v.storage*w.storage + v.setup*w.setup

theorem common_work_cancels (a b common : Nat) :
    a + common ≤ b + common ↔ a ≤ b := by omega

theorem reuse_break_even (necessary saved overhead : Nat) :
    necessary + overhead ≤ necessary + saved ↔ overhead ≤ saved := by omega

theorem setup_break_even (base overhead setup saved : Nat) :
    base + overhead + setup ≤ base + saved ↔ overhead + setup ≤ saved := by omega

theorem cache_break_even (missWork hitWork keyWork reconstruct : Nat) :
    missWork + hitWork + keyWork ≤ reconstruct ↔
      missWork + hitWork ≤ reconstruct - keyWork ∧ keyWork ≤ reconstruct := by omega

theorem storage_can_reverse (a b extra : Nat) (h : a ≤ b) :
    b < a + extra ↔ b - a < extra := by omega

theorem extra_overhead_monotone (base x y : Nat) (h : x ≤ y) :
    base + x ≤ base + y := by omega

theorem equal_semantics_equal_ledger (v u w : Ledger) (h : v = u) :
    cost v w = cost u w := by rw [h]

theorem zero_weight_storage (a b c d e s t : Nat) :
    cost ⟨a,b,c,s,d⟩ ⟨e,e,e,0,e⟩ = cost ⟨a,b,c,t,d⟩ ⟨e,e,e,0,e⟩ := by
  simp [cost]

theorem hybrid_oracle_le_left (a b : Nat) : min a b ≤ a := min_le_left _ _
theorem hybrid_oracle_le_right (a b : Nat) : min a b ≤ b := min_le_right _ _

theorem cache_key_sound {S K R : Type} (key : S → K) (answer : S → R)
    (h : V79.Sufficient key answer) (s t : S) (he : key s = key t) :
    answer s = answer t := by
  obtain ⟨decode, hd⟩ := h
  calc
    answer s = decode (key s) := (hd s).symm
    _ = decode (key t) := congrArg decode he
    _ = answer t := hd t

theorem cache_key_collision {S K R : Type} (key : S → K) (answer : S → R)
    (s t : S) (he : key s = key t) (hn : answer s ≠ answer t) :
    ¬ V79.Sufficient key answer := V79.collision_not_sufficient key answer s t he hn

theorem local_component_reuse (p q a b : ℤ) :
    (b+q)-(a+p) = (q-p)+(b-a) := by ring

theorem transposed_component_reuse (a p t : ℤ) :
    (a+t)+p = (a+p)+t := by ring

theorem repeat_cost (n build retrieval : Nat) :
    n * (build + retrieval) = n*build + n*retrieval := by ring

end MusicalCoordinates.V82
