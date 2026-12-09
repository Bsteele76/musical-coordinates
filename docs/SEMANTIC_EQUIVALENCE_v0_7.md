# Musical Coordinates — Semantic Equivalence v0.7 (proof candidate)

## Central research question

When we compare a short coordinate chord construction with a conventional chord label, **are we preserving the same information?** Shorter text is not necessarily an improvement if it simply omits required context.

This update isolates a **restricted, auditable family**: twelve major-parent collection origins × seven diatonic primary roots × two regular S7 stack sizes = **168 chord cases**. The relative instruction is a root point plus two or three +2-point jumps; the conventional comparator is a sounding root plus a conventional quality interval template. The collection origin is supplied as *shared context*.

No assertion is made about every chord in all music, exact registered voicings, rhythmic placement, performer interpretation, or how quickly people learn.

## Three information tiers

| Tier | Preserved meaning | Does this update establish parity? |
|---|---|---|
| P | Root-ordered **pitch classes** for standard triads and sevenths; octave erased | Yes, finite Python enumeration; new Lean theorem submitted as a candidate |
| S | Declared **collection**, relative **root**, and choice of regular **two- or three-jump** stack | Yes, provided *both systems inherit the same collection header*, on the specified family |
| I | Exactly **which composition instruction** the author selected, when multiple operations sound identical | **No**; this information must be encoded separately if required |
| M | Exact MIDI register, voicing, onset times, dynamics | **No**; chord labels in this comparison do not specify these values |

## 1. Equal pitch content on 168 cases

Let the seven S7 offsets be

`S7 = [0, 2, 4, 5, 7, 9, 11]`.

For origin `k`, root index `r=0..6`, and stack size `j=2` (triad) or `j=3` (seventh), the proposed construction produces the ordered list

`[(k + S7[(r + 2*i) mod 7]) mod 12 for i = 0..j]`.

The independent conventional decoding is

`root_pc = (k + S7[r]) mod 12`, then

`[(root_pc + interval) mod 12 for interval in quality_template(root, j)]`.

The seven standard triad qualities and seven standard seventh qualities are encoded explicitly as root-relative semitone templates, rather than recomputed by the S7 walk.

**Worked examples (C parent):** `62 = La–Do–Mi` produces `[9, 0, 4]` (A–C–E); `53 = Sol–Ti–Re–Fa` produces `[7,11,2,5]` (G–B–D–F).

The Python program verified all 168 equal root-ordered pitch-class sequences. Lean theorem candidates: `standard_chord_pitch_parity` and `encoded_quality_sound_for_standard_cases`. The latter verifies parity after *constructing and decoding* a contextual conventional label, not just computing two functions from the same inputs.

## 2. Full context must accompany the conventional label

For this restricted family, the complete meaning is:

`(collection origin, primary root address, regular stack size)`.

A conventional encoding can represent the same information as:

`(collection origin, absolute sounding root, conventional chord quality)`.

The original parent collection supplies the map from sounding root back to its unique seven-point address; the quality distinguishes triad from seventh within the declared grammar. The resulting encoding is **injective** on the standard 168-case family, so there is a unique reconstruction for every valid encoded source meaning.

In contrast, without the collection origin, `Dm` alone does not tell you whether the source was **Re in the C collection** or **La in the F collection**. Both are the same conventional chord name and sounding triad, but they have different full contextual meanings. The Lean counterexample `unframed_quality_loses_context` states this limitation exactly.

This is **not** a claim that the conventional `Dm` symbol is unclear about its pitches: it identifies D minor perfectly well at the basic chord-quality level. The loss matters only when the task also requires original parent-collection context.

## 3. Sounding notes do not always recover construction intent

In a C-parent S7 landscape, La–Do–Mi is A–C–E. Raising the middle note by one semitone yields A–C♯–E. Transplanting the major-triad shape onto La also yields A–C♯–E.

The **two operations are conceptually distinct** but have the same output pitch classes. Lean theorem candidates `different_constructions_same_pitches` and `sounding_pitches_do_not_reveal_author_intent` formalize the existence of this collision. Neither notation's basic pitch-class projection can recover the selected instruction without extra information.

Experimental shortcuts such as `6+` are **not** declared to be universally ratified syntax by this paper. The theorem speaks about the underlying construction operations, not the legitimacy of any particular abbreviation.

## 4. Fair efficiency comparisons following semantic parity

The established 168-chord length corpus gave these **printed symbol totals** for the declared family:

| Encoding | Aggregate characters |
|---|---:|
| Absolute root + conventional quality | 540 |
| Relative root + conventional quality (defined experimental baseline) | 468 |
| Roman-style baseline (specified implementation) | 444 |
| Absolute root + stack count (defined experimental baseline) | 408 |
| Relative root + stack count (proposed) | 336 |

These earlier totals are **not new findings of v0.7**. The new work establishes the semantic comparison conditions under which those counts can be discussed fairly. It does **not** include all shared headers, exact voicing fields, or arbitrary construction-intent tags in the totals. Conventional Roman or Nashville notation can be transposition-invariant too, and optimized conventional programs can work directly with signed distances.

A follow-on study should publish per-tier costs with explicit header amortization, symbol delimiters, input/output grammar, and cache/setup assumptions. Do not equate operation counts with measured cognitive effort.

## 5. Verification record and boundaries

**Python**: 168/168 root-ordered pitch-class equalities, 168 unique contextual codewords and inverse round-trips, plus two counterexamples were checked locally; all seven new tests passed, and the inherited tests remained green.

**Lean**: the new `SemanticEquivalence.lean` module and root import are **not yet compiled or kernel-verified in this environment**. They are candidate formal theorems until the GitHub Actions **Lean** job on the new commit passes. The previously green mathematical modules are left unchanged.

The experiment's source family, quality templates, and limits are specified in `benchmark/semantic_equivalence.py`. There are no outside scores, Excel workbooks, or third-party music excerpts in this update.

## Next legitimate proof targets

1. A typed syntax/parser proof for the **full user-approved** chord grammar (including nonstandard chromatic additions and ocean roots, once rules are finalized).
2. Exact **register-aware** output, not just pitch classes.
3. Four-arm efficiency costs with equivalent shared headers and chosen intent fields; no arbitrary human-effort weights.
4. Transposition and frame-switching equivalence for the complete parsed language.
5. P5 sand-node movement semantics, once its starting-on-sand rule is ratified.
