import MusicalCoordinates.ArchitecturalNecessity
import MusicalCoordinates.UniversalPitchGeography

/-! v0.85: representational invariance and conditional transition accounting.
These results concern semantic keys and declared costs, not mental operations. -/
namespace MusicalCoordinates.V85

-- An ordinal-only identity cannot distinguish two different locations when
-- each is viewed from itself. This holds for any downstream encoding.
theorem ordinal_only_not_point_key {K : Type} (f : ℤ → K)
    (key : ℤ → K) (hi : Function.Injective key)
    (ok : ∀ p h : ℤ, f ((p-h)%7) = key p) : False := by
  have h0 := ok 0 0
  have h1 := ok 1 1
  have e : key 0 = key 1 := by
    calc
      key 0 = f ((0-0 : ℤ)%7) := h0.symm
      _ = f ((1-1 : ℤ)%7) := by norm_num
      _ = key 1 := h1
  have bad := hi e
  norm_num at bad

-- The same obstruction holds for absolute-only labels under free alignment.
theorem star_only_not_point_key {K : Type} (f : ℤ → K)
    (key : ℤ → K) (hi : Function.Injective key)
    (ok : ∀ p a : ℤ, f ((p+a)%12) = key p) : False := by
  have h0 := ok 0 0
  have h1 := ok 1 11
  have e : key 0 = key 1 := by
    calc
      key 0 = f ((0+0 : ℤ)%12) := h0.symm
      _ = f ((1+11 : ℤ)%12) := by norm_num
      _ = key 1 := h1
  have bad := hi e
  norm_num at bad

-- Stable identity plus context permits a derived overlay without changing key.
def ordinalOverlay (p h : ℤ) : ℤ := (p-h)%7
def starOverlay (p a : ℤ) : ℤ := (p+a)%12

theorem ordinal_overlay_recover (p h : ℤ) (hp : 0 ≤ p) (hq : p < 7) :
    (ordinalOverlay p h+h)%7 = p := by
  unfold ordinalOverlay
  omega

theorem star_overlay_recover (p a : ℤ) (hp : 0 ≤ p) (hq : p < 12) :
    (starOverlay p a-a)%12 = p := by
  unfold starOverlay
  omega

-- A view's stable key is independent of its arbitrary additional payload.
theorem shared_key_survives {P A B : Type} (p : P) (a : A) (b : B) :
    (p,a).1 = (p,b).1 := by rfl

-- Registered local distances do not depend on the construction origin.
theorem common_distance (p q h k : ℤ) :
    (q-h)-(p-h) = (q-k)-(p-k) := by ring

-- A finite illustration: the same ordinal, different permanent point.
theorem ordinal_collision : ordinalOverlay 2 2 = ordinalOverlay 5 5 := by decide

theorem star_collision : starOverlay 0 0 = starOverlay 5 7 := by decide

-- Equal local work cancels. No assumption that either switching cost is zero.
theorem equal_local_difference (localWork a b : ℤ) :
    (localWork+a)-(localWork+b) = a-b := by ring

-- Cache misses + hits partition recovery opportunities by definition of hits.
theorem recovery_partition (shared direct hits misses : ℕ)
    (h : shared = direct + (hits+misses)) :
    shared - direct = hits+misses := by omega

-- A genuine local advantage can offset transition overhead; no universal win.
theorem break_even_with_local_advantage (localA localB switchA switchB : ℤ)
    (h : localB-localA < switchA-switchB) :
    localB+switchB < localA+switchA := by omega

end MusicalCoordinates.V85
