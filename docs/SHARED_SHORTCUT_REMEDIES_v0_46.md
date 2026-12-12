# v0.46 — Stage III-B: Shared shortcuts, partial remedies and residual costs

## Research question

Stage I investigated ordinal arithmetic, movable identities and spelling selection independently of absolute pitch. Stage II gave both competitors signed coordinates and investigated frame locality, collection changes and information transmission. Stage III-A crossed direct inclusive arithmetic and pinned frame storage under a fixed-anchor workload. Stage III-B now asks whether useful optimizations require either of the original architectural choices.

A partial correction in the v0.45 separable model leaves the other measured excess intact. A useful shortcut is not evidence that an inefficient architectural choice is necessary if the same shortcut is available in an independent-coordinate architecture at equal cost. This is a conditional result, not a claim that all traditional practice is inefficient, or that the historical origins of these methods were attempts to remedy these two problems.

## Exact scope of formal module

`MusicalCoordinates.SharedShortcutRemedies` imports the actual earlier proof modules. Its 22 theorem candidates cover:
- Recovering registered permanent points from home-relative displays and reusing arbitrary permanent knowledge.
- Correctness of absolute and contextual cached coordinates and validity across active/passive collection shifts.
- Physical fret translation and relative invariance under simultaneous anchor shifts, for arbitrary lists of registered string/fret pairs.
- Reusing canonical measurement decoding and grouped signed arithmetic.
- A generic single-entry cache with a complete key; correct hits and misses, a bound on misses, and one miss for a nonempty sequence of identical keys.
- Exact residual costs for correcting just one factor in the v0.45 separable cost model; a shared-cost cancellation and adapter break-even theorem.
- A minimum-of-two implementations bound when the same useful shortcut is actually available. Offline selection is assumed; runtime search is not free.

The Python experiments include a multi-entry cache and concrete surface adapters; these are not certified wholesale by the Lean cache lemma. Lean verification remains pending CI. No claim of general procedure simulation or universal no-synergy follows yet.

## Information contract and experimental controls

1. **Functional views:** 36 cases with 7, 21 or 35 registered continental points, sparse/dense queries, repeated queries and home changes. Each query returns home-relative degree, octave quotient, a Roman-style chord label, a Nashville-style numeric label, movable solfa and permanent geographical knowledge. These are narrowly specified diatonic display conventions, not comprehensive implementations of the named methods. The eager profile materializes labels on each new home and recovers a permanent address for each geographic query. The uncached fixed profile derives each requested functional view; both optimized cached profiles deliberately share the exact same cache adapter keyed by (point, home). We count derivations, cache membership tests, reads, writes and peak stored views separately. The common geography table is not counted in peak view entries. No full memory or CPU estimate is implied.
2. **Physical geometry:** 5 representative open major guitar shapes in standard tuning, shifts 0–11, 3 registered anchors, with and without contextual pitch outputs. The same geometry routine is available on both sides; this tests portability, not differences in pedagogical efficacy or the complete CAGED system. Muted strings remain muted; exact fret and sounding pitch outputs are preserved. Fretting feasibility, fingers/barres and performance technique are not modeled. Contextual conversions occur only when the contract asks for them.
3. **Distance vocabulary and spelling:** use the v0.41 bounded tables. Compare distance-only and spelling-required tasks independently. Both can expose the same compact traditional surface display while storing the semantic pair internally. Native split-field output is another option, not necessarily shorter. Costs exclude parsing/formatting as in v0.41; peak entries are logical table domain rows, not total memory including inverse maps.
4. **Arithmetic:** the actual v0.45 seven movement patterns; direct ordinal, decode-once-per-input normalization, and signed native. Inputs supplied in the corresponding encoding. Decoding is separately counted; the test is not a full I/O benchmark.
5. **Frame cache:** actual v0.43 interpreter/reference with 12 anchors, two registered starts, eight patterns, lengths 6 and 24, and two output contracts. The dual cache is a shared engine; both labels intentionally describe identical implementation. Coordinate adjustments, conversions, anchor updates and peak views are reported, not lumped together. This inherited counter model does not count all dictionary operations, memory bytes or elapsed runtime.

Across these six experiment families (distance-only and spelling-required separately): 1,210 task cases and 4,074 profile comparisons. Some checks explicitly exercise the same implementation twice under different architecture labels to establish availability of the adapter, not independent implementations or independent evidence of superiority. The semantic outputs are checked against reference functions, known voicings, earlier decoded tables or direct sums. Counts are logical task-level actions; no total combining disparate families or claim of cognitive-load reduction.

## Key results

| Family/profile | Selected costs |
|---|---|
| Eager functional view | 11,016 derivations, 3,024 materialized writes, 15,984 lookups, max 35 views |
| Uncached permanent view | 7,992 derivations, 7,992 lookups, no cache writes |
| Shared cached functional view | 1,628 derivations, 1,628 writes, 15,984 lookups, 7,992 membership tests, max 245 views |
| Physical shape template, either architecture | 360 lookups, 3,744 arithmetic actions, 936 conversions (only contextual-output cases), five templates |
| Distance-only canonical traditional/shared surface | 26 lookups, 26 characters |
| Distance-only native canonical | 26 lookups, 23 characters |
| Spelling-required compact/shared surface | 52 lookups, 52 characters |
| Spelling-required native separate fields | 52 lookups, 98 characters |
| Direct ordinal arithmetic | 26 arithmetic actions, 7 decodes, 39 predicate tests |
| Normalized ordinal arithmetic | 13 arithmetic actions, 20 decodes, 0 predicate tests |
| Native signed arithmetic | 13 arithmetic actions, 0 decodes, 0 predicate tests |
| Fixed-star mixed workloads | 11,328 conversions, 3,504 coordinate adjustments |
| Single-view switching | 10,200 conversions, 3,432 coordinate adjustments |
| Dual cache, either architecture | 2,760 conversions, 5,592 coordinate adjustments |

A precomputed view, cache or shared display can eliminate a defined overhead without making every other cost disappear. In particular, the dual cache saves 8,568 conversions relative to the fixed-star profile but adds 2,088 adjustments and one maximum retained view; caching functional labels adds lookup, test and storage overhead. The compact spelling surface is genuinely shorter than our separate-field experiment, and the shared adapter retains it rather than assuming it must be rejected.

## Implication for Stage III

For a concrete procedure that shares the same useful operation and shortcut with a competing procedure, common costs cancel under an additive model. Remaining overhead is exactly the residual measured in the earlier model. But a port may itself require extra costs, and a genuine exclusive benefit may exist. The break-even condition is explicit: adapter overhead must not exceed the old extra cost. The next version must construct and prove a result-preserving procedure translation for a defined instruction language and cost contract, with counterexample tests for assumptions that fail. Do not infer that merely renaming a conventional operation or offering an option proves universal dominance.

No website changes. Earlier theorem files, including v0.44 repair, are not included or overwritten. All 132 Python test methods in v0.36–v0.46 passed locally; earlier suites were not rerun. Lean is not installed locally.
