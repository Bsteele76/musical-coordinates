import MusicalCoordinates.GenerativeGeometry

/-! Necessity of invariant identities and semantic frame separation, not of
particular labels, storage fields, geometric drawings or cognitive strategies.
The abstract key lemmas allow arbitrary encodings; the finite readouts use the
standard seven-point foreground and twelve pitch classes. -/
namespace MusicalCoordinates.V78

-- A key invariant under home and orientation changes factors through point.
theorem invariant_key_factors {K : Type} (key : ℤ → ℤ → ℤ → K)
    (hh : ∀ p h h' a, key p h a = key p h' a)
    (ha : ∀ p h a a', key p h a = key p h a') :
    ∀ p h a, key p h a = key p 0 0 := by
  intro p h a
  exact (hh p h 0 a).trans (ha p 0 a 0)

-- If the canonical point keys distinguish points, the invariant key is
-- exactly a re-encoding of permanent point identity (on its image).
theorem invariant_key_exact {K : Type} (key : ℤ → ℤ → ℤ → K)
    (hh : ∀ p h h' a, key p h a = key p h' a)
    (ha : ∀ p h a a', key p h a = key p h a')
    (hi : Function.Injective (fun p => key p 0 0))
    (p q h k a b : ℤ) : key p h a = key q k b ↔ p = q := by
  rw [invariant_key_factors key hh ha p h a,
      invariant_key_factors key hh ha q k b]
  constructor
  · intro he
    exact hi he
  · intro he
    rw [he]

-- Generic information lower bound: a decoder cannot separate a collision.
theorem readout_separates {S E R : Type} (encode : S → E) (readout : S → R)
    (decode : E → R) (ok : ∀ s, decode (encode s) = readout s)
    (x y : S) (he : encode x = encode y) : readout x = readout y := by
  rw [← ok x, ← ok y, he]

theorem collision_blocks_readout {S E R : Type} (encode : S → E)
    (readout : S → R) (x y : S) (he : encode x = encode y)
    (hr : readout x ≠ readout y) :
    ¬ ∃ decode : E → R, ∀ s, decode (encode s) = readout s := by
  rintro ⟨decode, ok⟩
  exact hr (readout_separates encode readout decode ok x y he)

-- Conversely a fully recoverable state cannot be compressed by identifying
-- different states. This does not require a specific product storage layout.
theorem complete_encoding_injective {S E : Type} (encode : S → E)
    (decode : E → S) (ok : ∀ s, decode (encode s) = s) :
    Function.Injective encode := by
  intro x y h
  exact readout_separates encode id decode ok x y h

-- Independently recoverable readouts give a coordinate reconstruction.
theorem product_readout {S E P H A : Type} (encode : S → E)
    (p : S → P) (h : S → H) (a : S → A)
    (dp : E → P) (dh : E → H) (da : E → A)
    (hp : ∀ s, dp (encode s) = p s)
    (hh : ∀ s, dh (encode s) = h s)
    (ha : ∀ s, da (encode s) = a s) (s : S) :
    (dp (encode s), dh (encode s), da (encode s)) = (p s, h s, a s) := by
  rw [hp, hh, ha]

-- Direct distance composition forces a difference of potentials; a choice
-- of origin and calibration is needed to identify the numerical unit.
theorem additive_distance_potential (d : ℤ → ℤ → ℤ)
    (hc : ∀ p q r, d p q + d q r = d p r) (p q : ℤ) :
    d p q = d 0 q - d 0 p := by
  have h := hc 0 p q
  omega

theorem calibrated_distance_unique (d : ℤ → ℤ → ℤ)
    (hc : ∀ p q r, d p q + d q r = d p r)
    (ho : ∀ p, d 0 p = p) (p q : ℤ) : d p q = q-p := by
  rw [additive_distance_potential d hc p q, ho q, ho p]

theorem inclusive_positive_not_additive : (1+1 : ℤ)+(1+1) ≠ (2+1) := by decide

-- A traditional inclusive label can encode a displacement exactly; it is
-- the direct composition law, not spelling, which makes the distinction.
def positiveLabel (d : ℤ) : ℤ := d+1

theorem positive_label_decode (d : ℤ) : positiveLabel d-1 = d := by
  unfold positiveLabel
  ring

theorem positive_label_composition (d e : ℤ) :
    positiveLabel (d+e) = positiveLabel d+positiveLabel e-1 := by
  unfold positiveLabel
  ring

-- State of a diatonic point: index p, modal home h, chromatic anchor a.
-- The offset function is arbitrary for these algebraic results.
def unordinal (n h : ℤ) : ℤ := (n-1+h)%7
def starClass (offset : ℤ → ℤ) (p a : ℤ) : ℤ := (a+offset p)%12
def unanchor (offset : ℤ → ℤ) (p s : ℤ) : ℤ := (s-offset p)%12

theorem degree_decode (p h : ℤ) (hp : 0 ≤ p) (hp' : p < 7) :
    unordinal (V77.degree p h) h = p := by
  unfold unordinal V77.degree
  omega

theorem anchor_decode (offset : ℤ → ℤ) (p a : ℤ)
    (ha : 0 ≤ a) (ha' : a < 12) :
    unanchor offset p (starClass offset p a) = a := by
  unfold unanchor starClass
  omega

-- A raw pair (ordinal, absolute pitch) does not determine the point, even
-- though each label may appear precise within a known context.
def rawPair (offset : ℤ → ℤ) (p h a : ℤ) : ℤ × ℤ :=
  (V77.degree p h, starClass offset p a)

theorem raw_pair_collision (offset : ℤ → ℤ) (p q : ℤ) :
    rawPair offset p p (-offset p) = rawPair offset q q (-offset q) := by
  simp [rawPair, V77.degree, starClass]

theorem raw_pair_no_point_decoder (offset : ℤ → ℤ) :
    ¬ ∃ f : (ℤ × ℤ) → ℤ, ∀ p h a, f (rawPair offset p h a) = p := by
  rintro ⟨f, hf⟩
  have h0 := hf 0 0 (-offset 0)
  have h1 := hf 1 1 (-offset 1)
  rw [← raw_pair_collision offset 0 1] at h1
  omega

-- Full conventional-style fields (degree, star, home) are sufficient.
-- They do not have to store the anchor separately: it can be decoded.
theorem full_ordinal_star_decode (offset : ℤ → ℤ) (p h a : ℤ)
    (hp : 0 ≤ p) (hp' : p < 7) (ha : 0 ≤ a) (ha' : a < 12) :
    (unordinal (V77.degree p h) h,
     unanchor offset (unordinal (V77.degree p h) h) (starClass offset p a)) = (p,a) := by
  rw [degree_decode p h hp hp', anchor_decode offset p a ha ha']

-- Both mixed encodings are also lossless. In particular (point,star)
-- can support direct local identity without an explicit anchor field.
theorem ordinal_anchor_decode (p h a : ℤ) (hp : 0 ≤ p) (hp' : p < 7) :
    (unordinal (V77.degree p h) h, a) = (p,a) := by
  rw [degree_decode p h hp hp']

theorem point_star_decode (offset : ℤ → ℤ) (p a : ℤ)
    (ha : 0 ≤ a) (ha' : a < 12) :
    (p, unanchor offset p (starClass offset p a)) = (p,a) := by
  rw [anchor_decode offset p a ha ha']

-- On a fixed home, ordinal labels are recoverable; on a fixed anchor,
-- star labels can be decoded to chromatic relative offsets.
theorem fixed_home_recovery (p q h : ℤ) (hp : 0 ≤ p) (hp' : p < 7)
    (hq : 0 ≤ q) (hq' : q < 7) (he : V77.degree p h = V77.degree q h) : p = q := by
  calc
    p = unordinal (V77.degree p h) h := (degree_decode p h hp hp').symm
    _ = unordinal (V77.degree q h) h := by rw [he]
    _ = q := degree_decode q h hq hq'

theorem fixed_anchor_recovery (a p : ℤ) : V77.planet a (V77.star a p) = p := by
  unfold V77.planet V77.star
  ring

-- Independent semantic updates commute even if an implementation stores
-- their effects through different fields.
def changeHome (s : ℤ × ℤ × ℤ) (h : ℤ) : ℤ × ℤ × ℤ := (s.1,h,s.2.2)
def changeAnchor (s : ℤ × ℤ × ℤ) (a : ℤ) : ℤ × ℤ × ℤ := (s.1,s.2.1,a)

theorem context_updates_commute (s : ℤ × ℤ × ℤ) (h a : ℤ) :
    changeHome (changeAnchor s a) h = changeAnchor (changeHome s h) a := by rfl

theorem context_updates_preserve_point (s : ℤ × ℤ × ℤ) (h a : ℤ) :
    (changeAnchor (changeHome s h) a).1 = s.1 := by rfl

theorem fixed_frame_distance_ignores_anchor (a b p q : ℤ) :
    V77.star a q - V77.star a p = V77.star b q - V77.star b p := by
  simp only [V77.local_distance]

-- Lossless codecs can transport a semantic update. Therefore no universal
-- computational disadvantage follows from spelling or storage layout alone.
theorem transport_update {S E : Type} (encode : S → E) (decode : E → S)
    (ok : ∀ s, decode (encode s) = s) (update : S → S) (s : S) :
    decode (encode (update (decode (encode s)))) = update s := by
  simp only [ok]

-- A concrete collision inside the finite standard-domain bounds: only
-- offsets at Do and Re are used (0 and 2).
theorem bounded_raw_pair_collision :
    rawPair (fun p : ℤ => 2*p) 0 0 0 = rawPair (fun p : ℤ => 2*p) 1 1 10 := by decide

end MusicalCoordinates.V78
