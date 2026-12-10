import MusicalCoordinates.RegisteredEvents

/-!
# v0.17 — permanent addresses, degree labels and finite modal work models

This module uses the single 7-point diatonic parent landscape with separately
selected modal home. `Fin 7` is the implementation's 0-based counterpart of
the author's stable Do=1 ... Ti=7 points. A tonic-relative degree is also
zero-based, where 0 means home (conventional tonic-relative degree 1).

These are FINITE mathematical statements about the declared semantics:
- recoverability with a known modal center;
- ambiguity of a bare tonic-relative degree without that context;
- invariance of permanent point identities versus relabeling of degree names;
- stable diatonic triad lookup across center changes;
- counts for a specifically defined materialized-label workload;
- elementary third/fifth modal-candidate counts.

They do NOT show that conventional musicians physically rewrite 294 labels,
that conventional theory requires 49 memorized maps, that a person hears a
mode faster, or that this is universally more efficient than an optimized
relative system which shares the same stable underlying parent geography.
Numerical algorithm-cost benchmarks and two-template patches are in Python.
-/

namespace MusicalCoordinates
namespace V17

abbrev Point := Fin 7

/-- Convert stable point to a zero-based degree relative to current home. -/
def relativeDegree (point center : Point) : Point :=
  ⟨(point.val + 7 - center.val) % 7,
   Nat.mod_lt _ (by decide : 0 < 7)⟩

/-- Recover stable point when both home and degree are supplied. -/
def stablePoint (center degree : Point) : Point :=
  ⟨(center.val + degree.val) % 7,
   Nat.mod_lt _ (by decide : 0 < 7)⟩

/-- Each stable point can be recovered from the correct modal home and degree. -/
theorem stable_roundtrip :
    ∀ point center : Point,
      stablePoint center (relativeDegree point center) = point := by
  decide

/-- Relative degrees also reconstruct from the stable point and center. -/
theorem degree_roundtrip :
    ∀ center degree : Point,
      relativeDegree (stablePoint center degree) center = degree := by
  decide

/-- A degree label varies with modal center for every one of the seven points. -/
theorem relative_degree_changes_when_center_changes :
    ∀ point oldCenter newCenter : Point,
      oldCenter ≠ newCenter →
        relativeDegree point oldCenter ≠ relativeDegree point newCenter := by
  decide

/-- An unqualified degree zero can refer to two distinct stable points. -/
theorem degree_zero_alone_does_not_identify_point :
    stablePoint (0 : Point) (0 : Point) ≠
    stablePoint (1 : Point) (0 : Point) := by
  decide

/-- Every stable point can occur at zero tonic-relative displacement. -/
theorem every_point_can_be_relative_home :
    ∀ point : Point, ∃ center : Point,
      stablePoint center (0 : Point) = point := by
  decide

/-- The regular triad-quality dictionary attached to the seven stable
parent-collection points. Codes: 0 = major, 1 = minor, 2 = diminished. -/
def triadQuality (point : Point) : Nat :=
  match point.val with
  | 0 => 0
  | 1 => 1
  | 2 => 1
  | 3 => 0
  | 4 => 0
  | 5 => 1
  | _ => 2

/-- The same chord data exposed by a tonic-relative interface, requiring the
mode to determine which stable point a relative degree refers to. -/
def relativeTriadQuality (center degree : Point) : Nat :=
  triadQuality (stablePoint center degree)

/-- Keeping the stable point preserves the chord-property lookup under any
selected modal center. This theorem is about DIATONIC parent-point triads. -/
theorem triad_properties_are_point_invariant :
    ∀ point center : Point,
      relativeTriadQuality center (relativeDegree point center) =
        triadQuality point := by
  decide

/-- The seven permanent locations and modal centers. -/
def allPoints : List Point := [0, 1, 2, 3, 4, 5, 6]

/-- All ordered pairs of DIFFERENT old and new modal centers. -/
def modalTransitions : List (Point × Point) :=
  allPoints.flatMap (fun oldCenter =>
    (allPoints.filter (fun newCenter => newCenter != oldCenter)).map
      (fun newCenter => (oldCenter, newCenter)))

/-- 7 possible old homes × 6 distinct new homes = 42 transitions. -/
theorem modal_transition_count : modalTransitions.length = 42 := by
  decide

/-- Count relabelings if an implementation MATERIALIZES all seven degree
labels for every transition, rather than computing them on demand. -/
def materializedDegreeRelabels : Nat :=
  (modalTransitions.flatMap (fun centers =>
    allPoints.filter (fun point =>
      relativeDegree point centers.1 != relativeDegree point centers.2))).length

/-- A changed home changes all seven labels: prove this once, without
expanding the 42-transition aggregate into one enormous Boolean decision. -/
private theorem relabels_per_changed_center (oldCenter newCenter : Point)
    (h : oldCenter ≠ newCenter) :
    (allPoints.filter (fun point =>
      relativeDegree point oldCenter != relativeDegree point newCenter)).length = 7 := by
  have hkeep :
      allPoints.filter (fun point =>
        relativeDegree point oldCenter != relativeDegree point newCenter) =
          allPoints := by
    apply List.filter_eq_self.mpr
    intro point _
    exact (bne_iff_ne).2
      (relative_degree_changes_when_center_changes point oldCenter newCenter h)
  rw [hkeep]
  decide

/-- The enumerated list contains only genuinely different home locations. -/
private theorem transition_centers_differ :
    ∀ centers : Point × Point,
      centers ∈ modalTransitions → centers.1 ≠ centers.2 := by
  decide

/-- All seven labels change in each of the 42 specified transitions.
We sum a seven-element count per transition instead of asking `decide` to
normalize all 294 list entries at once. -/
theorem materialized_degree_relabels_count :
    materializedDegreeRelabels = 294 := by
  calc
    materializedDegreeRelabels =
        (modalTransitions.map (fun centers =>
          (allPoints.filter (fun point =>
            relativeDegree point centers.1 !=
              relativeDegree point centers.2)).length)).sum := by
      simp only [materializedDegreeRelabels, List.length_flatMap]
    _ = (modalTransitions.map (fun _ => (7 : Nat))).sum := by
      apply congrArg List.sum
      apply List.map_congr_left
      intro centers hc
      exact relabels_per_changed_center centers.1 centers.2
        (transition_centers_differ centers hc)
    _ = 294 := by
      simp [List.map_const, List.sum_const_nat, modal_transition_count]

/-- Stable point labels are not rewritten when the selected home moves. -/
def stablePointRelabels : Nat :=
  (modalTransitions.flatMap (fun _ =>
    allPoints.filter (fun point => point != point))).length

/-- This is a property of the specified physical-label-update procedure,
not an unavoidable cost of all tonic-relative implementations. -/
theorem stable_point_relabels_count : stablePointRelabels = 0 := by
  decide

/-- The naive materialized seven-mode × seven-degree table has 49 entries. -/
theorem materialized_lookup_entry_count : 7 * 7 = 49 := by
  decide

/-- A dictionary indexed only by permanent musical points has 7 entries. -/
theorem permanent_lookup_entry_count : allPoints.length = 7 := by
  decide

/-- A conventional implementation can likewise use the very same stable
point dictionary: a direct point query needs no tonic-relative remapping. -/
def optimizedConventionalPointLookup (point : Point) : Nat :=
  triadQuality point

theorem optimized_shared_map_ties_permanent_lookup :
    ∀ point : Point,
      optimizedConventionalPointLookup point = triadQuality point := by
  intro point
  rfl

/-- Diatonic semitone offsets in the one permanent Ionian parent landscape. -/
def parentSemitone (point : Point) : Nat :=
  match point.val with
  | 0 => 0
  | 1 => 2
  | 2 => 4
  | 3 => 5
  | 4 => 7
  | 5 => 9
  | _ => 11

/-- Semitone span to a designated *diatonic degree* above a selected center.
The parent collection is fixed. Inference from raw audio is a different task. -/
def modalOffset (center degree : Point) : Nat :=
  (12 + parentSemitone (stablePoint center degree) -
    parentSemitone center) % 12

/-- The seven tonic-relative interval signatures are distinguishable when
ALL their specified diatonic degree distances are known. -/
theorem complete_modal_signatures_distinguish_centers :
    ∀ a b : Point,
      (∀ d : Point, modalOffset a d = modalOffset b d) → a = b := by
  decide

/-- Semitone distance to the functional third above the candidate tonic. -/
def modalThird (center : Point) : Nat :=
  modalOffset center (2 : Point)

/-- Semitone distance to the functional fifth above the candidate tonic. -/
def modalFifth (center : Point) : Nat :=
  modalOffset center (4 : Point)

/-- Three major-third modes (Ionian, Lydian, Mixolydian). -/
theorem major_third_candidate_count :
    (allPoints.filter (fun m => modalThird m == 4)).length = 3 := by
  decide

/-- FOUR minor-third modes; Locrian is not silently omitted. -/
theorem minor_third_candidate_count :
    (allPoints.filter (fun m => modalThird m == 3)).length = 4 := by
  decide

/-- Adding a perfect fifth excludes Locrian from minor-third candidates. -/
theorem minor_third_perfect_fifth_candidate_count :
    (allPoints.filter (fun m =>
      modalThird m == 3 && modalFifth m == 7)).length = 3 := by
  decide

/-- A minor third plus a diminished fifth leaves exactly Locrian here. -/
theorem minor_third_dim_fifth_is_locrian :
    allPoints.filter (fun m =>
      modalThird m == 3 && modalFifth m == 6) = [6] := by
  decide

end V17
end MusicalCoordinates
