import MusicalCoordinates.SelectiveVisualization

/-! Shared task information. Set identities count primitive fields, not bits.
    Exact readouts factor through sufficient views; retention is conditional
    on the values remaining unchanged. No cognitive cost is assumed. -/
namespace MusicalCoordinates.V81

open Finset

-- Separate previously available fields from additional required fields.
def shared {F : Type} [DecidableEq F] (a b : Finset F) := a ∩ b
def additional {F : Type} [DecidableEq F] (a b : Finset F) := b \ a

theorem required_partition {F : Type} [DecidableEq F] (a b : Finset F) :
    shared a b ∪ additional a b = b := by
  ext x
  by_cases hx : x ∈ a <;> simp [shared, additional, hx]

theorem required_disjoint {F : Type} [DecidableEq F] (a b : Finset F) :
    Disjoint (shared a b) (additional a b) := by
  refine Finset.disjoint_left.mpr ?_
  intro x hx hy
  exact (Finset.mem_sdiff.mp hy).2 (Finset.mem_inter.mp hx).1

theorem shared_symmetric {F : Type} [DecidableEq F] (a b : Finset F) :
    shared a b = shared b a := by
  unfold shared
  exact Finset.inter_comm a b

theorem additional_self {F : Type} [DecidableEq F] (a : Finset F) :
    additional a a = ∅ := by simp [additional]

theorem additional_antitone {F : Type} [DecidableEq F] (a b c : Finset F)
    (h : a ⊆ b) : additional b c ⊆ additional a c := by
  intro x hx
  have hx' := Finset.mem_sdiff.mp hx
  exact Finset.mem_sdiff.mpr ⟨hx'.1, fun ha => hx'.2 (h ha)⟩

-- Agreement on a field set is independent of how it is displayed.
def Agree {F V : Type} [DecidableEq F] (a : Finset F) (s t : F → V) : Prop :=
  ∀ f ∈ a, s f = t f

theorem agree_union {F V : Type} [DecidableEq F] (a b : Finset F) (s t : F → V) :
    Agree (a ∪ b) s t ↔ Agree a s t ∧ Agree b s t := by
  constructor
  · intro h
    exact ⟨fun f hf => h f (Finset.mem_union.mpr (Or.inl hf)),
      fun f hf => h f (Finset.mem_union.mpr (Or.inr hf))⟩
  · intro h f hf
    rcases Finset.mem_union.mp hf with ha | hb
    · exact h.1 f ha
    · exact h.2 f hb

theorem agree_recombine {F V : Type} [DecidableEq F] (a b : Finset F) (s t : F → V)
    (hs : Agree (shared a b) s t) (hn : Agree (additional a b) s t) : Agree b s t := by
  have h := (agree_union (shared a b) (additional a b) s t).2 ⟨hs,hn⟩
  rw [required_partition] at h
  exact h

theorem unchanged_readout {F V R : Type} [DecidableEq F] (a : Finset F) (read : (F → V) → R)
    (contract : ∀ s t, Agree a s t → read s = read t) (s t : F → V)
    (h : Agree a s t) : read s = read t := contract s t h

-- A field version only certifies reuse under a sound version contract.
theorem valid_reuse {F V : Type} [DecidableEq F] (version : (F → V) → F → Nat)
    (sound : ∀ s t f, version s f = version t f → s f = t f)
    (s t : F → V) (a : Finset F)
    (h : ∀ f ∈ a, version s f = version t f) : Agree a s t := by
  intro f hf
  exact sound s t f (h f hf)

-- A sufficient common view supports the pair of answers, not just each one.
theorem joint_readout {S V R T : Type} (view : S → V) (a : S → R) (b : S → T)
    (ha : V79.Sufficient view a) (hb : V79.Sufficient view b) :
    V79.Sufficient view (fun s => (a s,b s)) :=
  V79.joint_sufficiency view a b ha hb

theorem separate_readouts {S R T : Type} (a : S → R) (b : S → T) :
    V79.Sufficient (fun s => (a s,b s)) a := by
  exact ⟨Prod.fst, fun _ => rfl⟩

-- A cache of the first answer cannot determine the next if a collision exists.
theorem answer_cache_collision {S R T : Type} (a : S → R) (b : S → T)
    (s t : S) (ha : a s = a t) (hb : b s ≠ b t) :
    ¬ V79.Sufficient a b := V79.collision_not_sufficient a b s t ha hb

-- Registered differences reuse the local component across changes of frame.
theorem cross_from_local (a b p q : ℤ) :
    (b+q)-(a+p) = (q-p)+(b-a) := by ring

theorem cross_after_joint_rotation (a b p q t : ℤ) :
    ((b+t)+q)-((a+t)+p) = (b+q)-(a+p) := by ring

theorem relative_register_common_shift (p q k l t : ℤ) :
    (q+12*(l+t))-(p+12*(k+t)) = (q+12*l)-(p+12*k) := by ring

theorem local_delta_composes (p q r : ℤ) : (q-p)+(r-q)=r-p := by ring

end MusicalCoordinates.V81
