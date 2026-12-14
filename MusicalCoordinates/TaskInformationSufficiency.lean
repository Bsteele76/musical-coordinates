import MusicalCoordinates.ArchitecturalNecessity

/-! Task information contracts. Sufficiency concerns exact readouts, not
runtime, human memory, the uniqueness of a visualization, or a full score. -/
namespace MusicalCoordinates.V79

def Sufficient {S V R : Type} (view : S → V) (answer : S → R) : Prop :=
  ∃ decode : V → R, ∀ s, decode (view s) = answer s

theorem sufficient_fibers {S V R : Type} (view : S → V) (answer : S → R)
    (hs : Sufficient view answer) (s t : S) (h : view s = view t) :
    answer s = answer t := by
  obtain ⟨decode, hd⟩ := hs
  rw [← hd s, ← hd t, h]

theorem fibers_sufficient {S V R : Type} (view : S → V) (answer : S → R)
    (surj : Function.Surjective view)
    (hf : ∀ s t, view s = view t → answer s = answer t) :
    Sufficient view answer := by
  classical
  refine ⟨fun v => answer (Classical.choose (surj v)), ?_⟩
  intro s
  exact hf _ s (Classical.choose_spec (surj (view s)))

theorem sufficient_iff_fibers {S V R : Type} (view : S → V) (answer : S → R)
    (surj : Function.Surjective view) :
    Sufficient view answer ↔ ∀ s t, view s = view t → answer s = answer t := by
  constructor
  · intro h s t he
    exact sufficient_fibers view answer h s t he
  · intro h
    exact fibers_sufficient view answer surj h

theorem collision_not_sufficient {S V R : Type} (view : S → V) (answer : S → R)
    (s t : S) (hv : view s = view t) (ha : answer s ≠ answer t) :
    ¬ Sufficient view answer := by
  intro h
  exact ha (sufficient_fibers view answer h s t hv)

theorem sufficient_refinement {S V W R : Type} (view : S → V) (fine : S → W)
    (answer : S → R) (project : W → V)
    (hp : ∀ s, project (fine s) = view s) (h : Sufficient view answer) :
    Sufficient fine answer := by
  obtain ⟨decode, hd⟩ := h
  refine ⟨fun w => decode (project w), ?_⟩
  intro s
  change decode (project (fine s)) = answer s
  rw [hp s, hd s]

theorem joint_sufficiency {S V R T : Type} (view : S → V) (a : S → R) (b : S → T)
    (ha : Sufficient view a) (hb : Sufficient view b) :
    Sufficient view (fun s => (a s, b s)) := by
  obtain ⟨da, hda⟩ := ha
  obtain ⟨db, hdb⟩ := hb
  refine ⟨fun v => (da v, db v), ?_⟩
  intro s
  change (da (view s), db (view s)) = (a s, b s)
  rw [hda s, hdb s]

-- When all readout values are possible, an exact decoder must cover them.
theorem decoder_surjective {S V R : Type} (view : S → V) (answer : S → R)
    (decode : V → R) (ok : ∀ s, decode (view s) = answer s)
    (ha : Function.Surjective answer) : Function.Surjective decode := by
  intro r
  obtain ⟨s, hs⟩ := ha r
  exact ⟨view s, (ok s).trans hs⟩

theorem cardinal_lower_bound {S V R : Type} [Fintype V] [Fintype R]
    (view : S → V) (answer : S → R) (hs : Sufficient view answer)
    (ha : Function.Surjective answer) : Fintype.card R ≤ Fintype.card V := by
  obtain ⟨decode, hd⟩ := hs
  exact Fintype.card_le_of_surjective decode (decoder_surjective view answer decode hd ha)

-- This bound is attained for one isolated readout by storing the answer.
-- It says nothing about the cost of acquiring that answer or other tasks.
theorem answer_view_sufficient {S R : Type} (answer : S → R) :
    Sufficient answer answer := by
  exact ⟨id, fun _ => rfl⟩

-- Same-frame signed voice movement does not need absolute alignment.
theorem registered_local_sufficient (a p q : ℤ) :
    V77.star a q - V77.star a p = q-p := V77.local_distance a p q

-- Across a change of frame the anchor difference is enough; neither
-- absolute anchor individually is needed for this difference readout.
theorem registered_cross_sufficient (a b p q : ℤ) :
    V77.star b q - V77.star a p = (q-p)+(b-a) := V77.cross_frame_distance a b p q

theorem same_frame_delta_invariant (a b p q : ℤ) :
    V77.star a q - V77.star a p = V77.star b q - V77.star b p := by
  rw [V77.local_distance a p q, V77.local_distance b p q]

theorem joint_rotation_delta_invariant (a b p q t : ℤ) :
    V77.star (b+t) q - V77.star (a+t) p = V77.star b q - V77.star a p := by
  unfold V77.star
  ring

theorem registered_octave_delta (p q k l : ℤ) :
    (q+12*l)-(p+12*k) = (q-p)+12*(l-k) := by ring

theorem pitch_class_octave_invariant (p k : ℤ) : (p+12*k)%12 = p%12 := by omega

theorem class_pair_insufficient_for_registered_distance :
    ¬ Sufficient (fun s : ℤ × ℤ => (s.1%12, s.2%12))
      (fun s : ℤ × ℤ => s.2-s.1) := by
  apply collision_not_sufficient _ _ (0, 0) (0, 12)
  · decide
  · decide

theorem relative_point_insufficient_for_absolute :
    ¬ Sufficient (fun s : ℤ × ℤ => s.1)
      (fun s : ℤ × ℤ => V77.star s.2 s.1) := by
  apply collision_not_sufficient _ _ (0, 0) (0, 1)
  · decide
  · decide

theorem relative_point_insufficient_for_degree :
    ¬ Sufficient (fun s : ℤ × ℤ => s.1)
      (fun s : ℤ × ℤ => V77.degree s.1 s.2) := by
  apply collision_not_sufficient _ _ (0, 0) (0, 1)
  · decide
  · decide

-- Ideal exact pitch-class input, not an acoustic recognition algorithm.
theorem class_input_recovers_relative (a p : ℤ) :
    ((a+p)%12-a)%12 = p%12 := by omega

-- Absolute-only chromatic operations do not require a collection.
theorem absolute_step_sufficient (s t : ℤ) : V77.star 0 s + t = s+t := by
  unfold V77.star
  ring

end MusicalCoordinates.V79
