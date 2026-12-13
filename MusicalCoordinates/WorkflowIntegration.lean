import Mathlib
import MusicalCoordinates.CumulativeReconciliation

/-! v0.60: sequential handoffs in a fixed numerical frame, with arbitrary
semantic edits. Runtime cost and cache experiments are separately tested in
Python. This is a uniform codec model, not a theorem about human cognition. -/
namespace MusicalCoordinates
namespace V60

abbrev Code := V57.View × Bool
abbrev Payload := Int × List Int

def nativeCode : Code := (.collection, false)

def encodePayload (c : Code) (a h : Int) (p : Payload) : Payload :=
  (V57.encodePoint c.1 a h p.1, p.2.map (V57.encodeDistance c.2))

def decodePayload (c : Code) (a h : Int) (p : Payload) : Payload :=
  (V57.decodePoint c.1 a h p.1, p.2.map (V57.decodeDistance c.2))

theorem payload_roundtrip (c : Code) (a h : Int) (p : Payload) :
    decodePayload c a h (encodePayload c a h p) = p := by
  rcases p with ⟨root, ds⟩
  change (V57.decodePoint c.1 a h (V57.encodePoint c.1 a h root),
    (ds.map (V57.encodeDistance c.2)).map (V57.decodeDistance c.2)) = (root, ds)
  have hr : V57.decodePoint c.1 a h (V57.encodePoint c.1 a h root) = root :=
    V57.point_roundtrip c.1 a h root
  have hd : (ds.map (V57.encodeDistance c.2)).map (V57.decodeDistance c.2) = ds := by
    induction ds with
    | nil => rfl
    | cons d rest ih =>
      change V57.decodeDistance c.2 (V57.encodeDistance c.2 d) ::
        (rest.map (V57.encodeDistance c.2)).map (V57.decodeDistance c.2) = d :: rest
      rw [V57.distance_roundtrip c.2 d, ih]
  rw [hr, hd]

theorem native_encode (a h : Int) (p : Payload) : encodePayload nativeCode a h p = p := by
  rcases p with ⟨root, ds⟩
  change (root, ds.map (fun d : Int => d)) = (root, ds)
  have hm : ds.map (fun d : Int => d) = ds := by
    induction ds with
    | nil => rfl
    | cons d rest ih =>
      change d :: rest.map (fun x : Int => x) = d :: rest
      rw [ih]
  exact congrArg (fun xs : List Int => (root, xs)) hm

theorem native_decode (a h : Int) (p : Payload) : decodePayload nativeCode a h p = p := by
  rcases p with ⟨root, ds⟩
  change (root, ds.map (fun d : Int => d)) = (root, ds)
  have hm : ds.map (fun d : Int => d) = ds := by
    induction ds with
    | nil => rfl
    | cons d rest ih =>
      change d :: rest.map (fun x : Int => x) = d :: rest
      rw [ih]
  exact congrArg (fun xs : List Int => (root, xs)) hm

def transcode (src dst : Code) (a h : Int) (p : Payload) : Payload :=
  encodePayload dst a h (decodePayload src a h p)

theorem handoff_preserves (src dst : Code) (a h : Int) (p : Payload) :
    transcode src dst a h (encodePayload src a h p) = encodePayload dst a h p := by
  change encodePayload dst a h (decodePayload src a h (encodePayload src a h p)) =
    encodePayload dst a h p
  exact congrArg (encodePayload dst a h) (payload_roundtrip src a h p)

theorem consecutive_handoff (src mid dst : Code) (a h : Int) (p : Payload) :
    transcode mid dst a h (transcode src mid a h p) = transcode src dst a h p := by
  change encodePayload dst a h
    (decodePayload mid a h (encodePayload mid a h (decodePayload src a h p))) =
    encodePayload dst a h (decodePayload src a h p)
  exact congrArg (encodePayload dst a h)
    (payload_roundtrip mid a h (decodePayload src a h p))

-- Each stage may apply an arbitrary semantic edit on the same object.
-- Fixed frame parameters here; the Python model also changes anchor/home.
def semanticRun (p : Payload) : List (Code × (Payload → Payload)) → Payload
  | [] => p
  | st :: rest => semanticRun (st.2 p) rest

def runWorkflow (a h : Int) (src : Code) (p : Payload) :
    List (Code × (Payload → Payload)) → Payload
  | [] => decodePayload src a h p
  | st :: rest => runWorkflow a h st.1
      (encodePayload st.1 a h (st.2 (decodePayload src a h p))) rest

theorem workflow_observation (a h : Int) (src : Code) (p : Payload)
    (stages : List (Code × (Payload → Payload))) :
    runWorkflow a h src p stages = semanticRun (decodePayload src a h p) stages := by
  induction stages generalizing src p with
  | nil => rfl
  | cons st rest ih =>
    change runWorkflow a h st.1
      (encodePayload st.1 a h (st.2 (decodePayload src a h p))) rest =
      semanticRun (st.2 (decodePayload src a h p)) rest
    calc
      runWorkflow a h st.1
        (encodePayload st.1 a h (st.2 (decodePayload src a h p))) rest =
          semanticRun (decodePayload st.1 a h
            (encodePayload st.1 a h (st.2 (decodePayload src a h p)))) rest :=
        ih st.1 (encodePayload st.1 a h (st.2 (decodePayload src a h p)))
      _ = semanticRun (st.2 (decodePayload src a h p)) rest :=
        congrArg (fun x => semanticRun x rest)
          (payload_roundtrip st.1 a h (st.2 (decodePayload src a h p)))

theorem workflow_from_known (a h : Int) (src : Code) (p : Payload)
    (stages : List (Code × (Payload → Payload))) :
    runWorkflow a h src (encodePayload src a h p) stages = semanticRun p stages := by
  calc
    runWorkflow a h src (encodePayload src a h p) stages =
      semanticRun (decodePayload src a h (encodePayload src a h p)) stages :=
        workflow_observation a h src (encodePayload src a h p) stages
    _ = semanticRun p stages :=
        congrArg (fun x => semanticRun x stages) (payload_roundtrip src a h p)

theorem arbitrary_workflow_parity (a h : Int) (src dst : Code) (p : Payload)
    (stages : List (Code × (Payload → Payload))) :
    runWorkflow a h src (encodePayload src a h p) stages =
      runWorkflow a h dst (encodePayload dst a h p) stages := by
  calc
    runWorkflow a h src (encodePayload src a h p) stages = semanticRun p stages :=
      workflow_from_known a h src p stages
    _ = runWorkflow a h dst (encodePayload dst a h p) stages :=
      (workflow_from_known a h dst p stages).symm

-- Local availability of a code in every task is not equivalent to the
-- existence of one code admissible everywhere.
def pointDomain (task : Bool) (c : Code) : Prop :=
  if task then c.1 = .absolute else c.1 = .tonic

theorem local_coverage (task : Bool) : ∃ c : Code, pointDomain task c := by
  cases task with
  | false => exact ⟨(.tonic, false), rfl⟩
  | true => exact ⟨(.absolute, false), rfl⟩

theorem no_uniform_code_in_restricted_domains : ¬ ∃ c : Code, ∀ t : Bool, pointDomain t c := by
  rintro ⟨c, hc⟩
  have ha : c.1 = V57.View.absolute := hc true
  have ht : c.1 = V57.View.tonic := hc false
  have hconflict : V57.View.absolute = V57.View.tonic := ha.symm.trans ht
  cases hconflict

def switchCount (src : Code) : List Code → Nat
  | [] => 0
  | dst :: rest => (if src = dst then 0 else 1) + switchCount dst rest

theorem uniform_switch_zero (c : Code) (n : Nat) :
    switchCount c (List.replicate n c) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.replicate_succ]
    change (if c = c then 0 else 1) + switchCount c (List.replicate n c) = 0
    simp only [if_pos rfl, ih, Nat.add_zero]

theorem switch_count_bound (src : Code) (path : List Code) :
    switchCount src path ≤ path.length := by
  induction path generalizing src with
  | nil => simp [switchCount]
  | cons dst rest ih =>
    have hr := ih dst
    by_cases he : src = dst <;> simp [switchCount, he] <;> omega

theorem distinct_handoff_positive (src dst : Code) (h : src ≠ dst) :
    switchCount src [dst] = 1 := by simp [switchCount, h]

-- Explicit common weighting: local overhead can vanish yet a positive
-- incremental boundary cost can remain. A zero boundary cost is a tie.
theorem local_zero_global_strict (common boundary : Nat) (h : 0 < boundary) :
    common < common + boundary := by omega

theorem integration_threshold (common residual boundary oldAdmin newAdmin credit : Nat) :
    common + newAdmin + credit ≤ common + residual + boundary + oldAdmin ↔
      newAdmin + credit ≤ residual + boundary + oldAdmin := by omega

-- A projection can collapse different registered structures. A chord label
-- omitting voicing cannot in general restore it without retained side data.
theorem projection_collision_no_decoder {α β : Type*} (project : α → β)
    (x y : α) (hne : x ≠ y) (he : project x = project y) :
    ¬ ∃ recover : β → α, ∀ z, recover (project z) = z := by
  rintro ⟨recover, hr⟩
  apply hne
  calc
    x = recover (project x) := (hr x).symm
    _ = recover (project y) := congrArg recover he
    _ = y := hr y

end V60
end MusicalCoordinates
