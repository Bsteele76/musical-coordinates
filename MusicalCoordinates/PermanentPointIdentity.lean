import Mathlib

/-! # v0.40 — Stage I-B: permanent point identity
All coordinates are local to one landscape. No star layer, absolute pitch,
collection rotation or change of sounding location is modeled here.
The home changes; the registered point does not. Numerical permanent addresses
are allowed. Inclusive distance arithmetic is not charged a second time.
- C7: continental registered integer line, period 7.
- C12: local chromatic registered integer line, period 12, including oceans.
The chromatic home is one of the seven foregrounded continental locations.
-/
namespace MusicalCoordinates
namespace V40

def permanent (p _home : Int) : Int := p

def relative (p home : Int) : Int := p - home

def recover (r home : Int) : Int := r + home

def rehome (r oldHome newHome : Int) : Int := r + (oldHome - newHome)

theorem permanent_invariant (p h k : Int) : permanent p h = permanent p k := rfl

theorem relative_roundtrip (p h : Int) : recover (relative p h) h = p := by
  simp only [recover, relative]
  omega

theorem recover_roundtrip (r h : Int) : relative (recover r h) h = r := by
  simp only [recover, relative]
  omega

theorem rehome_correct (p h k : Int) : rehome (relative p h) h k = relative p k := by
  simp only [rehome, relative]
  omega

theorem rehome_composes (r h k l : Int) : rehome (rehome r h k) k l = rehome r h l := by
  simp only [rehome]
  omega

theorem relative_changes (p h k : Int) (hne : h ≠ k) : relative p h ≠ relative p k := by
  unfold relative
  omega

/-- Cyclic degree is 1-based for display, but the internal relative offset is
zero-based. The extra +1 is not counted as Stage I-A arithmetic here. -/
def continentalDegree (p h : Int) : Int := relative p h % 7 + 1

def chromaticDegree (p h : Int) : Int := relative p h % 12

def registeredContinental (p h : Int) : Int × Int :=
  (continentalDegree p h, relative p h / 7)

def registeredChromatic (p h : Int) : Int × Int :=
  (chromaticDegree p h, relative p h / 12)

def fromContinental (a : Int × Int) (h : Int) : Int := h + 7 * a.2 + (a.1 - 1)

def fromChromatic (a : Int × Int) (h : Int) : Int := h + 12 * a.2 + a.1

theorem continental_registered_roundtrip (p h : Int) :
    fromContinental (registeredContinental p h) h = p := by
  simp only [fromContinental, registeredContinental, continentalDegree, relative]
  omega

theorem chromatic_registered_roundtrip (p h : Int) :
    fromChromatic (registeredChromatic p h) h = p := by
  simp only [fromChromatic, registeredChromatic, chromaticDegree, relative]
  omega

theorem continental_degree_changes (p h k : Int)
    (hh : 0 ≤ h ∧ h < 7) (hk : 0 ≤ k ∧ k < 7) (hne : h ≠ k) :
    continentalDegree p h ≠ continentalDegree p k := by
  unfold continentalDegree relative
  omega

theorem chromatic_degree_changes (p h k : Int)
    (hh : 0 ≤ h ∧ h < 12) (hk : 0 ≤ k ∧ k < 12) (hne : h ≠ k) :
    chromaticDegree p h ≠ chromaticDegree p k := by
  unfold chromaticDegree relative
  omega

theorem continental_register_cycle (p h : Int) :
    registeredContinental (p + 7) h =
      ((registeredContinental p h).1, (registeredContinental p h).2 + 1) := by
  have hd : continentalDegree (p + 7) h = continentalDegree p h := by
    unfold continentalDegree relative
    omega
  have hq : relative (p + 7) h / 7 = relative p h / 7 + 1 := by
    unfold relative
    omega
  simp only [registeredContinental, hd, hq]

theorem chromatic_register_cycle (p h : Int) :
    registeredChromatic (p + 12) h =
      ((registeredChromatic p h).1, (registeredChromatic p h).2 + 1) := by
  have hd : chromaticDegree (p + 12) h = chromaticDegree p h := by
    unfold chromaticDegree relative
    omega
  have hq : relative (p + 12) h / 12 = relative p h / 12 + 1 := by
    unfold relative
    omega
  simp only [registeredChromatic, hd, hq]

/-- The seven local chromatic foreground locations; five other residues are
 oceans. This is not an absolute pitch mapping. -/
def homeLocation (h : Fin 7) : Int :=
  if h.val = 0 then 0 else if h.val = 1 then 2 else if h.val = 2 then 4
  else if h.val = 3 then 5 else if h.val = 4 then 7 else if h.val = 5 then 9 else 11

theorem homeLocation_bounds (h : Fin 7) : 0 ≤ homeLocation h ∧ homeLocation h < 12 := by
  fin_cases h <;> decide

theorem homeLocation_injective : Function.Injective homeLocation := by
  intro a b
  fin_cases a <;> fin_cases b <;> decide

theorem all_chromatic_home_changes (p : Int) (h k : Fin 7) (hne : h ≠ k) :
    chromaticDegree p (homeLocation h) ≠ chromaticDegree p (homeLocation k) := by
  apply chromatic_degree_changes p _ _ (homeLocation_bounds h) (homeLocation_bounds k)
  intro he
  exact hne (homeLocation_injective he)

/-- Count only changes to materialized labels, not the cost of a home header.
Repeated occurrences count separately if they are independently materialized. -/
def changedLabels (f : Int → Int → Int) (h k : Int) : List Int → Nat
  | [] => 0
  | p :: ps => (if f p h = f p k then 0 else 1) + changedLabels f h k ps

theorem fixed_labels_unchanged (h k : Int) (ps : List Int) :
    changedLabels permanent h k ps = 0 := by
  induction ps with
  | nil => rfl
  | cons p ps ih => simp [changedLabels, permanent, ih]

theorem all_relative_labels_changed (h k : Int) (hne : h ≠ k) (ps : List Int) :
    changedLabels relative h k ps = ps.length := by
  induction ps with
  | nil => rfl
  | cons p ps ih => simp [changedLabels, relative_changes p h k hne, ih, Nat.add_comm]

theorem all_continental_labels_changed (h k : Int)
    (hh : 0 ≤ h ∧ h < 7) (hk : 0 ≤ k ∧ k < 7) (hne : h ≠ k) (ps : List Int) :
    changedLabels continentalDegree h k ps = ps.length := by
  induction ps with
  | nil => rfl
  | cons p ps ih => simp [changedLabels, continental_degree_changes p h k hh hk hne, ih, Nat.add_comm]

theorem all_chromatic_labels_changed (h k : Fin 7) (hne : h ≠ k) (ps : List Int) :
    changedLabels chromaticDegree (homeLocation h) (homeLocation k) ps = ps.length := by
  induction ps with
  | nil => rfl
  | cons p ps ih => simp [changedLabels, all_chromatic_home_changes p h k hne, ih, Nat.add_comm]

/-- Arbitrary permanent knowledge (chord templates, neighbors, ocean status,
 etc.). It need not be unique at every point. A home-indexed view is derived
 from the same underlying function, not independently learned facts. -/
def modalView {α : Type} (knowledge : Int → α) (h r : Int) : α :=
  knowledge (recover r h)

theorem view_preserves_knowledge {α : Type} (knowledge : Int → α) (p h : Int) :
    modalView knowledge h (relative p h) = knowledge p := by
  simp only [modalView, relative_roundtrip]

theorem view_rehome_preserves_knowledge {α : Type} (knowledge : Int → α) (p h k : Int) :
    modalView knowledge k (rehome (relative p h) h k) = knowledge p := by
  rw [rehome_correct, view_preserves_knowledge]

/-- Explicit storage accounting for full independent row materialization;
not a lower bound on compressed representations or human memory. -/
def sharedMapEntries (points : Nat) : Nat := points

def materializedMapEntries (homes points : Nat) : Nat := homes * points

theorem seven_continental_maps : materializedMapEntries 7 7 = 49 := by decide

theorem seven_chromatic_maps : materializedMapEntries 7 12 = 84 := by decide

/-- Cost model: a materialized relative label changes on every distinct home
transition. Count changed slots only; no claim of a machine instruction bound.
The same home sequence and identical registered points are supplied to both. -/
def countOverTransitions (f : Int → Int → Int) (ps : List Int) : Int → List Int → Nat
  | _, [] => 0
  | h, k :: ks => changedLabels f h k ps + countOverTransitions f ps k ks

def distinctTransitions : Int → List Int → Nat
  | _, [] => 0
  | h, k :: ks => (if h = k then 0 else 1) + distinctTransitions k ks

theorem fixed_trace_zero (ps : List Int) (h : Int) (hs : List Int) :
    countOverTransitions permanent ps h hs = 0 := by
  induction hs generalizing h with
  | nil => rfl
  | cons k ks ih => simp [countOverTransitions, fixed_labels_unchanged, ih]

theorem same_home_zero (f : Int → Int → Int) (h : Int) (ps : List Int) :
    changedLabels f h h ps = 0 := by
  induction ps with
  | nil => rfl
  | cons p ps ih => simp [changedLabels, ih]

theorem relative_trace_exact (ps : List Int) (h : Int) (hs : List Int) :
    countOverTransitions relative ps h hs = ps.length * distinctTransitions h hs := by
  induction hs generalizing h with
  | nil => simp [countOverTransitions, distinctTransitions]
  | cons k ks ih =>
    by_cases he : h = k
    · subst k
      simp [countOverTransitions, distinctTransitions, same_home_zero, ih]
    · simp [countOverTransitions, distinctTransitions, he, all_relative_labels_changed h k he, ih, Nat.mul_add, Nat.add_comm]

end V40
end MusicalCoordinates
