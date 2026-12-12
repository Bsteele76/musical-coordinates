import MusicalCoordinates.SharedShortcutRemedies

/-! Stage III-C: a typed procedure language with an explicit compiler.
The input is a shared semantic procedure, not an arbitrary conventional score.
Ordinal literals and signed literals are alternative pre-encoded inputs.
Shortcut costs are common; arbitrary local functions are charged as black boxes.
The trace observes both registered coordinates after each instruction. -/
namespace MusicalCoordinates
namespace V47

inductive Instruction where
  | group (g : V45.Group)
  | shortcut (frame : V43.Frame) (fn : Int → Int) (fee : Nat)
  | active (delta : Int)
  | passive (delta : Int)
  | chromatic (frame : V43.Frame) (delta : Int)

structure Visit where
  frame : V43.Frame
  op : V43.Op

/-- Modal/home, spelling or other declared metadata can travel as opaque
payloads. This module preserves the payloads, not their musical interpretation. -/
structure Event where
  instruction : Instruction
  payload : List Int

def localOp (f : V43.Frame) (fn : Int → Int) : V43.Op :=
  match f with
  | .star => .starLocal fn
  | .planet => .planetLocal fn

def compileOne (ordinal : Bool) : Instruction → Visit
  | .group g => ⟨g.frame, V45.groupOp ordinal g⟩
  | .shortcut f fn _ => ⟨f, localOp f fn⟩
  | .active d => ⟨.planet, .active d⟩
  | .passive d => ⟨.star, .passive d⟩
  | .chromatic f d => ⟨f, .shift d⟩

theorem compile_one_eq (i : Instruction) : compileOne true i = compileOne false i := by
  cases i with
  | group g => simp [compileOne, V45.group_op_equivalence]
  | shortcut f fn fee => rfl
  | active d => rfl
  | passive d => rfl
  | chromatic f d => rfl

def compile (ordinal : Bool) (es : List Event) : List (Visit × List Int) :=
  es.map (fun e => (compileOne ordinal e.instruction, e.payload))

theorem compile_eq (es : List Event) : compile true es = compile false es := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    change (compileOne true e.instruction, e.payload) :: compile true es =
      (compileOne false e.instruction, e.payload) :: compile false es
    rw [compile_one_eq, ih]

/-- The local execution first visits the required frame. A pinned procedure
also returns to home. These are concrete state transitions. -/
def visitStep (home : V43.Frame) (pinned : Bool) (s : V43.State) (v : Visit) : V43.State :=
  let t := V43.step (V43.inFrame s v.frame) v.op
  if pinned then V43.inFrame t home else t

theorem visit_meaning (home : V43.Frame) (pinned : Bool) (s : V43.State) (v : Visit) :
    V43.meaning (visitStep home pinned s v) = V43.idealStep (V43.meaning s) v.op := by
  cases pinned <;>
    simp [visitStep, V45.in_frame_meaning, V43.step_correct]

abbrev Observation := (Int × Int × Int) × List Int

def trace (home : V43.Frame) (pinned : Bool) : List (Visit × List Int) → V43.State → List Observation
  | [], _ => []
  | v :: vs, s =>
    let t := visitStep home pinned s v.1
    (V43.observe t, v.2) :: trace home pinned vs t

def idealTrace : List (Visit × List Int) → (Int × Int) → List Observation
  | [], _ => []
  | v :: vs, m =>
    let t := V43.idealStep m v.1.op
    (V43.idealObserve t, v.2) :: idealTrace vs t

theorem trace_correct (home : V43.Frame) (pinned : Bool) (vs : List (Visit × List Int)) (s : V43.State) :
    trace home pinned vs s = idealTrace vs (V43.meaning s) := by
  induction vs generalizing s with
  | nil => rfl
  | cons v vs ih => simp only [trace, idealTrace, V43.observe_correct, visit_meaning, ih]

def run (home : V43.Frame) (pinned : Bool) : List (Visit × List Int) → V43.State → V43.State
  | [], s => V43.inFrame s home
  | v :: vs, s => run home pinned vs (visitStep home pinned s v.1)

def idealRun : List (Visit × List Int) → (Int × Int) → (Int × Int)
  | [], m => m
  | v :: vs, m => idealRun vs (V43.idealStep m v.1.op)

theorem run_correct (home : V43.Frame) (pinned : Bool) (vs : List (Visit × List Int)) (s : V43.State) :
    V43.meaning (run home pinned vs s) = idealRun vs (V43.meaning s) := by
  induction vs generalizing s with
  | nil => exact V45.in_frame_meaning s home
  | cons v vs ih => simp only [run, idealRun, ih, visit_meaning]

/-- Translation preserves EVERY observation, not just the last pitch. -/
theorem translation_trace (es : List Event) (home : V43.Frame) (s : V43.State) :
    trace home false (compile false es) s = trace home true (compile true es) s := by
  simp only [trace_correct, compile_eq]

theorem translation_final (es : List Event) (home : V43.Frame) (s : V43.State) :
    V43.meaning (run home false (compile false es) s) =
    V43.meaning (run home true (compile true es) s) := by
  simp only [run_correct, compile_eq]

/-- Primitive operations keep the scheduled frame. Hence the visit cost
is the explicit storage transition cost, not an arbitrary proxy. -/
theorem step_frame (s : V43.State) (i : Instruction) (ordinal : Bool) :
    (V43.step (V43.inFrame s (compileOne ordinal i).frame) (compileOne ordinal i).op).frame =
      (compileOne ordinal i).frame := by
  cases i with
  | group g => cases g with | mk first rest f fn => cases f <;> rfl
  | shortcut f fn fee => cases f <;> rfl
  | active d => rfl
  | passive d => rfl
  | chromatic f d => cases f <;> rfl

/-- Logical arithmetic costs. Shortcut fee is supplied identically on both
sides. Anchor-only transitions are scheduled in their invariant frame. -/
structure Weights where
  merge : Nat
  correction : Nat
  decode : Nat
  localWork : Nat
  switchFrame : Nat
  observe : Nat

def commonOne (w : Weights) : Instruction → Nat
  | .group g => w.merge * g.rest.length + w.localWork
  | .shortcut _ _ fee => fee
  | .active _ => w.localWork
  | .passive _ => w.localWork
  | .chromatic _ _ => w.localWork

def extraOne (w : Weights) : Instruction → Nat
  | .group g => w.correction * g.rest.length + w.decode
  | _ => 0

def commonCost (w : Weights) : List Event → Nat
  | [] => 0
  | e :: es => commonOne w e.instruction + w.observe + w.switchFrame + commonCost w es

def ordinalExtra (w : Weights) : List Event → Nat
  | [] => 0
  | e :: es => extraOne w e.instruction + ordinalExtra w es

def frames (es : List Event) : List V43.Frame :=
  es.map (fun e => (compileOne false e.instruction).frame)

/-- Both start and end in home. Observing both views uses one additional
conversion per instruction on either side, included in commonCost via
switchFrame. The observe weight counts other shared observation work.
Payload I/O is shared and not separately priced. -/
def cost (w : Weights) (home : V43.Frame) (ordinal pinned : Bool) (es : List Event) : Nat :=
  V45.cost ordinal pinned (commonCost w es) (ordinalExtra w es) home (frames es) w.switchFrame

theorem all_profiles_dominated (w : Weights) (home : V43.Frame) (ordinal pinned : Bool) (es : List Event) :
    cost w home false false es ≤ cost w home ordinal pinned es := by
  unfold cost
  exact V45.corrected_dominates_model _ _ _ _ _ _ _

theorem strict_if_ordinal (w : Weights) (home : V43.Frame) (es : List Event) (h : 0 < ordinalExtra w es) :
    cost w home false false es < cost w home true true es := by
  unfold cost
  exact V45.strict_ordinal _ _ h _ _ _

/-- A compiler may also incur a per-program adapter price. No dominance
claim is made unless that price fits inside the actual eliminated overhead. -/
theorem adapter_bound (old new adapter : Nat) (h : new ≤ old) :
    new + adapter ≤ old ↔ adapter ≤ old - new := by omega

/-- A concrete strict frame-only witness, with two shared local operations. -/
def witness : List Event :=
  [⟨.shortcut .planet (fun x => x + 1) 1, []⟩,
   ⟨.shortcut .planet (fun x => x + 1) 1, []⟩]

def unitWeights : Weights := ⟨1, 1, 1, 1, 1, 1⟩

theorem strict_witness : cost unitWeights .star false false witness <
    cost unitWeights .star true true witness := by decide

/-- The combined theorem quantifies over any program in THIS language.
It cannot establish dominance over an unmodeled primitive or encoding. -/
theorem architectural_dominance (es : List Event) (home : V43.Frame) (s : V43.State) (w : Weights) (_start : s.frame = home) :
    trace home false (compile false es) s = trace home true (compile true es) s ∧
    V43.meaning (run home false (compile false es) s) = V43.meaning (run home true (compile true es) s) ∧
    cost w home false false es ≤ cost w home true true es := by
  exact ⟨translation_trace es home s, translation_final es home s,
    all_profiles_dominated w home true true es⟩

end V47
end MusicalCoordinates
