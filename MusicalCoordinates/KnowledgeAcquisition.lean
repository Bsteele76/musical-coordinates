import MusicalCoordinates.RepresentationalInvariance

/-! v0.86: acquisition accounting under explicit finite record contracts.
No record count is interpreted as an independent bit or a human learning cost. -/
namespace MusicalCoordinates.V86

-- Marginal acquisition: everything requested is either already retained or new.
theorem marginal_partition (known needed : Finset ℕ) :
    (needed ∩ known).card + (needed \ known).card = needed.card := by
  classical
  simpa [Nat.add_comm] using Finset.card_sdiff_add_card_inter needed known

-- Pooling can only weakly reduce the number of explicitly materialized keys.
theorem pooled_le_private (a b : Finset ℕ) :
    (a ∪ b).card ≤ a.card + b.card := by
  classical
  exact Finset.card_union_le a b

-- Equal local costs and equal other costs cancel in acquisition comparisons.
theorem acquisition_difference (localWork other setupA setupB entriesA entriesB : ℤ) :
    (localWork+other+setupA+entriesA)-(localWork+other+setupB+entriesB) =
    (setupA-setupB)+(entriesA-entriesB) := by ring

-- A bigger setup is worthwhile precisely when its premium is below saved work.
theorem setup_break_even (setupA setupB workA workB : ℤ) :
    setupB + workB < setupA + workA ↔ setupB-setupA < workA-workB := by omega

-- A shared fact can serve both tasks even if the two readouts differ.
theorem shared_fact_readouts {K V A B : Type} (f : K → V)
    (readA : V → A) (readB : V → B) (k : K) :
    (readA (f k),readB (f k)) = (let v := f k; (readA v,readB v)) := by rfl

-- No separate stored fact for every transposition is required for a relative interval.
theorem interval_generator_invariant (p q a : ℤ) :
    ((q+a)-(p+a))%12 = (q-p)%12 := by
  have h : (q+a)-(p+a) = q-p := by ring
  rw [h]

-- Absolute realization remains context-sensitive; the generator still supplies it.
theorem alignment_generator (r a b : ℤ) :
    (r+a+(b-a))%12 = (r+b)%12 := by
  have h : r+a+(b-a) = r+b := by ring
  rw [h]

end MusicalCoordinates.V86
