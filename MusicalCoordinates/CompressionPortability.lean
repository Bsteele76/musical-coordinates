import MusicalCoordinates.CompressionReconciliation

/-! v0.51: concrete semantics for a small registered-distance expression language.
An ordinal round trip uses the actual v0.39 encoding. A frame pair may be
cancelled ONLY when its two anchors agree. An independent zero-add shortcut
is available on either architecture. Costs are weighted primitive occurrences,
not CPU instructions, and internal intermediate values are not observed. -/
namespace MusicalCoordinates
namespace V51

inductive Expr where
  | value (x : Int)
  | move (e : Expr) (d : Int)
  | ordinalRound (e : Expr)
  | framePair (e : Expr) (enterAnchor exitAnchor : Int)
  | ordinalOutput (e : Expr)

def eval : Expr → Int
  | .value x => x
  | .move e d => eval e + d
  | .ordinalRound e => V39.decodeOrdinal (V39.encodeOrdinal (eval e))
  | .framePair e a b => eval e + a - b
  | .ordinalOutput e => V39.encodeOrdinal (eval e)

structure Policy where
  ordinal : Bool
  frame : Bool
  shared : Bool

structure Weights where
  add : Nat
  encode : Nat
  decode : Nat
  enter : Nat
  leave : Nat

def cost (w : Weights) : Expr → Nat
  | .value _ => 0
  | .move e _ => cost w e + w.add
  | .ordinalRound e => cost w e + w.encode + w.decode
  | .framePair e _ _ => cost w e + w.enter + w.leave
  | .ordinalOutput e => cost w e + w.encode

/-- These are executable rewrites, not assigned coverage masks. A distinct
anchor pair survives. A required ordinal output survives even full correction. -/
def optimize (p : Policy) : Expr → Expr
  | .value x => .value x
  | .move e d => if p.shared = true ∧ d = 0 then optimize p e else .move (optimize p e) d
  | .ordinalRound e => if p.ordinal then optimize p e else .ordinalRound (optimize p e)
  | .framePair e a b => if p.frame = true ∧ a = b then optimize p e else .framePair (optimize p e) a b
  | .ordinalOutput e => .ordinalOutput (optimize p e)

theorem rewrite_correct (p : Policy) (e : Expr) : eval (optimize p e) = eval e := by
  induction e with
  | value x => rfl
  | move e d ih =>
    by_cases h : p.shared = true ∧ d = 0
    · have hd := h.2
      simp only [optimize, if_pos h, eval, ih]
      omega
    · simp only [optimize, if_neg h, eval, ih]
  | ordinalRound e ih =>
    cases h : p.ordinal <;> simp [optimize, h, eval, V39.decode_encode, ih]
  | framePair e a b ih =>
    by_cases h : p.frame = true ∧ a = b
    · have hd := h.2
      simp only [optimize, if_pos h, eval, ih]
      omega
    · simp only [optimize, if_neg h, eval, ih]
  | ordinalOutput e ih => simp [optimize, eval, ih]

/-- Exact cost of the nodes actually removed by the executable policy. -/
def credit (w : Weights) (p : Policy) : Expr → Nat
  | .value _ => 0
  | .move e d => credit w p e + (if p.shared = true ∧ d = 0 then w.add else 0)
  | .ordinalRound e => credit w p e + (if p.ordinal then w.encode + w.decode else 0)
  | .framePair e a b => credit w p e + (if p.frame = true ∧ a = b then w.enter + w.leave else 0)
  | .ordinalOutput e => credit w p e

theorem exact_reconciliation (w : Weights) (p : Policy) (e : Expr) :
    cost w (optimize p e) + credit w p e = cost w e := by
  induction e with
  | value x => rfl
  | move e d ih =>
    by_cases h : p.shared = true ∧ d = 0 <;> simp [optimize, credit, cost, h] <;> omega
  | ordinalRound e ih =>
    cases h : p.ordinal <;> simp [optimize, credit, cost, h] <;> omega
  | framePair e a b ih =>
    by_cases h : p.frame = true ∧ a = b <;> simp [optimize, credit, cost, h] <;> omega
  | ordinalOutput e ih => simp [optimize, credit, cost] <;> omega

theorem credit_bound (w : Weights) (p : Policy) (e : Expr) : credit w p e ≤ cost w e := by
  have h := exact_reconciliation w p e
  omega

theorem cost_nonincrease (w : Weights) (p : Policy) (e : Expr) : cost w (optimize p e) ≤ cost w e := by
  have h := exact_reconciliation w p e
  omega

def corrected (s : Bool) : Policy := ⟨true, true, s⟩
def patched (o f s : Bool) : Policy := ⟨o, f, s⟩

/-- Matched shared shortcut privileges. The stronger correction removes at
least the nodes removed by any partial policy, for every expression. -/
theorem matched_dominance (w : Weights) (o f s : Bool) (e : Expr) :
    cost w (optimize (corrected s) e) ≤ cost w (optimize (patched o f s) e) := by
  induction e with
  | value x => simp [optimize, cost]
  | move e d ih =>
    by_cases h : s = true ∧ d = 0 <;> simp [optimize, corrected, patched, cost, h] at * <;> omega
  | ordinalRound e ih =>
    cases o <;> simp [optimize, corrected, patched, cost] at * <;> omega
  | framePair e a b ih =>
    cases f <;> by_cases h : a = b <;> simp [optimize, corrected, patched, cost, h] at * <;> omega
  | ordinalOutput e ih => simp [optimize, corrected, patched, cost] at * <;> omega

/-- Policies compose by union; overlap cannot be credited twice. -/
def join (p q : Policy) : Policy :=
  ⟨p.ordinal || q.ordinal, p.frame || q.frame, p.shared || q.shared⟩

theorem rewrite_join (p q : Policy) (e : Expr) :
    optimize p (optimize q e) = optimize (join p q) e := by
  induction e with
  | value x => rfl
  | move e d ih =>
    cases hp : p.shared <;> cases hq : q.shared <;> by_cases hd : d = 0 <;>
      simp [optimize, join, hp, hq, hd, ih]
  | ordinalRound e ih =>
    cases hp : p.ordinal <;> cases hq : q.ordinal <;>
      simp [optimize, join, hp, hq, ih]
  | framePair e a b ih =>
    cases hp : p.frame <;> cases hq : q.frame <;> by_cases hd : a = b <;>
      simp [optimize, join, hp, hq, hd, ih]
  | ordinalOutput e ih => simp [optimize, ih]

theorem join_self (p : Policy) : join p p = p := by
  cases p with
  | mk o f s => cases o <;> cases f <;> cases s <;> rfl

theorem rewrite_idempotent (p : Policy) (e : Expr) :
    optimize p (optimize p e) = optimize p e := by
  rw [rewrite_join, join_self]

theorem no_second_credit (w : Weights) (p : Policy) (e : Expr) :
    credit w p (optimize p e) = 0 := by
  have h := exact_reconciliation w p (optimize p e)
  rw [rewrite_idempotent] at h
  omega

/-- Preserve every explicitly requested observation in a finite list, not
just a selected final result. Separate expressions are evaluated separately. -/
theorem observation_preservation (p : Policy) (es : List Expr) :
    (es.map (optimize p)).map eval = es.map eval := by
  induction es with
  | nil => rfl
  | cons e es ih => simp only [List.map_cons, rewrite_correct, ih]

/-- Required output is not an eliminable internal conversion. -/
theorem required_output_retained (p : Policy) (e : Expr) :
    optimize p (.ordinalOutput e) = .ordinalOutput (optimize p e) := rfl

theorem unequal_anchors_retained (p : Policy) (e : Expr) (a b : Int) (h : a ≠ b) :
    optimize p (.framePair e a b) = .framePair (optimize p e) a b := by
  simp [optimize, h]

theorem unequal_anchors_not_identity (e : Expr) (a b : Int) (h : a ≠ b) :
    eval (.framePair e a b) ≠ eval e := by
  simp only [eval]
  omega

/-- A separate optimization of common work is not credit for fixing either
architectural problem. If shared privileges are unequal it can reverse a comparison. -/
theorem asymmetric_shortcut_witness :
    cost ⟨1,1,1,1,1⟩ (optimize (patched false false true) (.move (.value 4) 0)) <
    cost ⟨1,1,1,1,1⟩ (optimize (corrected false) (.move (.value 4) 0)) := by decide

/-- Residual overhead and measured administration must be compared together.
This is sufficient, not necessary, and assumes no exclusive innovation credit. -/
theorem dominance_with_admin (w : Weights) (o f s : Bool) (e : Expr)
    (oldAdmin newAdmin : Nat) (h : newAdmin ≤ oldAdmin) :
    cost w (optimize (corrected s) e) + newAdmin ≤
      cost w (optimize (patched o f s) e) + oldAdmin := by
  have hc := matched_dominance w o f s e
  omega

end V51
end MusicalCoordinates
