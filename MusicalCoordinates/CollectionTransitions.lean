import MusicalCoordinates.ReferenceFrameLocality

/-! Stage II-B: registered anchors, mixed-frame operations, active/passive
collection changes. Both sides use signed coordinates. Counts below concern
explicit frame visits with fixed start/end storage, not all possible algorithms. -/
namespace MusicalCoordinates
namespace V43

inductive Frame where
  | star | planet
  deriving DecidableEq, Repr

structure State where
  anchor : Int
  coord : Int
  frame : Frame

def star (s : State) : Int :=
  match s.frame with
  | .star => s.coord
  | .planet => s.anchor + s.coord

def planet (s : State) : Int :=
  match s.frame with
  | .star => s.coord - s.anchor
  | .planet => s.coord

theorem planet_from_star (s : State) : planet s = star s - s.anchor := by
  cases s with
  | mk a x f => cases f <;> simp [planet, star] <;> omega

theorem star_from_planet (s : State) : star s = s.anchor + planet s := by
  cases s with
  | mk a x f => cases f <;> simp [planet, star] <;> omega

def inFrame (s : State) (f : Frame) : State :=
  match f with
  | .star => ⟨s.anchor, star s, .star⟩
  | .planet => ⟨s.anchor, planet s, .planet⟩

theorem inFrame_star (s : State) (f : Frame) : star (inFrame s f) = star s := by
  cases f with
  | star => rfl
  | planet =>
    change s.anchor + planet s = star s
    exact (star_from_planet s).symm

theorem inFrame_planet (s : State) (f : Frame) : planet (inFrame s f) = planet s := by
  cases f with
  | star =>
    change star s - s.anchor = planet s
    exact (planet_from_star s).symm
  | planet => rfl

theorem inFrame_anchor (s : State) (f : Frame) : (inFrame s f).anchor = s.anchor := by
  cases f <;> rfl

/-- Shift anchor and sounding pitch together; retain contextual coordinate. -/
def transpose (s : State) (d : Int) : State :=
  match s.frame with
  | .star => ⟨s.anchor + d, s.coord + d, .star⟩
  | .planet => ⟨s.anchor + d, s.coord, .planet⟩

/-- Shift anchor while retaining the sounding pitch. -/
def reframe (s : State) (d : Int) : State :=
  match s.frame with
  | .star => ⟨s.anchor + d, s.coord, .star⟩
  | .planet => ⟨s.anchor + d, s.coord - d, .planet⟩

def chromatic (s : State) (d : Int) : State :=
  ⟨s.anchor, s.coord + d, s.frame⟩

theorem transpose_anchor (s : State) (d : Int) : (transpose s d).anchor = s.anchor + d := by
  cases s with
  | mk a x f => cases f <;> rfl

theorem reframe_anchor (s : State) (d : Int) : (reframe s d).anchor = s.anchor + d := by
  cases s with
  | mk a x f => cases f <;> rfl

theorem transpose_star (s : State) (d : Int) : star (transpose s d) = star s + d := by
  cases s with
  | mk a x f => cases f <;> simp [transpose, star] <;> omega

theorem transpose_planet (s : State) (d : Int) : planet (transpose s d) = planet s := by
  cases s with
  | mk a x f => cases f <;> simp [transpose, planet] <;> omega

theorem reframe_star (s : State) (d : Int) : star (reframe s d) = star s := by
  cases s with
  | mk a x f => cases f <;> simp [reframe, star] <;> omega

theorem reframe_planet (s : State) (d : Int) : planet (reframe s d) = planet s - d := by
  cases s with
  | mk a x f => cases f <;> simp [reframe, planet] <;> omega

theorem chromatic_anchor (s : State) (d : Int) : (chromatic s d).anchor = s.anchor := by
  rfl

theorem chromatic_star (s : State) (d : Int) : star (chromatic s d) = star s + d := by
  cases s with
  | mk a x f => cases f <;> simp [chromatic, star] <;> omega

theorem chromatic_planet (s : State) (d : Int) : planet (chromatic s d) = planet s + d := by
  cases s with
  | mk a x f => cases f <;> simp [chromatic, planet] <;> omega

inductive Op where
  | starLocal (f : Int → Int)
  | planetLocal (f : Int → Int)
  | shift (d : Int)
  | active (d : Int)
  | passive (d : Int)

def step (s : State) : Op → State
  | .starLocal f => ⟨s.anchor, f (star s), .star⟩
  | .planetLocal f => ⟨s.anchor, f (planet s), .planet⟩
  | .shift d => chromatic s d
  | .active d => transpose s d
  | .passive d => reframe s d

/-- Canonical semantic state: (registered anchor, registered sounding pitch). -/
def meaning (s : State) : Int × Int := (s.anchor, star s)

def idealStep (m : Int × Int) : Op → Int × Int
  | .starLocal f => (m.1, f m.2)
  | .planetLocal f => (m.1, m.1 + f (m.2 - m.1))
  | .shift d => (m.1, m.2 + d)
  | .active d => (m.1 + d, m.2 + d)
  | .passive d => (m.1 + d, m.2)

theorem step_correct (s : State) (op : Op) :
    meaning (step s op) = idealStep (meaning s) op := by
  cases op with
  | starLocal f => rfl
  | planetLocal f =>
    change (s.anchor, s.anchor + f (planet s)) =
      (s.anchor, s.anchor + f (star s - s.anchor))
    rw [planet_from_star]
  | shift d => simp [step, meaning, idealStep, chromatic_star, chromatic_anchor]
  | active d => simp [step, meaning, idealStep, transpose_anchor, transpose_star]
  | passive d => simp [step, meaning, idealStep, reframe_anchor, reframe_star]

def run : List Op → State → State
  | [], s => s
  | op :: ops, s => run ops (step s op)

def idealRun : List Op → (Int × Int) → Int × Int
  | [], m => m
  | op :: ops, m => idealRun ops (idealStep m op)

theorem run_correct (ops : List Op) (s : State) :
    meaning (run ops s) = idealRun ops (meaning s) := by
  induction ops generalizing s with
  | nil => rfl
  | cons op ops ih => simp only [run, idealRun, ih, step_correct]

/-- Observing both frames after every instruction, including anchor changes. -/
def observe (s : State) : Int × Int × Int := (s.anchor, star s, planet s)
def idealObserve (m : Int × Int) : Int × Int × Int := (m.1, m.2, m.2 - m.1)

theorem observe_correct (s : State) : observe s = idealObserve (meaning s) := by
  simp [observe, idealObserve, meaning, planet_from_star]

def trace : List Op → State → List (Int × Int × Int)
  | [], _ => []
  | op :: ops, s => observe (step s op) :: trace ops (step s op)

def idealTrace : List Op → (Int × Int) → List (Int × Int × Int)
  | [], _ => []
  | op :: ops, m => idealObserve (idealStep m op) :: idealTrace ops (idealStep m op)

theorem trace_correct (ops : List Op) (s : State) :
    trace ops s = idealTrace ops (meaning s) := by
  induction ops generalizing s with
  | nil => rfl
  | cons op ops ih => simp only [trace, idealTrace, observe_correct, ih, step_correct]

/-- Cost of a change of storage frame, with both coordinates in signed form. -/
def mismatch (a b : Frame) : Nat := if a = b then 0 else 1

theorem mismatch_self (f : Frame) : mismatch f f = 0 := by simp [mismatch]
theorem mismatch_symm (a b : Frame) : mismatch a b = mismatch b a := by
  cases a <;> cases b <;> decide

theorem mismatch_triangle (a b c : Frame) :
    mismatch a c ≤ mismatch a b + mismatch b c := by
  cases a <;> cases b <;> cases c <;> decide

/-- Visit required frames in order and end in the requested storage frame. -/
def retainedVisits (home current : Frame) : List Frame → Nat
  | [] => mismatch current home
  | f :: fs => mismatch current f + retainedVisits home f fs

/-- Force every operation to begin and end in the same home frame. -/
def pinnedVisits (home : Frame) : List Frame → Nat
  | [] => 0
  | f :: fs => 2 * mismatch home f + pinnedVisits home fs

theorem retained_bound (home current : Frame) (fs : List Frame) :
    retainedVisits home current fs ≤ mismatch current home + pinnedVisits home fs := by
  induction fs generalizing current with
  | nil => simp [retainedVisits, pinnedVisits]
  | cons f fs ih =>
    simp only [retainedVisits, pinnedVisits]
    have h₁ := mismatch_triangle current home f
    have h₂ := ih f
    have h₃ := mismatch_symm f home
    omega

theorem retained_le_pinned (home : Frame) (fs : List Frame) :
    retainedVisits home home fs ≤ pinnedVisits home fs := by
  have h := retained_bound home home fs
  simpa only [mismatch_self, Nat.zero_add] using h

/-- Two consecutive opposite-frame visits already give strict improvement. -/
theorem strict_example : retainedVisits .star .star [.planet, .planet] <
    pinnedVisits .star [.planet, .planet] := by decide

end V43
end MusicalCoordinates
