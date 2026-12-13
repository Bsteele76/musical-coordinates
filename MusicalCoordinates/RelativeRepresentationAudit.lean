import MusicalCoordinates.PermanentPointIdentity

/-! v0.52: the common cyclic diatonic address layer of three relative
representations. The surface vocabularies and empirical workload are in the
Python companion. These theorems concern the address projection, not a full
Roman numeral, Nashville chart, or solfege grammar. -/
namespace MusicalCoordinates
namespace V52

def tonicDegree (p h : Int) : Int := V40.continentalDegree p h

def collectionDegree (p _h : Int) : Int := V40.continentalDegree p 0

def romanRoot (p h : Int) : Int := tonicDegree p h

def nashvilleRoot (p h : Int) : Int := collectionDegree p h

def doBasedRoot (p h : Int) : Int := tonicDegree p h

def laBasedRoot (p h : Int) : Int := collectionDegree p h

def coordinateRoot (p h : Int) : Int := collectionDegree p h

-- Equal address projections do not imply equal surface vocabularies or functions.
theorem tonic_projection_shared (p h : Int) : romanRoot p h = doBasedRoot p h := rfl

theorem collection_projection_shared (p h : Int) : nashvilleRoot p h = coordinateRoot p h := rfl

theorem la_projection_shared (p h : Int) : laBasedRoot p h = coordinateRoot p h := rfl

theorem collection_invariant (p h k : Int) : collectionDegree p h = collectionDegree p k := rfl

theorem tonic_changes (p h k : Int) (hh : 0 ≤ h ∧ h < 7)
    (hk : 0 ≤ k ∧ k < 7) (hne : h ≠ k) : tonicDegree p h ≠ tonicDegree p k :=
  V40.continental_degree_changes p h k hh hk hne

theorem tonic_materialized_changes (h k : Int) (hh : 0 ≤ h ∧ h < 7)
    (hk : 0 ≤ k ∧ k < 7) (hne : h ≠ k) (ps : List Int) :
    V40.changedLabels tonicDegree h k ps = ps.length := by
  exact V40.all_continental_labels_changed h k hh hk hne ps

theorem collection_materialized_changes (h k : Int) (ps : List Int) :
    V40.changedLabels collectionDegree h k ps = 0 := by
  induction ps with
  | nil => rfl
  | cons p ps ih => simp [V40.changedLabels, collectionDegree, ih]

-- Preserve registered position when a view includes its quotient and basis.
def registeredTonic (p h : Int) : Int × Int := V40.registeredContinental p h

def registeredCollection (p : Int) : Int × Int := V40.registeredContinental p 0

theorem registered_tonic_roundtrip (p h : Int) :
    V40.fromContinental (registeredTonic p h) h = p :=
  V40.continental_registered_roundtrip p h

theorem registered_collection_roundtrip (p : Int) :
    V40.fromContinental (registeredCollection p) 0 = p :=
  V40.continental_registered_roundtrip p 0

-- A requested tonic-relative view can be derived even from permanent storage.
def requestedTonic (stored : Int × Int) (h : Int) : Int :=
  tonicDegree (V40.fromContinental stored 0) h

theorem requested_view_parity (p h : Int) :
    requestedTonic (registeredCollection p) h = tonicDegree p h := by
  unfold requestedTonic
  rw [registered_collection_roundtrip]

-- Anchor is a registered semitone orientation, local is already a semitone value.
def sounding (anchor local : Int) : Int := anchor + local

def contextualize (anchor pitch : Int) : Int := pitch - anchor

theorem frame_roundtrip (a p : Int) : sounding a (contextualize a p) = p := by
  unfold sounding contextualize
  omega

theorem transposition_preserves_context (a p t : Int) :
    contextualize (a+t) (p+t) = contextualize a p := by
  unfold contextualize
  omega

-- Shared address pattern storage. Header costs are matched, not free.
def explicitSlots (orientations events : Nat) : Nat := orientations * events + orientations

def sharedSlots (orientations events : Nat) : Nat := events + orientations

theorem shared_storage_nonincrease (k n : Nat) (hk : 1 ≤ k) :
    sharedSlots k n ≤ explicitSlots k n := by
  have hm : 1 * n ≤ k * n := Nat.mul_le_mul_right n hk
  unfold sharedSlots explicitSlots
  omega

-- A tonic display required by the task changes in both architectures.
-- Stable internal storage does not erase a required output write.
theorem requested_output_changes (p h k : Int) (hh : 0 ≤ h ∧ h < 7)
    (hk : 0 ≤ k ∧ k < 7) (hne : h ≠ k) :
    requestedTonic (registeredCollection p) h ≠ requestedTonic (registeredCollection p) k := by
  simp only [requested_view_parity]
  exact tonic_changes p h k hh hk hne

-- Distinct home contexts can share the same collection-address payload.
theorem home_not_in_collection_payload :
    collectionDegree 4 0 = collectionDegree 4 5 ∧ (0 : Int) ≠ 5 := by decide

-- A root address by itself cannot encode arbitrary quality information.
def rootOnly (e : Int × Nat) : Int := e.1

theorem root_only_not_injective : ¬ Function.Injective rootOnly := by
  intro h
  have he : ((0 : Int), (0 : Nat)) = (0, 1) := h (show rootOnly (0, 0) = rootOnly (0, 1) from rfl)
  have hq := congrArg Prod.snd he
  simp at hq

end V52
end MusicalCoordinates
