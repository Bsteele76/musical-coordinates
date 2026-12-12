# Source-level theorem inventory — v0.49

Generated from the recovered release archives, including the final v0.34 and v0.44 repairs. Line numbers refer to those source snapshots. The GitHub workflow statuses for v0.39–v0.48 are documented by the supplied screenshots, not a new Lean compilation. This index lists explicit theorem/lemma declarations, not imported theorems or generated recursors.

**Core (v0.39–48): 198 declarations. Recovered total (15 modules): 251. Root imports: 47; unrecovered source: 32.**

## Module map

| Version | Module | Declarations | Direct imports |
|---|---|---:|---|
| 0.33 | `FullInformationEquivalence` | 8 | `ExtendedChordConstruction`, `Mathlib` |
| 0.34 | `CanonicalChordModifications` | 12 | `FullInformationEquivalence`, `Mathlib` |
| 0.36 | `MinimumChordEncoding` | 10 | `CanonicalChordModifications`, `Mathlib` |
| 0.37 | `ChromaticRegisteredConstruction` | 16 | `MinimumChordEncoding`, `Mathlib` |
| 0.38 | `RuleComplexity` | 7 | `ChromaticRegisteredConstruction`, `Mathlib` |
| 0.39 | `SinglePlaneDistanceAlgebra` | 22 | `Mathlib` |
| 0.40 | `PermanentPointIdentity` | 26 | `Mathlib` |
| 0.41 | `MeasurementSelection` | 19 | `Mathlib` |
| 0.42 | `ReferenceFrameLocality` | 22 | `Mathlib` |
| 0.43 | `CollectionTransitions` | 24 | `ReferenceFrameLocality` |
| 0.44 | `ContextTransmission` | 19 | `CollectionTransitions` |
| 0.45 | `ArchitectureInteraction` | 19 | `SinglePlaneDistanceAlgebra`, `CollectionTransitions`, `ContextTransmission` |
| 0.46 | `SharedShortcutRemedies` | 22 | `ArchitectureInteraction`, `PermanentPointIdentity`, `MeasurementSelection` |
| 0.47 | `ArchitecturalDominance` | 13 | `SharedShortcutRemedies` |
| 0.48 | `AdversarialAudit` | 12 | `ArchitecturalDominance` |

## Root modules not audited at source level

These are retained in the root import graph; their exact sources were not recovered in the available archives, so no theorem counts or statements are asserted for them.

`PointsAndDistances`, `PentatonicRotation`, `Addresses`, `ReferenceFrames`, `EfficiencyCosts`, `ChordCensus`, `SemanticEquivalence`, `ExpressiveCompleteness`, `ConstructionPerspectives`, `EqualInformationCosts`, `GeneralChordConstruction`, `CompactConstruction`, `PassageFrames`, `IndependentFrames`, `RealPassageReductions`, `RegisteredEvents`, `PermanentAddressReuse`, `VoiceRelativeReuse`, `LongFormBenchmarks`, `PublishedPolyphony`, `IndependentScores`, `AddressWorkloads`, `ChordGrammar`, `LegacyCodeReview`, `LegacySurfaceGrammar`, `SemanticRuleBridge`, `PerspectiveCompleteness`, `PerspectiveParity`, `DualTransformations`, `PassagePerspective`, `ModalRangeAndDefaults`, `ExtendedChordConstruction`

## Exact declaration headers

### 0.33 — FullInformationEquivalence

Source: `MusicalCoordinates/FullInformationEquivalence.lean`. Archive: `Musical_Coordinates_v0_33_Full_Information_Equivalence_GitHub_Update(1).zip`.

- Line 51: `MusicalCoordinates.V33.pitch_projection_ignores_construction`
  ```lean
  theorem pitch_projection_ignores_construction (c : FullChord) (instruction : V31.ConstructionInstruction) : pitchClasses (withConstruction c instruction) = pitchClasses c
  ```
- Line 56: `MusicalCoordinates.V33.registered_projection_ignores_construction`
  ```lean
  theorem registered_projection_ignores_construction (c : FullChord) (instruction : V31.ConstructionInstruction) : registeredNotes (withConstruction c instruction) = registeredNotes c
  ```
- Line 61: `MusicalCoordinates.V33.source_instruction_preserved`
  ```lean
  theorem source_instruction_preserved (c : FullChord) (instruction : V31.ConstructionInstruction) : (withConstruction c instruction).frame.declaredConstruction = instruction
  ```
- Line 68: `MusicalCoordinates.V33.identical_voices_can_have_distinct_sources`
  ```lean
  theorem identical_voices_can_have_distinct_sources (c : FullChord) (a b : V31.ConstructionInstruction) (h : a ≠ b) : (withConstruction c a).emitted = (withConstruction c b).emitted ∧ withConstruction c a ≠ withConstruction c b
  ```
- Line 100: `MusicalCoordinates.V33.coordinate_full_round_trip`
  ```lean
  theorem coordinate_full_round_trip (x : CoordinateEnvelope) : toCoordinate (toAnnotated x) = x
  ```
- Line 104: `MusicalCoordinates.V33.annotated_full_round_trip`
  ```lean
  theorem annotated_full_round_trip (x : AnnotatedAbsoluteEnvelope) : toAnnotated (toCoordinate x) = x
  ```
- Line 110: `MusicalCoordinates.V33.full_record_retains_omissions`
  ```lean
  theorem full_record_retains_omissions (x : CoordinateEnvelope) : (toCoordinate (toAnnotated x)).content.omittedIndices = x.content.omittedIndices
  ```
- Line 115: `MusicalCoordinates.V33.full_record_retains_voices`
  ```lean
  theorem full_record_retains_voices (x : CoordinateEnvelope) : (toCoordinate (toAnnotated x)).content.emitted = x.content.emitted
  ```

### 0.34 — CanonicalChordModifications

Source: `MusicalCoordinates/CanonicalChordModifications.lean`. Archive: `Musical_Coordinates_v0_36_Clockwise_Proof_Repair_04.zip`.

- Line 46: `MusicalCoordinates.V34.clockwise_agrees_with_v31`
  ```lean
  theorem clockwise_agrees_with_v31 (root : Point) (jumps : Nat) : directedStack root .clockwise jumps = regularStack root jumps
  ```
- Line 51: `MusicalCoordinates.V34.counterclockwise_location`
  ```lean
  theorem counterclockwise_location (root d : Point) : atDistance root .counterclockwise d = root - d
  ```
- Line 56: `MusicalCoordinates.V34.clockwise_then_counterclockwise`
  ```lean
  theorem clockwise_then_counterclockwise (root d : Point) : atDistance (atDistance root .clockwise d) .counterclockwise d = root
  ```
- Line 83: `MusicalCoordinates.V34.sol_omitted_fifth_equals_short_plus_six`
  ```lean
  theorem sol_omitted_fifth_equals_short_plus_six : removePoint (directedStack (4 : Point) .clockwise 3) (atDistance (4 : Point) .clockwise (4 : Point)) = directedStack (4 : Point) .clockwise 1 ++ [atDistance (4 : Point) .clockwise (6 : Point)]
  ```
- Line 90: `MusicalCoordinates.V34.sol_reverse_omission_equals_short_plus_six`
  ```lean
  theorem sol_reverse_omission_equals_short_plus_six : removePoint (directedStack (4 : Point) .counterclockwise 3) (atDistance (4 : Point) .counterclockwise (4 : Point)) = directedStack (4 : Point) .counterclockwise 1 ++ [atDistance (4 : Point) .counterclockwise (6 : Point)]
  ```
- Line 101: `MusicalCoordinates.V34.sounding_transposes`
  ```lean
  theorem sounding_transposes (collection delta : ZMod 12) (points : List Point) : soundPoints (collection + delta) points = (soundPoints collection points).map (fun pitch => pitch + delta)
  ```
- Line 114: `MusicalCoordinates.V34.octave_replacement_keeps_address`
  ```lean
  theorem octave_replacement_keeps_address (voice : RelativeVoice) (octaves : Int) : (raiseOctave voice octaves).distance = voice.distance
  ```
- Line 123: `MusicalCoordinates.V34.replacement_preserves_voice_count`
  ```lean
  theorem replacement_preserves_voice_count (voices : List RelativeVoice) (d : Fin 7) (octaves : Int) : (replaceOctave voices d octaves).length = voices.length
  ```
- Line 131: `MusicalCoordinates.V34.doubling_adds_one_voice`
  ```lean
  theorem doubling_adds_one_voice (voices : List RelativeVoice) (voice : RelativeVoice) : (duplicate voices voice).length = voices.length + 1
  ```
- Line 157: `MusicalCoordinates.V34.default_and_explicit_stack_are_distinct`
  ```lean
  theorem default_and_explicit_stack_are_distinct : BaseForm.defaultTriad ≠ BaseForm.jumpCount 2
  ```
- Line 165: `MusicalCoordinates.V34.changing_edits_keeps_root`
  ```lean
  theorem changing_edits_keeps_root (c : Construction) (edits : List Edit) : (withEdits c edits).root = c.root
  ```
- Line 169: `MusicalCoordinates.V34.changing_edits_keeps_direction`
  ```lean
  theorem changing_edits_keeps_direction (c : Construction) (edits : List Edit) : (withEdits c edits).direction = c.direction
  ```

### 0.36 — MinimumChordEncoding

Source: `MusicalCoordinates/MinimumChordEncoding.lean`. Archive: `Musical_Coordinates_v0_36_Minimum_Cost_Encoding_GitHub_Update.zip`.

- Line 26: `MusicalCoordinates.V36.bitCost_triangle`
  ```lean
  theorem bitCost_triangle (a b c : Bool) : bitCost a c ≤ bitCost a b + bitCost b c
  ```
- Line 37: `MusicalCoordinates.V36.distance_triangle`
  ```lean
  theorem distance_triangle (a b c : Mask) : distance a c ≤ distance a b + distance b c
  ```
- Line 54: `MusicalCoordinates.V36.single_edit_bound`
  ```lean
  theorem single_edit_bound (s : Mask) (e : Edit) : distance s (applyEdit s e) ≤ editCost e
  ```
- Line 74: `MusicalCoordinates.V36.any_path_lower_bound`
  ```lean
  theorem any_path_lower_bound (s : Mask) (es : List Edit) : distance s (run s es) ≤ pathCost es
  ```
- Line 83: `MusicalCoordinates.V36.run_append`
  ```lean
  theorem run_append (s : Mask) (a b : List Edit) : run s (a ++ b) = run (run s a) b
  ```
- Line 89: `MusicalCoordinates.V36.pathCost_append`
  ```lean
  theorem pathCost_append (a b : List Edit) : pathCost (a ++ b) = pathCost a + pathCost b
  ```
- Line 98: `MusicalCoordinates.V36.witness_on`
  ```lean
  theorem witness_on (selected : Finset (Fin 7)) (s t : Mask) : ∃ es : List Edit, pathCost es = ∑ p ∈ selected, bitCost (s p) (t p) ∧ ∀ p : Fin 7, run s es p = if p ∈ selected then t p else s p
  ```
- Line 134: `MusicalCoordinates.V36.exact_edit_cost`
  ```lean
  theorem exact_edit_cost (s t : Mask) : ∃ es : List Edit, run s es = t ∧ pathCost es = distance s t
  ```
- Line 143: `MusicalCoordinates.V36.minimum_completion`
  ```lean
  theorem minimum_completion (prefixCost : Nat) (s t : Mask) : (∃ es : List Edit, run s es = t ∧ prefixCost + pathCost es = prefixCost + distance s t) ∧ (∀ es : List Edit, run s es = t → prefixCost + distance s t ≤ prefixCost + pathCost es)
  ```
- Line 159: `MusicalCoordinates.V36.expandable_prefix_certificate`
  ```lean
  theorem expandable_prefix_certificate {B : Type} (baseMask : B → Mask) (baseCost : B → Nat) (target : Mask) (winner : B) (hmin : ∀ b : B, baseCost winner + distance (baseMask winner) target ≤ baseCost b + distance (baseMask b) target) : ∃ chosen : List Edit, run (baseMask winner) chosen = target ∧ ∀ (b : B) (other : List Edit), run (baseMask b) other = target → baseCost winner + pathCost chosen ≤ baseCost b + pathCost other
  ```

### 0.37 — ChromaticRegisteredConstruction

Source: `MusicalCoordinates/ChromaticRegisteredConstruction.lean`. Archive: `Musical_Coordinates_v0_37_Chromatic_Registered_GitHub_Update.zip`.

- Line 27: `MusicalCoordinates.V37.lift_next_cycle`
  ```lean
  theorem lift_next_cycle (n : Int) : lift (n + 7) = lift n + 12
  ```
- Line 34: `MusicalCoordinates.V37.lift_previous_cycle`
  ```lean
  theorem lift_previous_cycle (n : Int) : lift (n - 7) = lift n - 12
  ```
- Line 46: `MusicalCoordinates.V37.clockwise_compound`
  ```lean
  theorem clockwise_compound (anchor root d : Int) : naturalPitch anchor root .clockwise (d + 7) = naturalPitch anchor root .clockwise d + 12
  ```
- Line 53: `MusicalCoordinates.V37.counterclockwise_compound`
  ```lean
  theorem counterclockwise_compound (anchor root d : Int) : naturalPitch anchor root .counterclockwise (d + 7) = naturalPitch anchor root .counterclockwise d - 12
  ```
- Line 73: `MusicalCoordinates.V37.shift_retains_address`
  ```lean
  theorem shift_retains_address (v : Voice) (c q : Int) : (shift v c q).distance = v.distance
  ```
- Line 76: `MusicalCoordinates.V37.shift_sound`
  ```lean
  theorem shift_sound (anchor root : Int) (dir : V34.Direction) (v : Voice) (c q : Int) : sound anchor root dir (shift v c q) = sound anchor root dir v + c + 12 * q
  ```
- Line 81: `MusicalCoordinates.V37.octave_keeps_pitch_class`
  ```lean
  theorem octave_keeps_pitch_class (anchor root : Int) (dir : V34.Direction) (v : Voice) (q : Int) : sound anchor root dir (shift v 0 q) % 12 = sound anchor root dir v % 12
  ```
- Line 86: `MusicalCoordinates.V37.octave_changes_registered_pitch`
  ```lean
  theorem octave_changes_registered_pitch (anchor root : Int) (dir : V34.Direction) (v : Voice) (q : Int) (hq : q ≠ 0) : sound anchor root dir (shift v 0 q) ≠ sound anchor root dir v
  ```
- Line 92: `MusicalCoordinates.V37.transpose_sound`
  ```lean
  theorem transpose_sound (anchor root delta : Int) (dir : V34.Direction) (v : Voice) : sound (anchor + delta) root dir v = sound anchor root dir v + delta
  ```
- Line 103: `MusicalCoordinates.V37.replacement_length`
  ```lean
  theorem replacement_length (voices : List Voice) (n : Nat) (v : Voice) : (replaceAt voices n v).length = voices.length
  ```
- Line 114: `MusicalCoordinates.V37.duplication_length`
  ```lean
  theorem duplication_length (voices : List Voice) (v : Voice) : (duplicate voices v).length = voices.length + 1
  ```
- Line 118: `MusicalCoordinates.V37.duplication_retains_prefix`
  ```lean
  theorem duplication_retains_prefix (voices : List Voice) (v : Voice) : duplicate voices v = voices ++ [v]
  ```
- Line 140: `MusicalCoordinates.V37.local_lower`
  ```lean
  theorem local_lower (a b : Nat) (second : Bool) : min a b ≤ chooseCost a b second
  ```
- Line 145: `MusicalCoordinates.V37.local_attains`
  ```lean
  theorem local_attains (a b : Nat) : chooseCost a b (if a ≤ b then false else true) = min a b
  ```
- Line 152: `MusicalCoordinates.V37.separable_lower`
  ```lean
  theorem separable_lower {I : Type} (addresses : Finset I) (a b : I → Nat) (choice : I → Bool) : (∑ i ∈ addresses, min (a i) (b i)) ≤ ∑ i ∈ addresses, chooseCost (a i) (b i) (choice i)
  ```
- Line 158: `MusicalCoordinates.V37.separable_attained`
  ```lean
  theorem separable_attained {I : Type} (addresses : Finset I) (a b : I → Nat) : ∃ choice : I → Bool, (∑ i ∈ addresses, chooseCost (a i) (b i) (choice i)) = ∑ i ∈ addresses, min (a i) (b i)
  ```

### 0.38 — RuleComplexity

Source: `MusicalCoordinates/RuleComplexity.lean`. Archive: `Musical_Coordinates_v0_38_Rule_Complexity_GitHub_Update.zip`.

- Line 31: `MusicalCoordinates.V38.triads_derived`
  ```lean
  theorem triads_derived (r : Fin 7) : signature r 2 = triadTemplate r
  ```
- Line 34: `MusicalCoordinates.V38.sevenths_derived`
  ```lean
  theorem sevenths_derived (r : Fin 7) : signature r 3 = seventhTemplate r
  ```
- Line 41: `MusicalCoordinates.V38.interval_independent_of_anchor`
  ```lean
  theorem interval_independent_of_anchor (a b : Int) (r : Fin 7) (k : Nat) : registeredPitch a r k - registeredPitch a r 0 = registeredPitch b r k - registeredPitch b r 0
  ```
- Line 52: `MusicalCoordinates.V38.fixed_home_invariant`
  ```lean
  theorem fixed_home_invariant (r h h' : Fin 7) : fixedDegree r h = fixedDegree r h'
  ```
- Line 55: `MusicalCoordinates.V38.home_degree_recovers_root`
  ```lean
  theorem home_degree_recovers_root (r h : Fin 7) : (homeDegree r h + h.val) % 7 = r.val
  ```
- Line 62: `MusicalCoordinates.V38.home_degree_changes`
  ```lean
  theorem home_degree_changes (r h h' : Fin 7) (hne : h ≠ h') : homeDegree r h ≠ homeDegree r h'
  ```
- Line 76: `MusicalCoordinates.V38.nonzero_rotation_changes_root`
  ```lean
  theorem nonzero_rotation_changes_root (p delta : Fin 12) (hd : delta.val ≠ 0) : absoluteRoot p delta ≠ absoluteRoot p 0
  ```

### 0.39 — SinglePlaneDistanceAlgebra

Source: `MusicalCoordinates/SinglePlaneDistanceAlgebra.lean`. Archive: `Musical_Coordinates_v0_39_Single_Plane_Distance_GitHub_Update.zip`.

- Line 23: `MusicalCoordinates.V39.decode_encode`
  ```lean
  theorem decode_encode (d : Int) : decodeOrdinal (encodeOrdinal d) = d
  ```
- Line 27: `MusicalCoordinates.V39.encode_valid`
  ```lean
  theorem encode_valid (d : Int) : validOrdinal (encodeOrdinal d)
  ```
- Line 31: `MusicalCoordinates.V39.encode_decode`
  ```lean
  theorem encode_decode (o : Int) (h : validOrdinal o) : encodeOrdinal (decodeOrdinal o) = o
  ```
- Line 37: `MusicalCoordinates.V39.ordinal_injective`
  ```lean
  theorem ordinal_injective : Function.Injective encodeOrdinal
  ```
- Line 46: `MusicalCoordinates.V39.compose_correct`
  ```lean
  theorem compose_correct (a b : Int) : composeOrdinal (encodeOrdinal a) (encodeOrdinal b) = encodeOrdinal (a + b)
  ```
- Line 52: `MusicalCoordinates.V39.raw_sum_ne`
  ```lean
  theorem raw_sum_ne (a b : Int) : encodeOrdinal a + encodeOrdinal b ≠ encodeOrdinal (a + b)
  ```
- Line 59: `MusicalCoordinates.V39.unit_correction_suffices`
  ```lean
  theorem unit_correction_suffices (a b : Int) : encodeOrdinal (a + b) = encodeOrdinal a + encodeOrdinal b + 1 ∨ encodeOrdinal (a + b) = encodeOrdinal a + encodeOrdinal b - 1
  ```
- Line 65: `MusicalCoordinates.V39.compose_associative`
  ```lean
  theorem compose_associative (a b c : Int) : composeOrdinal (composeOrdinal a b) c = composeOrdinal a (composeOrdinal b c)
  ```
- Line 69: `MusicalCoordinates.V39.ordinal_identity`
  ```lean
  theorem ordinal_identity (a : Int) (ha : validOrdinal a) : composeOrdinal a 1 = a
  ```
- Line 74: `MusicalCoordinates.V39.ordinal_cancellation`
  ```lean
  theorem ordinal_cancellation (d : Int) : composeOrdinal (encodeOrdinal d) (encodeOrdinal (-d)) = 1
  ```
- Line 87: `MusicalCoordinates.V39.direct_compose_correct`
  ```lean
  theorem direct_compose_correct (a b : Int) : directCompose (encodeOrdinal a) (encodeOrdinal b) = encodeOrdinal (a + b)
  ```
- Line 93: `MusicalCoordinates.V39.direct_matches_compose`
  ```lean
  theorem direct_matches_compose (a b : Int) (ha : validOrdinal a) (hb : validOrdinal b) : directCompose a b = composeOrdinal a b
  ```
- Line 109: `MusicalCoordinates.V39.run_equivalence`
  ```lean
  theorem run_equivalence (s : Int) (ds : List Int) : ordinalRun (encodeOrdinal s) (ds.map encodeOrdinal) = encodeOrdinal (signedRun s ds)
  ```
- Line 118: `MusicalCoordinates.V39.signed_run_sum`
  ```lean
  theorem signed_run_sum (s : Int) (ds : List Int) : signedRun s ds = s + ds.sum
  ```
- Line 130: `MusicalCoordinates.V39.direct_run_equivalence`
  ```lean
  theorem direct_run_equivalence (s : Int) (ds : List Int) : directRun (encodeOrdinal s) (ds.map encodeOrdinal) = encodeOrdinal (signedRun s ds)
  ```
- Line 142: `MusicalCoordinates.V39.continental_cycle`
  ```lean
  theorem continental_cycle (p : Int) : (p + 7) % 7 = p % 7
  ```
- Line 144: `MusicalCoordinates.V39.chromatic_cycle`
  ```lean
  theorem chromatic_cycle (p : Int) : (p + 12) % 12 = p % 12
  ```
- Line 146: `MusicalCoordinates.V39.continental_register`
  ```lean
  theorem continental_register (p : Int) : (p + 7) / 7 = p / 7 + 1
  ```
- Line 148: `MusicalCoordinates.V39.chromatic_register`
  ```lean
  theorem chromatic_register (p : Int) : (p - 12) / 12 = p / 12 - 1
  ```
- Line 160: `MusicalCoordinates.V39.direct_merge_overhead`
  ```lean
  theorem direct_merge_overhead (n : Nat) : directOrdinalMergeCost n = signedMergeCost n + n
  ```
- Line 163: `MusicalCoordinates.V39.direct_merge_strict`
  ```lean
  theorem direct_merge_strict (n : Nat) (h : 0 < n) : signedMergeCost n < directOrdinalMergeCost n
  ```
- Line 171: `MusicalCoordinates.V39.normalize_once_equivalent`
  ```lean
  theorem normalize_once_equivalent (s : Int) (ds : List Int) : ordinalRun (encodeOrdinal s) (ds.map encodeOrdinal) = encodeOrdinal (s + ds.sum)
  ```

### 0.40 — PermanentPointIdentity

Source: `MusicalCoordinates/PermanentPointIdentity.lean`. Archive: `Musical_Coordinates_v0_40_Permanent_Point_Identity_GitHub_Update.zip`.

- Line 23: `MusicalCoordinates.V40.permanent_invariant`
  ```lean
  theorem permanent_invariant (p h k : Int) : permanent p h = permanent p k
  ```
- Line 25: `MusicalCoordinates.V40.relative_roundtrip`
  ```lean
  theorem relative_roundtrip (p h : Int) : recover (relative p h) h = p
  ```
- Line 29: `MusicalCoordinates.V40.recover_roundtrip`
  ```lean
  theorem recover_roundtrip (r h : Int) : relative (recover r h) h = r
  ```
- Line 33: `MusicalCoordinates.V40.rehome_correct`
  ```lean
  theorem rehome_correct (p h k : Int) : rehome (relative p h) h k = relative p k
  ```
- Line 37: `MusicalCoordinates.V40.rehome_composes`
  ```lean
  theorem rehome_composes (r h k l : Int) : rehome (rehome r h k) k l = rehome r h l
  ```
- Line 41: `MusicalCoordinates.V40.relative_changes`
  ```lean
  theorem relative_changes (p h k : Int) (hne : h ≠ k) : relative p h ≠ relative p k
  ```
- Line 61: `MusicalCoordinates.V40.continental_registered_roundtrip`
  ```lean
  theorem continental_registered_roundtrip (p h : Int) : fromContinental (registeredContinental p h) h = p
  ```
- Line 66: `MusicalCoordinates.V40.chromatic_registered_roundtrip`
  ```lean
  theorem chromatic_registered_roundtrip (p h : Int) : fromChromatic (registeredChromatic p h) h = p
  ```
- Line 71: `MusicalCoordinates.V40.continental_degree_changes`
  ```lean
  theorem continental_degree_changes (p h k : Int) (hh : 0 ≤ h ∧ h < 7) (hk : 0 ≤ k ∧ k < 7) (hne : h ≠ k) : continentalDegree p h ≠ continentalDegree p k
  ```
- Line 77: `MusicalCoordinates.V40.chromatic_degree_changes`
  ```lean
  theorem chromatic_degree_changes (p h k : Int) (hh : 0 ≤ h ∧ h < 12) (hk : 0 ≤ k ∧ k < 12) (hne : h ≠ k) : chromaticDegree p h ≠ chromaticDegree p k
  ```
- Line 83: `MusicalCoordinates.V40.continental_register_cycle`
  ```lean
  theorem continental_register_cycle (p h : Int) : registeredContinental (p + 7) h = ((registeredContinental p h).1, (registeredContinental p h).2 + 1)
  ```
- Line 94: `MusicalCoordinates.V40.chromatic_register_cycle`
  ```lean
  theorem chromatic_register_cycle (p h : Int) : registeredChromatic (p + 12) h = ((registeredChromatic p h).1, (registeredChromatic p h).2 + 1)
  ```
- Line 111: `MusicalCoordinates.V40.homeLocation_bounds`
  ```lean
  theorem homeLocation_bounds (h : Fin 7) : 0 ≤ homeLocation h ∧ homeLocation h < 12
  ```
- Line 114: `MusicalCoordinates.V40.homeLocation_injective`
  ```lean
  theorem homeLocation_injective : Function.Injective homeLocation
  ```
- Line 118: `MusicalCoordinates.V40.all_chromatic_home_changes`
  ```lean
  theorem all_chromatic_home_changes (p : Int) (h k : Fin 7) (hne : h ≠ k) : chromaticDegree p (homeLocation h) ≠ chromaticDegree p (homeLocation k)
  ```
- Line 130: `MusicalCoordinates.V40.fixed_labels_unchanged`
  ```lean
  theorem fixed_labels_unchanged (h k : Int) (ps : List Int) : changedLabels permanent h k ps = 0
  ```
- Line 136: `MusicalCoordinates.V40.all_relative_labels_changed`
  ```lean
  theorem all_relative_labels_changed (h k : Int) (hne : h ≠ k) (ps : List Int) : changedLabels relative h k ps = ps.length
  ```
- Line 142: `MusicalCoordinates.V40.all_continental_labels_changed`
  ```lean
  theorem all_continental_labels_changed (h k : Int) (hh : 0 ≤ h ∧ h < 7) (hk : 0 ≤ k ∧ k < 7) (hne : h ≠ k) (ps : List Int) : changedLabels continentalDegree h k ps = ps.length
  ```
- Line 149: `MusicalCoordinates.V40.all_chromatic_labels_changed`
  ```lean
  theorem all_chromatic_labels_changed (h k : Fin 7) (hne : h ≠ k) (ps : List Int) : changedLabels chromaticDegree (homeLocation h) (homeLocation k) ps = ps.length
  ```
- Line 161: `MusicalCoordinates.V40.view_preserves_knowledge`
  ```lean
  theorem view_preserves_knowledge {α : Type} (knowledge : Int → α) (p h : Int) : modalView knowledge h (relative p h) = knowledge p
  ```
- Line 165: `MusicalCoordinates.V40.view_rehome_preserves_knowledge`
  ```lean
  theorem view_rehome_preserves_knowledge {α : Type} (knowledge : Int → α) (p h k : Int) : modalView knowledge k (rehome (relative p h) h k) = knowledge p
  ```
- Line 175: `MusicalCoordinates.V40.seven_continental_maps`
  ```lean
  theorem seven_continental_maps : materializedMapEntries 7 7 = 49
  ```
- Line 177: `MusicalCoordinates.V40.seven_chromatic_maps`
  ```lean
  theorem seven_chromatic_maps : materializedMapEntries 7 12 = 84
  ```
- Line 190: `MusicalCoordinates.V40.fixed_trace_zero`
  ```lean
  theorem fixed_trace_zero (ps : List Int) (h : Int) (hs : List Int) : countOverTransitions permanent ps h hs = 0
  ```
- Line 196: `MusicalCoordinates.V40.same_home_zero`
  ```lean
  theorem same_home_zero (f : Int → Int → Int) (h : Int) (ps : List Int) : changedLabels f h h ps = 0
  ```
- Line 202: `MusicalCoordinates.V40.relative_trace_exact`
  ```lean
  theorem relative_trace_exact (ps : List Int) (h : Int) (hs : List Int) : countOverTransitions relative ps h hs = ps.length * distinctTransitions h hs
  ```

### 0.41 — MeasurementSelection

Source: `MusicalCoordinates/MeasurementSelection.lean`. Archive: `Musical_Coordinates_v0_41_Measurement_Selection_GitHub_Update.zip`.

- Line 50: `MusicalCoordinates.V41.decode_encode`
  ```lean
  theorem decode_encode (d : Fin 12) : decode (encode d) = d
  ```
- Line 53: `MusicalCoordinates.V41.encode_decode`
  ```lean
  theorem encode_decode (m : Measure) : encode (decode m) = m
  ```
- Line 56: `MusicalCoordinates.V41.canonical_unique`
  ```lean
  theorem canonical_unique : Function.Injective decode
  ```
- Line 61: `MusicalCoordinates.V41.canonical_complete`
  ```lean
  theorem canonical_complete (d : Fin 12) : ∃ m : Measure, decode m = d
  ```
- Line 72: `MusicalCoordinates.V41.magnitude_roundtrip`
  ```lean
  theorem magnitude_roundtrip (d : Int) : magnitudeValue (magnitudeCode d) = d
  ```
- Line 87: `MusicalCoordinates.V41.registered_roundtrip`
  ```lean
  theorem registered_roundtrip (d : Int) : decodeRegistered (encodeRegistered d) = d
  ```
- Line 91: `MusicalCoordinates.V41.registered_injective`
  ```lean
  theorem registered_injective : Function.Injective encodeRegistered
  ```
- Line 96: `MusicalCoordinates.V41.octave_extension`
  ```lean
  theorem octave_extension (d : Int) : magnitudeCode (d + 12) = ((magnitudeCode d).1 + 1, (magnitudeCode d).2)
  ```
- Line 147: `MusicalCoordinates.V41.bounded_vocabulary_count`
  ```lean
  theorem bounded_vocabulary_count : vocabulary.length = 26
  ```
- Line 151: `MusicalCoordinates.V41.bounded_alias_census`
  ```lean
  theorem bounded_alias_census : ([0,1,2,3,4,5,6,7,8,9,10,11,12] : List Int).map (fun d => (aliases d).length) = List.replicate 13 2
  ```
- Line 157: `MusicalCoordinates.V41.spelling_collision`
  ```lean
  theorem spelling_collision : (⟨2, .major⟩ : Spelling) ≠ ⟨3, .diminished⟩ ∧ sounding ⟨2, .major⟩ = some 4 ∧ sounding ⟨3, .diminished⟩ = some 4
  ```
- Line 161: `MusicalCoordinates.V41.tritone_collision`
  ```lean
  theorem tritone_collision : (⟨3, .augmented⟩ : Spelling) ≠ ⟨4, .diminished⟩ ∧ sounding ⟨3, .augmented⟩ = some 6 ∧ sounding ⟨4, .diminished⟩ = some 6
  ```
- Line 167: `MusicalCoordinates.V41.no_sound_only_spelling_decoder`
  ```lean
  theorem no_sound_only_spelling_decoder (f : Int → Spelling) : ¬ (f 4 = ⟨2, .major⟩ ∧ f 4 = ⟨3, .diminished⟩)
  ```
- Line 174: `MusicalCoordinates.V41.span_and_sound_determine_quality`
  ```lean
  theorem span_and_sound_determine_quality (s : Fin 8) (a b : Quality) (d : Int) (ha : sounding ⟨s,a⟩ = some d) (hb : sounding ⟨s,b⟩ = some d) : a = b
  ```
- Line 209: `MusicalCoordinates.V41.finite_selector_correct`
  ```lean
  theorem finite_selector_correct : vocabulary.all selectionValid = true
  ```
- Line 211: `MusicalCoordinates.V41.finite_selection_test_count`
  ```lean
  theorem finite_selection_test_count : (vocabulary.map selectionTests).sum = 85
  ```
- Line 218: `MusicalCoordinates.V41.no_extra_cost_when_canonical`
  ```lean
  theorem no_extra_cost_when_canonical (n : Nat) : traceCost n 0 = n
  ```
- Line 219: `MusicalCoordinates.V41.explicit_selection_cost`
  ```lean
  theorem explicit_selection_cost (n extra : Nat) : n ≤ traceCost n extra
  ```
- Line 223: `MusicalCoordinates.V41.strict_trace_overhead`
  ```lean
  theorem strict_trace_overhead (n extra : Nat) (h : 0 < extra) : n < traceCost n extra
  ```

### 0.42 — ReferenceFrameLocality

Source: `MusicalCoordinates/ReferenceFrameLocality.lean`. Archive: `Musical_Coordinates_v0_42_Reference_Frame_Locality_GitHub_Update.zip`.

- Line 16: `MusicalCoordinates.V42.planet_roundtrip`
  ```lean
  theorem planet_roundtrip (a p : Int) : toPlanet a (toStar a p) = p
  ```
- Line 20: `MusicalCoordinates.V42.star_roundtrip`
  ```lean
  theorem star_roundtrip (a s : Int) : toStar a (toPlanet a s) = s
  ```
- Line 24: `MusicalCoordinates.V42.star_injective`
  ```lean
  theorem star_injective (a : Int) : Function.Injective (toStar a)
  ```
- Line 29: `MusicalCoordinates.V42.planet_injective`
  ```lean
  theorem planet_injective (a : Int) : Function.Injective (toPlanet a)
  ```
- Line 34: `MusicalCoordinates.V42.signed_distance_preserved`
  ```lean
  theorem signed_distance_preserved (a p q : Int) : toStar a q - toStar a p = q - p
  ```
- Line 39: `MusicalCoordinates.V42.registered_octave`
  ```lean
  theorem registered_octave (a p : Int) : toStar a (p + 12) = toStar a p + 12
  ```
- Line 44: `MusicalCoordinates.V42.pitch_class_rotation`
  ```lean
  theorem pitch_class_rotation (a p : Int) : toStar a p % 12 = (a % 12 + p % 12) % 12
  ```
- Line 53: `MusicalCoordinates.V42.reframe_preserves_star`
  ```lean
  theorem reframe_preserves_star (a b p : Int) : toStar b (reframe a b p) = toStar a p
  ```
- Line 58: `MusicalCoordinates.V42.transpose_changes_star`
  ```lean
  theorem transpose_changes_star (a b p : Int) : toStar b p - toStar a p = b - a
  ```
- Line 63: `MusicalCoordinates.V42.reframe_composes`
  ```lean
  theorem reframe_composes (a b c p : Int) : reframe b c (reframe a b p) = reframe a c p
  ```
- Line 78: `MusicalCoordinates.V42.coupled_equals_retained`
  ```lean
  theorem coupled_equals_retained (a : Int) (fs : List (Int → Int)) (s : Int) : runCoupled a fs s = toStar a (runLocal fs (toPlanet a s))
  ```
- Line 87: `MusicalCoordinates.V42.reverse_locality`
  ```lean
  theorem reverse_locality (a : Int) (fs : List (Int → Int)) (p : Int) : runCoupled (-a) fs p = toPlanet a (runLocal fs (toStar a p))
  ```
- Line 99: `MusicalCoordinates.V42.direct_translation`
  ```lean
  theorem direct_translation (a s d : Int) : toStar a (toPlanet a s + d) = s + d
  ```
- Line 108: `MusicalCoordinates.V42.retained_cost_le`
  ```lean
  theorem retained_cost_le (n : Nat) : retainedCost n ≤ coupledCost n
  ```
- Line 112: `MusicalCoordinates.V42.retained_cost_strict`
  ```lean
  theorem retained_cost_strict (n : Nat) (h : 1 < n) : retainedCost n < coupledCost n
  ```
- Line 117: `MusicalCoordinates.V42.retained_savings`
  ```lean
  theorem retained_savings (n : Nat) : coupledCost n - retainedCost n = 2 * (n - 1)
  ```
- Line 124: `MusicalCoordinates.V42.block_savings`
  ```lean
  theorem block_savings (N K : Nat) (h : K ≤ N) : 2 * K + 2 * (N - K) = 2 * N
  ```
- Line 131: `MusicalCoordinates.V42.all_outputs_cost_le`
  ```lean
  theorem all_outputs_cost_le (n : Nat) : allOutputsCost n ≤ coupledCost n
  ```
- Line 135: `MusicalCoordinates.V42.all_outputs_savings`
  ```lean
  theorem all_outputs_savings (n : Nat) : coupledCost n - allOutputsCost n = n - 1
  ```
- Line 153: `MusicalCoordinates.V42.intermediate_outputs_preserved`
  ```lean
  theorem intermediate_outputs_preserved (a : Int) (fs : List (Int → Int)) (s : Int) : coupledOutputs a fs s = retainedOutputs a fs (toPlanet a s)
  ```
- Line 167: `MusicalCoordinates.V42.counted_coupled_result`
  ```lean
  theorem counted_coupled_result (a : Int) (fs : List (Int → Int)) (s : Int) : (countedCoupled a fs s).1 = runCoupled a fs s
  ```
- Line 173: `MusicalCoordinates.V42.counted_coupled_cost`
  ```lean
  theorem counted_coupled_cost (a : Int) (fs : List (Int → Int)) (s : Int) : (countedCoupled a fs s).2 = 2 * fs.length
  ```

### 0.43 — CollectionTransitions

Source: `MusicalCoordinates/CollectionTransitions.lean`. Archive: `Musical_Coordinates_v0_43_Collection_Transitions_GitHub_Update.zip`.

- Line 28: `MusicalCoordinates.V43.planet_from_star`
  ```lean
  theorem planet_from_star (s : State) : planet s = star s - s.anchor
  ```
- Line 32: `MusicalCoordinates.V43.star_from_planet`
  ```lean
  theorem star_from_planet (s : State) : star s = s.anchor + planet s
  ```
- Line 41: `MusicalCoordinates.V43.inFrame_star`
  ```lean
  theorem inFrame_star (s : State) (f : Frame) : star (inFrame s f) = star s
  ```
- Line 48: `MusicalCoordinates.V43.inFrame_planet`
  ```lean
  theorem inFrame_planet (s : State) (f : Frame) : planet (inFrame s f) = planet s
  ```
- Line 55: `MusicalCoordinates.V43.inFrame_anchor`
  ```lean
  theorem inFrame_anchor (s : State) (f : Frame) : (inFrame s f).anchor = s.anchor
  ```
- Line 73: `MusicalCoordinates.V43.transpose_anchor`
  ```lean
  theorem transpose_anchor (s : State) (d : Int) : (transpose s d).anchor = s.anchor + d
  ```
- Line 77: `MusicalCoordinates.V43.reframe_anchor`
  ```lean
  theorem reframe_anchor (s : State) (d : Int) : (reframe s d).anchor = s.anchor + d
  ```
- Line 81: `MusicalCoordinates.V43.transpose_star`
  ```lean
  theorem transpose_star (s : State) (d : Int) : star (transpose s d) = star s + d
  ```
- Line 85: `MusicalCoordinates.V43.transpose_planet`
  ```lean
  theorem transpose_planet (s : State) (d : Int) : planet (transpose s d) = planet s
  ```
- Line 89: `MusicalCoordinates.V43.reframe_star`
  ```lean
  theorem reframe_star (s : State) (d : Int) : star (reframe s d) = star s
  ```
- Line 93: `MusicalCoordinates.V43.reframe_planet`
  ```lean
  theorem reframe_planet (s : State) (d : Int) : planet (reframe s d) = planet s - d
  ```
- Line 97: `MusicalCoordinates.V43.chromatic_anchor`
  ```lean
  theorem chromatic_anchor (s : State) (d : Int) : (chromatic s d).anchor = s.anchor
  ```
- Line 100: `MusicalCoordinates.V43.chromatic_star`
  ```lean
  theorem chromatic_star (s : State) (d : Int) : star (chromatic s d) = star s + d
  ```
- Line 104: `MusicalCoordinates.V43.chromatic_planet`
  ```lean
  theorem chromatic_planet (s : State) (d : Int) : planet (chromatic s d) = planet s + d
  ```
- Line 132: `MusicalCoordinates.V43.step_correct`
  ```lean
  theorem step_correct (s : State) (op : Op) : meaning (step s op) = idealStep (meaning s) op
  ```
- Line 152: `MusicalCoordinates.V43.run_correct`
  ```lean
  theorem run_correct (ops : List Op) (s : State) : meaning (run ops s) = idealRun ops (meaning s)
  ```
- Line 162: `MusicalCoordinates.V43.observe_correct`
  ```lean
  theorem observe_correct (s : State) : observe s = idealObserve (meaning s)
  ```
- Line 173: `MusicalCoordinates.V43.trace_correct`
  ```lean
  theorem trace_correct (ops : List Op) (s : State) : trace ops s = idealTrace ops (meaning s)
  ```
- Line 182: `MusicalCoordinates.V43.mismatch_self`
  ```lean
  theorem mismatch_self (f : Frame) : mismatch f f = 0
  ```
- Line 183: `MusicalCoordinates.V43.mismatch_symm`
  ```lean
  theorem mismatch_symm (a b : Frame) : mismatch a b = mismatch b a
  ```
- Line 186: `MusicalCoordinates.V43.mismatch_triangle`
  ```lean
  theorem mismatch_triangle (a b c : Frame) : mismatch a c ≤ mismatch a b + mismatch b c
  ```
- Line 200: `MusicalCoordinates.V43.retained_bound`
  ```lean
  theorem retained_bound (home current : Frame) (fs : List Frame) : retainedVisits home current fs ≤ mismatch current home + pinnedVisits home fs
  ```
- Line 211: `MusicalCoordinates.V43.retained_le_pinned`
  ```lean
  theorem retained_le_pinned (home : Frame) (fs : List Frame) : retainedVisits home home fs ≤ pinnedVisits home fs
  ```
- Line 217: `MusicalCoordinates.V43.strict_example`
  ```lean
  theorem strict_example : retainedVisits .star .star [.planet, .planet] < pinnedVisits .star [.planet, .planet]
  ```

### 0.44 — ContextTransmission

Source: `MusicalCoordinates/ContextTransmission.lean`. Archive: `Musical_Coordinates_v0_44_Lean_Proof_Repair_01.zip`.

- Line 28: `MusicalCoordinates.V44.notes_star_roundtrip`
  ```lean
  theorem notes_star_roundtrip (a : Int) (xs : List Int) : (xs.map (fun p => p - a)).map (fun p => a + p) = xs
  ```
- Line 37: `MusicalCoordinates.V44.notes_planet_roundtrip`
  ```lean
  theorem notes_planet_roundtrip (a : Int) (xs : List Int) : (xs.map (fun p => a + p)).map (fun p => p - a) = xs
  ```
- Line 46: `MusicalCoordinates.V44.events_star_roundtrip`
  ```lean
  theorem events_star_roundtrip (a : Int) (xs : List (List Int)) : (xs.map (fun ev => ev.map (fun p => p - a))).map (fun ev => ev.map (fun p => a + p)) = xs
  ```
- Line 57: `MusicalCoordinates.V44.events_planet_roundtrip`
  ```lean
  theorem events_planet_roundtrip (a : Int) (xs : List (List Int)) : (xs.map (fun ev => ev.map (fun p => a + p))).map (fun ev => ev.map (fun p => p - a)) = xs
  ```
- Line 68: `MusicalCoordinates.V44.star_roundtrip`
  ```lean
  theorem star_roundtrip (s : Section) : toStar (toPlanet s) = s
  ```
- Line 76: `MusicalCoordinates.V44.planet_roundtrip`
  ```lean
  theorem planet_roundtrip (s : PlanetSection) : toPlanet (toStar s) = s
  ```
- Line 84: `MusicalCoordinates.V44.planet_encoding_injective`
  ```lean
  theorem planet_encoding_injective : Function.Injective toPlanet
  ```
- Line 92: `MusicalCoordinates.V44.passage_roundtrip`
  ```lean
  theorem passage_roundtrip (xs : List Section) : decodePassage (encodePassage xs) = xs
  ```
- Line 107: `MusicalCoordinates.V44.collection_collision`
  ```lean
  theorem collection_collision : forgetContext [emC] = forgetContext [emG]
  ```
- Line 109: `MusicalCoordinates.V44.distinct_collections`
  ```lean
  theorem distinct_collections : [emC] ≠ [emG]
  ```
- Line 111: `MusicalCoordinates.V44.home_collision`
  ```lean
  theorem home_collision : forgetContext [emC] = forgetContext [⟨60, some 5, [[64,67,71]]⟩]
  ```
- Line 114: `MusicalCoordinates.V44.home_distinct`
  ```lean
  theorem home_distinct : emC ≠ ⟨60, some 5, [[64,67,71]]⟩
  ```
- Line 116: `MusicalCoordinates.V44.change_schedule_collision`
  ```lean
  theorem change_schedule_collision : forgetContext [emC,emG,emD] = forgetContext [emC,emC,emC]
  ```
- Line 119: `MusicalCoordinates.V44.change_schedule_distinct`
  ```lean
  theorem change_schedule_distinct : [emC,emG,emD] ≠ [emC,emC,emC]
  ```
- Line 121: `MusicalCoordinates.V44.no_pitch_only_decoder`
  ```lean
  theorem no_pitch_only_decoder : ¬ ∃ decode : List (List (List Int)) → List Section, ∀ xs, decode (forgetContext xs) = xs
  ```
- Line 132: `MusicalCoordinates.V44.metadata_must_distinguish`
  ```lean
  theorem metadata_must_distinguish {α : Type} (metadata : List Section → α) (decode : List (List (List Int)) × α → List Section) (correct : ∀ xs, decode (forgetContext xs, metadata xs) = xs) (x y : List Section) (same : forgetContext x = forgetContext y) (different : x ≠ y) : metadata x ≠ metadata y
  ```
- Line 145: `MusicalCoordinates.V44.displacement_preserved`
  ```lean
  theorem displacement_preserved (a x y : Int) : (y-a)-(x-a) = y-x
  ```
- Line 152: `MusicalCoordinates.V44.repeated_query_bound`
  ```lean
  theorem repeated_query_bound (voices extraRounds : Nat) : retainedConversions voices ≤ repeatedConversions voices (extraRounds + 1)
  ```
- Line 158: `MusicalCoordinates.V44.repeated_query_strict`
  ```lean
  theorem repeated_query_strict (voices extraRounds : Nat) (h : 0 < voices) : retainedConversions voices < repeatedConversions voices (extraRounds + 1 + 1)
  ```

### 0.45 — ArchitectureInteraction

Source: `MusicalCoordinates/ArchitectureInteraction.lean`. Archive: `Musical_Coordinates_v0_45_Architecture_Interaction_GitHub_Update.zip`.

- Line 17: `MusicalCoordinates.V45.group_equivalence`
  ```lean
  theorem group_equivalence (first : Int) (rest : List Int) : ordinalGroup first rest = signedGroup first rest
  ```
- Line 34: `MusicalCoordinates.V45.group_op_equivalence`
  ```lean
  theorem group_op_equivalence (g : Group) : groupOp true g = groupOp false g
  ```
- Line 37: `MusicalCoordinates.V45.compiled_equivalence`
  ```lean
  theorem compiled_equivalence (gs : List Group) : gs.map (groupOp true) = gs.map (groupOp false)
  ```
- Line 47: `MusicalCoordinates.V45.in_frame_meaning`
  ```lean
  theorem in_frame_meaning (s : V43.State) (f : V43.Frame) : V43.meaning (V43.inFrame s f) = V43.meaning s
  ```
- Line 51: `MusicalCoordinates.V45.pinned_step_correct`
  ```lean
  theorem pinned_step_correct (home : V43.Frame) (s : V43.State) (op : V43.Op) : V43.meaning (pinnedStep home s op) = V43.idealStep (V43.meaning s) op
  ```
- Line 59: `MusicalCoordinates.V45.pinned_run_correct`
  ```lean
  theorem pinned_run_correct (home : V43.Frame) (ops : List V43.Op) (s : V43.State) : V43.meaning (pinnedRun home ops s) = V43.idealRun ops (V43.meaning s)
  ```
- Line 69: `MusicalCoordinates.V45.pinned_trace_correct`
  ```lean
  theorem pinned_trace_correct (home : V43.Frame) (ops : List V43.Op) (s : V43.State) : pinnedTrace home ops s = V43.idealTrace ops (V43.meaning s)
  ```
- Line 80: `MusicalCoordinates.V45.four_results`
  ```lean
  theorem four_results (ordinal coupled : Bool) (home : V43.Frame) (gs : List Group) (s : V43.State) : V43.meaning (runProfile ordinal coupled home gs s) = V43.idealRun (gs.map (groupOp false)) (V43.meaning s)
  ```
- Line 90: `MusicalCoordinates.V45.four_traces`
  ```lean
  theorem four_traces (ordinal coupled : Bool) (home : V43.Frame) (gs : List Group) (s : V43.State) : traceProfile ordinal coupled home gs s = V43.idealTrace (gs.map (groupOp false)) (V43.meaning s)
  ```
- Line 101: `MusicalCoordinates.V45.signed_no_more`
  ```lean
  theorem signed_no_more (coupled : Bool) (b o : Nat) (h : V43.Frame) (fs : List V43.Frame) (w : Nat) : cost false coupled b o h fs w ≤ cost true coupled b o h fs w
  ```
- Line 105: `MusicalCoordinates.V45.retained_no_more`
  ```lean
  theorem retained_no_more (ordinal : Bool) (b o : Nat) (h : V43.Frame) (fs : List V43.Frame) (w : Nat) : cost ordinal false b o h fs w ≤ cost ordinal true b o h fs w
  ```
- Line 111: `MusicalCoordinates.V45.zero_interaction`
  ```lean
  theorem zero_interaction (b o : Nat) (h : V43.Frame) (fs : List V43.Frame) (w : Nat) : cost true true b o h fs w + cost false false b o h fs w = cost false true b o h fs w + cost true false b o h fs w
  ```
- Line 116: `MusicalCoordinates.V45.corrected_dominates_model`
  ```lean
  theorem corrected_dominates_model (ordinal coupled : Bool) (b o : Nat) (h : V43.Frame) (fs : List V43.Frame) (w : Nat) : cost false false b o h fs w ≤ cost ordinal coupled b o h fs w
  ```
- Line 126: `MusicalCoordinates.V45.strict_ordinal`
  ```lean
  theorem strict_ordinal (b o : Nat) (ho : 0 < o) (h : V43.Frame) (fs : List V43.Frame) (w : Nat) : cost false false b o h fs w < cost true true b o h fs w
  ```
- Line 134: `MusicalCoordinates.V45.credit_threshold`
  ```lean
  theorem credit_threshold (d o c credit : Int) : d ≤ d + o + c - credit ↔ credit ≤ o + c
  ```
- Line 138: `MusicalCoordinates.V45.isolated_not_enough`
  ```lean
  theorem isolated_not_enough : ∃ a b c d : Nat, d < b ∧ d < c ∧ a < d
  ```
- Line 154: `MusicalCoordinates.V45.measured_zero_interaction`
  ```lean
  theorem measured_zero_interaction (home : V43.Frame) (gs : List Group) (m c d l f : Nat) : measuredCost true true home gs m c d l f + measuredCost false false home gs m c d l f = measuredCost false true home gs m c d l f + measuredCost true false home gs m c d l f
  ```
- Line 161: `MusicalCoordinates.V45.measured_dominance`
  ```lean
  theorem measured_dominance (ordinal coupled : Bool) (home : V43.Frame) (gs : List Group) (m c d l f : Nat) : measuredCost false false home gs m c d l f ≤ measuredCost ordinal coupled home gs m c d l f
  ```
- Line 169: `MusicalCoordinates.V45.shared_translation`
  ```lean
  theorem shared_translation (a s first : Int) (rest : List Int) : a + (s - a + ordinalGroup first rest) = s + signedGroup first rest
  ```

### 0.46 — SharedShortcutRemedies

Source: `MusicalCoordinates/SharedShortcutRemedies.lean`. Archive: `Musical_Coordinates_v0_46_Shared_Shortcut_Remedies_GitHub_Update.zip`.

- Line 15: `MusicalCoordinates.V46.functional_view_recovers`
  ```lean
  theorem functional_view_recovers (p h : Int) : V40.fromContinental (functionalView p h) h = p
  ```
- Line 20: `MusicalCoordinates.V46.functional_lookup`
  ```lean
  theorem functional_lookup {α : Type} (knowledge : Int → α) (p h : Int) : knowledge (V40.fromContinental (functionalView p h) h) = knowledge p
  ```
- Line 25: `MusicalCoordinates.V46.cached_star`
  ```lean
  theorem cached_star (s : V43.State) : s.anchor + V43.planet s = V43.star s
  ```
- Line 28: `MusicalCoordinates.V46.cached_planet`
  ```lean
  theorem cached_planet (s : V43.State) : V43.star s - s.anchor = V43.planet s
  ```
- Line 31: `MusicalCoordinates.V46.active_cache_valid`
  ```lean
  theorem active_cache_valid (s : V43.State) (d : Int) : V43.planet (V43.transpose s d) = V43.planet s
  ```
- Line 34: `MusicalCoordinates.V46.passive_cache_valid`
  ```lean
  theorem passive_cache_valid (s : V43.State) (d : Int) : V43.star (V43.reframe s d) = V43.star s
  ```
- Line 45: `MusicalCoordinates.V46.shape_translation`
  ```lean
  theorem shape_translation (d : Int) (strings : List (Int × Int)) : shapePitches (moveShape d strings) = (shapePitches strings).map (fun p => p + d)
  ```
- Line 55: `MusicalCoordinates.V46.shape_relative_translation`
  ```lean
  theorem shape_relative_translation (a d : Int) (ps : List Int) : (ps.map (fun p => p + d)).map (fun p => p - (a + d)) = ps.map (fun p => p - a)
  ```
- Line 65: `MusicalCoordinates.V46.measurement_view_roundtrip`
  ```lean
  theorem measurement_view_roundtrip (d : Fin 12) : V41.decode (V41.encode d) = d
  ```
- Line 68: `MusicalCoordinates.V46.shared_signed_group`
  ```lean
  theorem shared_signed_group (first : Int) (rest : List Int) : V45.ordinalGroup first rest = V45.signedGroup first rest
  ```
- Line 77: `MusicalCoordinates.V46.memo_read_correct`
  ```lean
  theorem memo_read_correct {K V : Type} [DecidableEq K] (f : K → V) (old key : K) (value : V) (valid : value = f old) : memoRead f old key value = f key
  ```
- Line 91: `MusicalCoordinates.V46.misses_le_queries`
  ```lean
  theorem misses_le_queries {K : Type} [DecidableEq K] (last : Option K) (ks : List K) : misses last ks ≤ ks.length
  ```
- Line 100: `MusicalCoordinates.V46.stable_key_hits`
  ```lean
  theorem stable_key_hits {K : Type} [DecidableEq K] (key : K) (n : Nat) : misses (some key) (List.replicate n key) = 0
  ```
- Line 106: `MusicalCoordinates.V46.stable_key_one_miss`
  ```lean
  theorem stable_key_one_miss {K : Type} [DecidableEq K] (key : K) (n : Nat) : misses none (key :: List.replicate n key) = 1
  ```
- Line 112: `MusicalCoordinates.V46.shared_cost_cancels`
  ```lean
  theorem shared_cost_cancels (base shortcut residual : Nat) : base + shortcut ≤ base + shortcut + residual
  ```
- Line 115: `MusicalCoordinates.V46.residual_strict`
  ```lean
  theorem residual_strict (base shortcut residual : Nat) (h : 0 < residual) : base + shortcut < base + shortcut + residual
  ```
- Line 119: `MusicalCoordinates.V46.ordinal_residual_exact`
  ```lean
  theorem ordinal_residual_exact (b o : Nat) (h : V43.Frame) (fs : List V43.Frame) (w : Nat) : V45.cost true false b o h fs w = V45.cost false false b o h fs w + o
  ```
- Line 125: `MusicalCoordinates.V46.frame_residual_exact`
  ```lean
  theorem frame_residual_exact (b o : Nat) (h : V43.Frame) (fs : List V43.Frame) (w : Nat) : V45.cost false true b o h fs w = V45.cost false false b o h fs w + (w * V43.pinnedVisits h fs - w * V43.retainedVisits h h fs)
  ```
- Line 133: `MusicalCoordinates.V46.adapter_break_even`
  ```lean
  theorem adapter_break_even (base oldExtra adapterExtra : Nat) : base + adapterExtra ≤ base + oldExtra ↔ adapterExtra ≤ oldExtra
  ```
- Line 141: `MusicalCoordinates.V46.optional_direct`
  ```lean
  theorem optional_direct (direct shared : Nat) : bestAvailable direct shared ≤ direct
  ```
- Line 144: `MusicalCoordinates.V46.optional_shared`
  ```lean
  theorem optional_shared (direct shared : Nat) : bestAvailable direct shared ≤ shared
  ```
- Line 147: `MusicalCoordinates.V46.shared_port_dominates`
  ```lean
  theorem shared_port_dominates (direct shared old : Nat) (h : shared ≤ old) : bestAvailable direct shared ≤ old
  ```

### 0.47 — ArchitecturalDominance

Source: `MusicalCoordinates/ArchitecturalDominance.lean`. Archive: `Musical_Coordinates_v0_47_Architectural_Dominance_GitHub_Update.zip`.

- Line 40: `MusicalCoordinates.V47.compile_one_eq`
  ```lean
  theorem compile_one_eq (i : Instruction) : compileOne true i = compileOne false i
  ```
- Line 51: `MusicalCoordinates.V47.compile_eq`
  ```lean
  theorem compile_eq (es : List Event) : compile true es = compile false es
  ```
- Line 65: `MusicalCoordinates.V47.visit_meaning`
  ```lean
  theorem visit_meaning (home : V43.Frame) (pinned : Bool) (s : V43.State) (v : Visit) : V43.meaning (visitStep home pinned s v) = V43.idealStep (V43.meaning s) v.op
  ```
- Line 84: `MusicalCoordinates.V47.trace_correct`
  ```lean
  theorem trace_correct (home : V43.Frame) (pinned : Bool) (vs : List (Visit × List Int)) (s : V43.State) : trace home pinned vs s = idealTrace vs (V43.meaning s)
  ```
- Line 98: `MusicalCoordinates.V47.run_correct`
  ```lean
  theorem run_correct (home : V43.Frame) (pinned : Bool) (vs : List (Visit × List Int)) (s : V43.State) : V43.meaning (run home pinned vs s) = idealRun vs (V43.meaning s)
  ```
- Line 105: `MusicalCoordinates.V47.translation_trace`
  ```lean
  theorem translation_trace (es : List Event) (home : V43.Frame) (s : V43.State) : trace home false (compile false es) s = trace home true (compile true es) s
  ```
- Line 109: `MusicalCoordinates.V47.translation_final`
  ```lean
  theorem translation_final (es : List Event) (home : V43.Frame) (s : V43.State) : V43.meaning (run home false (compile false es) s) = V43.meaning (run home true (compile true es) s)
  ```
- Line 116: `MusicalCoordinates.V47.step_frame`
  ```lean
  theorem step_frame (s : V43.State) (i : Instruction) (ordinal : Bool) : (V43.step (V43.inFrame s (compileOne ordinal i).frame) (compileOne ordinal i).op).frame = (compileOne ordinal i).frame
  ```
- Line 165: `MusicalCoordinates.V47.all_profiles_dominated`
  ```lean
  theorem all_profiles_dominated (w : Weights) (home : V43.Frame) (ordinal pinned : Bool) (es : List Event) : cost w home false false es ≤ cost w home ordinal pinned es
  ```
- Line 170: `MusicalCoordinates.V47.strict_if_ordinal`
  ```lean
  theorem strict_if_ordinal (w : Weights) (home : V43.Frame) (es : List Event) (h : 0 < ordinalExtra w es) : cost w home false false es < cost w home true true es
  ```
- Line 177: `MusicalCoordinates.V47.adapter_bound`
  ```lean
  theorem adapter_bound (old new adapter : Nat) (h : new ≤ old) : new + adapter ≤ old ↔ adapter ≤ old - new
  ```
- Line 187: `MusicalCoordinates.V47.strict_witness`
  ```lean
  theorem strict_witness : cost unitWeights .star false false witness < cost unitWeights .star true true witness
  ```
- Line 192: `MusicalCoordinates.V47.architectural_dominance`
  ```lean
  theorem architectural_dominance (es : List Event) (home : V43.Frame) (s : V43.State) (w : Weights) (_start : s.frame = home) : trace home false (compile false es) s = trace home true (compile true es) s ∧ V43.meaning (run home false (compile false es) s) = V43.meaning (run home true (compile true es) s) ∧ cost w home false false es ≤ cost w home true true es
  ```

### 0.48 — AdversarialAudit

Source: `MusicalCoordinates/AdversarialAudit.lean`. Archive: `Musical_Coordinates_v0_48_Revised_Intrinsic_Efficiency_GitHub_Update.zip`.

- Line 11: `MusicalCoordinates.V48.ordinal_bias`
  ```lean
  theorem ordinal_bias (d : Int) : V39.encodeOrdinal d = d + bias d
  ```
- Line 16: `MusicalCoordinates.V48.fused_sum`
  ```lean
  theorem fused_sum (ds : List Int) : (ds.map V39.encodeOrdinal).sum = ds.sum + (ds.map bias).sum
  ```
- Line 24: `MusicalCoordinates.V48.fused_decode`
  ```lean
  theorem fused_decode (ds : List Int) : (ds.map V39.encodeOrdinal).sum - (ds.map bias).sum = ds.sum
  ```
- Line 30: `MusicalCoordinates.V48.nonnegative_bias`
  ```lean
  theorem nonnegative_bias (ds : List Int) (h : ∀ d ∈ ds, 0 ≤ d) : (ds.map bias).sum = (ds.length : Int)
  ```
- Line 44: `MusicalCoordinates.V48.star_fusion`
  ```lean
  theorem star_fusion (a s d : Int) : a + (s - a + d) = s + d
  ```
- Line 46: `MusicalCoordinates.V48.planet_fusion`
  ```lean
  theorem planet_fusion (a p d : Int) : a + p + d - a = p + d
  ```
- Line 49: `MusicalCoordinates.V48.combined_fusion`
  ```lean
  theorem combined_fusion (a s : Int) (ds : List Int) : a + (s - a + ((ds.map V39.encodeOrdinal).sum - (ds.map bias).sum)) = s + ds.sum
  ```
- Line 60: `MusicalCoordinates.V48.fused_beats_unfused`
  ```lean
  theorem fused_beats_unfused : V47.cost V47.unitWeights .star true true fused < V47.cost V47.unitWeights .star false false unfused
  ```
- Line 63: `MusicalCoordinates.V48.shared_fusion_ties`
  ```lean
  theorem shared_fusion_ties : V47.cost V47.unitWeights .star true true fused = V47.cost V47.unitWeights .star false false fused
  ```
- Line 67: `MusicalCoordinates.V48.adapter_reverses_tie`
  ```lean
  theorem adapter_reverses_tie (base fee : Nat) (h : 0 < fee) : base < base + fee
  ```
- Line 70: `MusicalCoordinates.V48.budget_exact`
  ```lean
  theorem budget_exact (old new fee : Nat) (h : new ≤ old) : new + fee ≤ old ↔ fee ≤ old - new
  ```
- Line 75: `MusicalCoordinates.V48.shared_choice`
  ```lean
  theorem shared_choice (a d a' d' : Nat) (h : d ≤ a) (h' : d' ≤ a') : min d d' ≤ min a a'
  ```

