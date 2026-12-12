import MusicalCoordinates.SinglePlaneDistanceAlgebra
import MusicalCoordinates.CollectionTransitions
import MusicalCoordinates.ContextTransmission

/-! Stage III-A: cross the direct inclusive/signed arithmetic factor with the
pinned/retained reference-frame factor. The zero interaction theorem concerns
this separable cost model, not every possible algorithm or notation. -/
namespace MusicalCoordinates
namespace V45

/-- Recover an exact displacement from a nonempty group of moves. -/
def signedGroup (first : Int) (rest : List Int) : Int := V39.signedRun first rest

def ordinalGroup (first : Int) (rest : List Int) : Int :=
  V39.decodeOrdinal (V39.directRun (V39.encodeOrdinal first) (rest.map V39.encodeOrdinal))

theorem group_equivalence (first : Int) (rest : List Int) :
    ordinalGroup first rest = signedGroup first rest := by
  simp only [ordinalGroup, signedGroup, V39.direct_run_equivalence, V39.decode_encode]

/-- Each group may parameterize an arbitrary local function, not just addition. -/
structure Group where
  first : Int
  rest : List Int
  frame : V43.Frame
  localFn : Int → Int → Int

def groupOp (ordinal : Bool) (g : Group) : V43.Op :=
  let d := if ordinal then ordinalGroup g.first g.rest else signedGroup g.first g.rest
  match g.frame with
  | .star => .starLocal (g.localFn d)
  | .planet => .planetLocal (g.localFn d)

theorem group_op_equivalence (g : Group) : groupOp true g = groupOp false g := by
  simp [groupOp, group_equivalence]

theorem compiled_equivalence (gs : List Group) :
    gs.map (groupOp true) = gs.map (groupOp false) := by
  induction gs with
  | nil => rfl
  | cons g gs ih => simp only [List.map_cons, group_op_equivalence, ih]

/-- Pinned storage returns to home after every operation. -/
def pinnedStep (home : V43.Frame) (s : V43.State) (op : V43.Op) : V43.State :=
  V43.inFrame (V43.step s op) home

theorem in_frame_meaning (s : V43.State) (f : V43.Frame) :
    V43.meaning (V43.inFrame s f) = V43.meaning s := by
  simp only [V43.meaning, V43.inFrame_anchor, V43.inFrame_star]

theorem pinned_step_correct (home : V43.Frame) (s : V43.State) (op : V43.Op) :
    V43.meaning (pinnedStep home s op) = V43.idealStep (V43.meaning s) op := by
  rw [pinnedStep, in_frame_meaning, V43.step_correct]

def pinnedRun (home : V43.Frame) : List V43.Op → V43.State → V43.State
  | [], s => s
  | op :: ops, s => pinnedRun home ops (pinnedStep home s op)

theorem pinned_run_correct (home : V43.Frame) (ops : List V43.Op) (s : V43.State) :
    V43.meaning (pinnedRun home ops s) = V43.idealRun ops (V43.meaning s) := by
  induction ops generalizing s with
  | nil => rfl
  | cons op ops ih => simp only [pinnedRun, V43.idealRun, ih, pinned_step_correct]

def pinnedTrace (home : V43.Frame) : List V43.Op → V43.State → List (Int × Int × Int)
  | [], _ => []
  | op :: ops, s => V43.observe (pinnedStep home s op) :: pinnedTrace home ops (pinnedStep home s op)

theorem pinned_trace_correct (home : V43.Frame) (ops : List V43.Op) (s : V43.State) :
    pinnedTrace home ops s = V43.idealTrace ops (V43.meaning s) := by
  induction ops generalizing s with
  | nil => rfl
  | cons op ops ih => simp only [pinnedTrace, V43.idealTrace, V43.observe_correct, ih, pinned_step_correct]

/-- The four profiles preserve the same registered semantic result, for groups of arbitrary local functions at a fixed anchor. -/
def runProfile (ordinal coupled : Bool) (home : V43.Frame) (gs : List Group) (s : V43.State) : V43.State :=
  if coupled then pinnedRun home (gs.map (groupOp ordinal)) s
  else V43.run (gs.map (groupOp ordinal)) s

theorem four_results (ordinal coupled : Bool) (home : V43.Frame) (gs : List Group) (s : V43.State) :
    V43.meaning (runProfile ordinal coupled home gs s) =
      V43.idealRun (gs.map (groupOp false)) (V43.meaning s) := by
  cases ordinal <;> cases coupled <;>
    simp [runProfile, compiled_equivalence, pinned_run_correct, V43.run_correct]

def traceProfile (ordinal coupled : Bool) (home : V43.Frame) (gs : List Group) (s : V43.State) : List (Int × Int × Int) :=
  if coupled then pinnedTrace home (gs.map (groupOp ordinal)) s
  else V43.trace (gs.map (groupOp ordinal)) s

theorem four_traces (ordinal coupled : Bool) (home : V43.Frame) (gs : List Group) (s : V43.State) :
    traceProfile ordinal coupled home gs s = V43.idealTrace (gs.map (groupOp false)) (V43.meaning s) := by
  cases ordinal <;> cases coupled <;>
    simp [traceProfile, compiled_equivalence, pinned_trace_correct, V43.trace_correct]

/-- Nonnegative weights for independent counters. Baseline includes common
work. `ordExtra` includes explicit ordinal normalization/corrections. -/
def cost (ordinal coupled : Bool) (base ordExtra : Nat) (home : V43.Frame) (visits : List V43.Frame) (weight : Nat) : Nat :=
  base + (if ordinal then ordExtra else 0) +
    weight * (if coupled then V43.pinnedVisits home visits else V43.retainedVisits home home visits)

theorem signed_no_more (coupled : Bool) (b o : Nat) (h : V43.Frame) (fs : List V43.Frame) (w : Nat) :
    cost false coupled b o h fs w ≤ cost true coupled b o h fs w := by
  cases coupled <;> simp [cost] <;> omega

theorem retained_no_more (ordinal : Bool) (b o : Nat) (h : V43.Frame) (fs : List V43.Frame) (w : Nat) :
    cost ordinal false b o h fs w ≤ cost ordinal true b o h fs w := by
  have hb := Nat.mul_le_mul_left w (V43.retained_le_pinned h fs)
  cases ordinal <;> simp [cost] <;> omega

/-- Exact zero factorial interaction in this separable cost model. -/
theorem zero_interaction (b o : Nat) (h : V43.Frame) (fs : List V43.Frame) (w : Nat) :
    cost true true b o h fs w + cost false false b o h fs w =
      cost false true b o h fs w + cost true false b o h fs w := by
  simp [cost] <;> omega

theorem corrected_dominates_model (ordinal coupled : Bool) (b o : Nat) (h : V43.Frame) (fs : List V43.Frame) (w : Nat) :
    cost false false b o h fs w ≤ cost ordinal coupled b o h fs w := by
  cases ordinal <;> cases coupled
  · exact le_rfl
  · exact retained_no_more false b o h fs w
  · exact signed_no_more false b o h fs w
  · exact le_trans (signed_no_more false b o h fs w) (retained_no_more true b o h fs w)

/-- Positive correction cost implies strict improvement even if no frame
switches can be removed. -/
theorem strict_ordinal (b o : Nat) (ho : 0 < o) (h : V43.Frame) (fs : List V43.Frame) (w : Nat) :
    cost false false b o h fs w < cost true true b o h fs w := by
  have hb := Nat.mul_le_mul_left w (V43.retained_le_pinned h fs)
  simp [cost] <;> omega

/-- A and D can interact outside separability. If A = D+o+c-credit,
A is no cheaper than D exactly when the compensating credit is bounded by
both isolated overheads. Use integers so no truncated subtraction occurs. -/
theorem credit_threshold (d o c credit : Int) :
    d ≤ d + o + c - credit ↔ credit ≤ o + c := by omega

/-- Isolated improvements do NOT logically imply combined dominance. -/
theorem isolated_not_enough : ∃ a b c d : Nat, d < b ∧ d < c ∧ a < d := by
  exact ⟨40, 70, 80, 50, by decide, by decide, by decide⟩

/-- Concrete common and ordinal counters for the grouped workload. Each
nonempty group has length(rest) merges and one local application. Direct
ordinal merging adds one correction per merge and one decode per group. -/
def mergeCount : List Group → Nat
  | [] => 0
  | g :: gs => g.rest.length + mergeCount gs

def measuredCost (ordinal coupled : Bool) (home : V43.Frame) (gs : List Group)
    (mergeWeight correctionWeight decodeWeight localWeight frameWeight : Nat) : Nat :=
  cost ordinal coupled (mergeWeight * mergeCount gs + localWeight * gs.length)
    (correctionWeight * mergeCount gs + decodeWeight * gs.length)
    home (gs.map Group.frame) frameWeight

theorem measured_zero_interaction (home : V43.Frame) (gs : List Group)
    (m c d l f : Nat) :
    measuredCost true true home gs m c d l f + measuredCost false false home gs m c d l f =
    measuredCost false true home gs m c d l f + measuredCost true false home gs m c d l f := by
  unfold measuredCost
  exact zero_interaction _ _ _ _ _

theorem measured_dominance (ordinal coupled : Bool) (home : V43.Frame) (gs : List Group)
    (m c d l f : Nat) :
    measuredCost false false home gs m c d l f ≤ measuredCost ordinal coupled home gs m c d l f := by
  unfold measuredCost
  exact corrected_dominates_model _ _ _ _ _ _ _

/-- A useful shortcut is shared: a chromatic translation can be performed
in either frame regardless of which arithmetic label produced the distance. -/
theorem shared_translation (a s first : Int) (rest : List Int) :
    a + (s - a + ordinalGroup first rest) = s + signedGroup first rest := by
  rw [group_equivalence]
  omega

end V45
end MusicalCoordinates
