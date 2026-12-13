import Mathlib

/-! v0.57: numeric view adapters and explicit rule inventories. These results
are conditional on a stated interface contract, not human learning bounds. -/
namespace MusicalCoordinates
namespace V57

inductive View where
  | collection
  | absolute
  | tonic
  deriving DecidableEq

def encodePoint (v : View) (a h p : Int) : Int :=
  match v with
  | .collection => p
  | .absolute => p + a
  | .tonic => p - h

def decodePoint (v : View) (a h p : Int) : Int :=
  match v with
  | .collection => p
  | .absolute => p - a
  | .tonic => p + h

def encodeDistance (inclusive : Bool) (d : Int) : Int :=
  if inclusive then (if 0 ≤ d then d + 1 else d - 1) else d

def decodeDistance (inclusive : Bool) (d : Int) : Int :=
  if inclusive then (if 0 < d then d - 1 else d + 1) else d

theorem point_roundtrip (v : View) (a h p : Int) :
    decodePoint v a h (encodePoint v a h p) = p := by
  cases v <;> simp [decodePoint, encodePoint] <;> omega

theorem distance_roundtrip (b : Bool) (d : Int) :
    decodeDistance b (encodeDistance b d) = d := by
  cases b with
  | false => rfl
  | true =>
    by_cases h : 0 ≤ d
    · have hp : 0 < d + 1 := by omega
      simp [encodeDistance, decodeDistance, h, hp] <;> omega
    · have hn : ¬ 0 < d - 1 := by omega
      simp [encodeDistance, decodeDistance, h, hn] <;> omega

def observation (v : View) (b : Bool) (a h p d : Int) : Int × Int × Int :=
  let pp := decodePoint v a h (encodePoint v a h p)
  let dd := decodeDistance b (encodeDistance b d)
  (pp, dd, pp + dd)

theorem observation_preserved (v : View) (b : Bool) (a h p d : Int) :
    observation v b a h p d = (p,d,p+d) := by
  simp only [observation, point_roundtrip, distance_roundtrip]

theorem common_local_observation (v : View) (b : Bool) (a h p d : Int) :
    observation v b a h p d = observation .collection false a h p d := by
  simp only [observation_preserved]

-- Requested views are legitimate outputs, not removable internal overhead.
def message (v : View) (b : Bool) (a h p d : Int) : Int × Int :=
  (encodePoint v a h p, encodeDistance b d)

theorem requested_message_parity (fromView toView : View) (fromInclusive toInclusive : Bool)
    (a h p d : Int) :
    message toView toInclusive a h
      (decodePoint fromView a h (encodePoint fromView a h p))
      (decodeDistance fromInclusive (encodeDistance fromInclusive d)) =
      message toView toInclusive a h p d := by
  simp only [point_roundtrip, distance_roundtrip]

theorem collection_home_invariant (a h k p : Int) :
    encodePoint .collection a h p = encodePoint .collection a k p := rfl

theorem tonic_home_changes (a h k p : Int) (hne : h ≠ k) :
    encodePoint .tonic a h p ≠ encodePoint .tonic a k p := by
  simp only [encodePoint]
  omega

theorem absolute_anchor_changes (a b h p : Int) (hne : a ≠ b) :
    encodePoint .absolute a h p ≠ encodePoint .absolute b h p := by
  simp only [encodePoint]
  omega

-- A rule identity is an inventory entry. Duplicate entries may share an
-- implementation. This is a counting result, not a universal knowledge metric.
theorem shared_inventory_monotone (a b : Finset Nat) (h : a ⊆ b) :
    a.card ≤ b.card := Finset.card_le_card h

theorem duplicate_rule_idempotent (a : Finset Nat) : a ∪ a = a := by simp

theorem shared_inventory_bound (a b : Finset Nat) :
    (a ∪ b).card ≤ a.card + b.card := by
  exact Finset.card_union_le a b

-- A first-match search and a preselected interface need not have equal cost.
def checks : List Bool → Nat
  | [] => 0
  | b :: bs => if b then 1 else 1 + checks bs

theorem dispatch_bound (bs : List Bool) : checks bs ≤ bs.length := by
  induction bs with
  | nil => simp [checks]
  | cons b bs ih => cases b <;> simp [checks] <;> omega

theorem direct_dispatch_counterexample : checks [false,false,true] > 1 := by decide

theorem preselected_tie (common : Nat) : common + 0 = common := by omega

-- Separate costs for necessary common work, residual architectural work,
-- adapter knowledge/administration, and any source-only optimization credit.
theorem administration_threshold (common residual oldAdmin newAdmin credit : Nat) :
    common + newAdmin + credit ≤ common + residual + oldAdmin ↔
      newAdmin + credit ≤ residual + oldAdmin := by omega

theorem complete_remedy_strict (common oldAdmin newAdmin : Nat) (h : newAdmin < oldAdmin) :
    common + newAdmin < common + oldAdmin := by omega

theorem complete_remedy_tie (common oldAdmin newAdmin : Nat) (h : newAdmin = oldAdmin) :
    common + newAdmin = common + oldAdmin := by omega

end V57
end MusicalCoordinates
