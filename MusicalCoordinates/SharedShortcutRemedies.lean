import MusicalCoordinates.ArchitectureInteraction
import MusicalCoordinates.PermanentPointIdentity
import MusicalCoordinates.MeasurementSelection

/-! Stage III-B. Derived displays, geometric reuse and optional optimizations.
The exact equalities concern the specified adapters. The cost conclusions
are conditional on the stated accounting and do not assert a lower bound
for all possible musical representations. -/
namespace MusicalCoordinates
namespace V46

/-- A home-relative display is recoverable without changing the point. -/
def functionalView (p h : Int) : Int × Int := V40.registeredContinental p h

theorem functional_view_recovers (p h : Int) :
    V40.fromContinental (functionalView p h) h = p := by
  exact V40.continental_registered_roundtrip p h

/-- Any annotation of the registered point can use the same backing map. -/
theorem functional_lookup {α : Type} (knowledge : Int → α) (p h : Int) :
    knowledge (V40.fromContinental (functionalView p h) h) = knowledge p := by
  rw [functional_view_recovers]

/-- Numeric pitch, anchor and contextual address are jointly consistent. -/
theorem cached_star (s : V43.State) : s.anchor + V43.planet s = V43.star s :=
  (V43.star_from_planet s).symm

theorem cached_planet (s : V43.State) : V43.star s - s.anchor = V43.planet s :=
  (V43.planet_from_star s).symm

theorem active_cache_valid (s : V43.State) (d : Int) :
    V43.planet (V43.transpose s d) = V43.planet s := V43.transpose_planet s d

theorem passive_cache_valid (s : V43.State) (d : Int) :
    V43.star (V43.reframe s d) = V43.star s := V43.reframe_star s d

/-- A physical shape is a list of registered pitches (muted strings omitted).
Moving every sounded fret by d shifts every registered pitch by d. -/
def shapePitches (strings : List (Int × Int)) : List Int :=
  strings.map (fun x => x.1 + x.2)

def moveShape (d : Int) (strings : List (Int × Int)) : List (Int × Int) :=
  strings.map (fun x => (x.1, x.2 + d))

theorem shape_translation (d : Int) (strings : List (Int × Int)) :
    shapePitches (moveShape d strings) = (shapePitches strings).map (fun p => p + d) := by
  induction strings with
  | nil => rfl
  | cons x xs ih =>
    simp only [moveShape, shapePitches, List.map_cons] at ih ⊢
    rw [ih]
    congr 1 <;> omega

/-- A transposed shape retains its relative pitch information if its anchor moves too. -/
theorem shape_relative_translation (a d : Int) (ps : List Int) :
    (ps.map (fun p => p + d)).map (fun p => p - (a + d)) =
      ps.map (fun p => p - a) := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    simp only [List.map_cons, ih]
    congr 1 <;> omega

/-- Reusing a canonical distance table need not remove a traditional display. -/
theorem measurement_view_roundtrip (d : Fin 12) :
    V41.decode (V41.encode d) = d := V41.decode_encode d

theorem shared_signed_group (first : Int) (rest : List Int) :
    V45.ordinalGroup first rest = V45.signedGroup first rest :=
  V45.group_equivalence first rest

/-- A single-entry query cache. Reuse is valid only for an equal complete key.
The caller is responsible for including all relevant context and inputs in the key. -/
def memoRead {K V : Type} [DecidableEq K] (f : K → V) (old key : K) (value : V) : V :=
  if old = key then value else f key

theorem memo_read_correct {K V : Type} [DecidableEq K] (f : K → V)
    (old key : K) (value : V) (valid : value = f old) :
    memoRead f old key value = f key := by
  subst value
  unfold memoRead
  split_ifs with h
  · rw [h]
  · rfl

/-- Count misses starting with an empty single-entry cache. -/
def misses {K : Type} [DecidableEq K] (last : Option K) : List K → Nat
  | [] => 0
  | k :: ks => (if last = some k then 0 else 1) + misses (some k) ks

theorem misses_le_queries {K : Type} [DecidableEq K] (last : Option K) (ks : List K) :
    misses last ks ≤ ks.length := by
  induction ks generalizing last with
  | nil => simp [misses]
  | cons k ks ih =>
    have h := ih (some k)
    simp only [misses, List.length_cons]
    split_ifs <;> omega

theorem stable_key_hits {K : Type} [DecidableEq K] (key : K) (n : Nat) :
    misses (some key) (List.replicate n key) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate_succ, misses, ih]

theorem stable_key_one_miss {K : Type} [DecidableEq K] (key : K) (n : Nat) :
    misses none (key :: List.replicate n key) = 1 := by
  simp [misses, stable_key_hits]

/-- If the same requested shortcut is available to both, the common cost
cancels. Residual overhead stays unless eliminated or offset elsewhere. -/
theorem shared_cost_cancels (base shortcut residual : Nat) :
    base + shortcut ≤ base + shortcut + residual := by omega

theorem residual_strict (base shortcut residual : Nat) (h : 0 < residual) :
    base + shortcut < base + shortcut + residual := by omega

/-- Fixing frames alone still leaves the explicitly counted ordinal overhead. -/
theorem ordinal_residual_exact (b o : Nat) (h : V43.Frame)
    (fs : List V43.Frame) (w : Nat) :
    V45.cost true false b o h fs w = V45.cost false false b o h fs w + o := by
  simp [V45.cost] <;> omega

/-- Fixing ordinalization alone still leaves the pinned-frame excess, if any. -/
theorem frame_residual_exact (b o : Nat) (h : V43.Frame)
    (fs : List V43.Frame) (w : Nat) :
    V45.cost false true b o h fs w = V45.cost false false b o h fs w +
      (w * V43.pinnedVisits h fs - w * V43.retainedVisits h h fs) := by
  have hb := Nat.mul_le_mul_left w (V43.retained_le_pinned h fs)
  simp [V45.cost] <;> omega

/-- An adapter can have a real price; its benefit is not assumed free. -/
theorem adapter_break_even (base oldExtra adapterExtra : Nat) :
    base + adapterExtra ≤ base + oldExtra ↔ adapterExtra ≤ oldExtra := by omega

/-- When two equally useful implementations are both available, choosing the
cheaper one costs no more in the stated offline comparison. No search charge
is included; a runtime chooser must account for that separately. -/
def bestAvailable (direct shared : Nat) : Nat := min direct shared

theorem optional_direct (direct shared : Nat) : bestAvailable direct shared ≤ direct := by
  exact min_le_left _ _

theorem optional_shared (direct shared : Nat) : bestAvailable direct shared ≤ shared := by
  exact min_le_right _ _

theorem shared_port_dominates (direct shared old : Nat) (h : shared ≤ old) :
    bestAvailable direct shared ≤ old := le_trans (optional_shared _ _) h

end V46
end MusicalCoordinates
