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
  rw [V57.point_roundtrip, List.map_map]
  exact congrArg (fun xs : List Int => (root, xs)) (V58.distance_list_roundtrip c.2 ds)

theorem native_encode (a h : Int) (p : Payload) : encodePayload nativeCode a h p = p := by
  rcases p with ⟨root, ds⟩
  simp [encodePayload, nativeCode, V57.encodePoint, V57.encodeDistance]

theorem native_decode (a h : Int) (p : Payload) : decodePayload nativeCode a h p = p := by
  rcases p with ⟨root, ds⟩
  simp [decodePayload, nativeCode, V57.decodePoint, V57.decodeDistance]

def transcode (src dst : Code) (a h : Int) (p : Payload) : Payload :=
  encodePayload dst a h (decodePayload src a h p)

theorem handoff_preserves (src dst : Code) (a h : Int) (p : Payload) :
    transcode src dst a h (encodePayload src a h p) = encodePayload dst a h p := by
  unfold transcode
  rw [payload_roundtrip]

theorem consecutive_handoff (src mid dst : Code) (a h : Int) (p : Payload) :
    transcode mid dst a h (transcode src mid a h p) = transcode src dst a h p := by
  unfold transcode
  rw [payload_roundtrip]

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
    rw [ih, payload_roundtrip]

theorem workflow_from_known (a h : Int) (src : Code) (p : Payload)
    (stages : List (Code × (Payload → Payload))) :
    runWorkflow a h src (encodePayload src a h p) stages = semanticRun p stages := by
  rw [workflow_observation, payload_roundtrip]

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
  have contra : V57.View.absolute = V57.View.tonic := ha.symm.trans ht
  cases contra

def switchCount (src : Code) : List Code → Nat
  | [] => 0
  | dst :: rest => (if src = dst then 0 else 1) + switchCount dst rest

theorem uniform_switch_zero (c : Code) (n : Nat) :
    switchCount c (List.replicate n c) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate_succ, switchCount, ih]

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
