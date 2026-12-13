# v0.72 — Exact conversion, ambiguity and assisted interoperability

Base: verified v0.71, commit 5acea15 (user-supplied GitHub screenshot). This additive release extends Phase III without changing earlier mathematical definitions or published papers. It does not invoke or benchmark a language model. All assisted-interpretation accuracy and economic parameters are hypothetical; the deterministic heuristic is deliberately simple, not a claim about contemporary AI accuracy.

## Contracts and actual conversion

Reuse `benchmark/representative_workloads_v0_65.py` and its documented five published pitch reductions and three constructed exercises. Transpose each to twelve registered anchors 60–71, retaining its declared home offset, event durations, ordered registered pitch groups, root-index annotations, timing-unit string and contextual prose. The records are reductions, not full scores. The four JSON views are absolute registered pitches, collection-relative semitone offsets, home-relative semitone offsets, and a flattened sequence of signed successive differences starting from zero (including the initial absolute value), with event boundaries retained. Every view retains the same complete metadata. These are numerical interface models, not implementations of staff notation, MusicXML, Roman numerals or a complete Musical Coordinates grammar. The tonic-relative view uses semitone offsets, not ordinal degrees. Neither exact written spelling nor omitted expressive data are reconstructed.

The benchmark actually serializes and decodes all 96 records in all 16 ordered source/target pairs. Each output recovers identical canonical record bytes. A direct converter is also executed and its output bytes match the decode-then-encode route in every case. The direct route uses a single signed offset for non-delta distinct frames, returns trusted canonical input unchanged for identical views, and uses the reference route for nonidentity delta conversions. The identity control assumes trusted input, not validation of arbitrary files. The parse/serialization effort, validation, software implementation cost and execution time are not included in the arithmetic ledger. Unary sign adjustment for the direct non-delta offset is counted as one origin operation when needed by the declared route (collection–tonic routes count one setup operation either way). There is no optimality claim.

| Resource | Decode/encode | Direct with identity bypass |
|---|---:|---:|
| Pitch arithmetic | 50,112 | 33,408 |
| Origin arithmetic | 768 | 768 |
| Total counted operations | 50,880 | 34,176 |

The operation reduction is 16,704, or 32.83% of the reference route. The same direct optimization is available to either architecture. The full byte payload includes extensive metadata; aggregate bytes over the 96 records per view are absolute 41,472, collection 40,920, tonic 40,656, delta 39,936. This is not a claim about minimum encoding length or human readability. Byte totals depend on the JSON grammar and metadata.

## Missing context and verification

Project each absolute record by removing anchor, home, or both, and remove contextual prose and identifiers to avoid direct label leakage. Keep pitches, event boundaries, roots and time unit. Candidate completions range over the declared finite anchor and home sets only: 12 anchors, 7 diatonic home offsets. We do not require diatonic membership (chromatic tones are allowed); no claim is made that the completions are equally plausible musically, nor that outside evidence is unavailable. The target is the analyst-declared context, not an inferred true key. Candidate generation does not access source metadata or outside evidence.

| Missing fields | Messages | Candidates per message | Incorrect but consistent completions | Toy heuristic matches declaration |
|---|---:|---:|---:|---:|
| Anchor | 96 | 12 | 1,056 | 86 |
| Home | 96 | 7 | 576 | 36 |
| Both | 96 | 84 | 7,968 | 24 |

Every candidate is injected and checked. All 9,888 completions pass the bounded consistency check, but only 288 match the original declaration; 9,600 are different. The toy heuristic maximizes pitch membership then last-note/home coincidence and selects the first tie. It has no training, no AI model call and no calibrated confidence. These are paired transpositions of eight pieces, not independent statistical observations. An authoritative sidecar supplies the missing fields; exact comparison against it rejects every injected incorrect completion. A round trip through an inferred context only verifies internal consistency, not source intent. If external evidence is unavailable and exact recovery is required, report candidates or abstain/request the missing declaration. A new interpretation can be musically valuable without being recovery of the original declaration.

## Economic model (hypothetical)

For a fully resolvable extraction/interpretation task with an authoritative reference, let p = proposal effort, v = verification effort paid every time, e = probability of an incorrect proposal, d = conditional probability of detecting an incorrect proposal, r = repair cost, L = loss per erroneous delivered object. Assume no false positive overhead beyond verification and perfectly successful detected-error correction. Expected cost for a single delivery is

    p + v + e*d*r + e*(1-d)*L.

Residual error probability is e*(1-d). The exact human reference baseline costs 8 hypothetical units and has zero residual errors by assumption, not observation. An assisted proposal costs 1 plus verification and expected repair/loss. Setup is 0 or 20; verification 1 or 4; repair 3 or 10; loss 0, 20, 100; e = 0, 1/20, 1/5, 1/2; d = 0, 1/2, 1; repeated deliveries 1,5,20; distinct immutable versions 1,8. All computations use Fraction. For each version cached translation is performed once, then each delivery incurs a 1/4 lookup cost. The human baseline also receives this caching optimization. Wrong cached versions can contaminate multiple deliveries; expected loss is charged for each delivery, not just each version. No independence assumption is needed for expected counts; correlated losses or nonlinear catastrophe costs are outside the model. Cache setup, invalidation infrastructure, storage, and other omitted costs should be priced in applications; unique versions here are always treated separately. Exact deterministic processing for already complete data is a separate illustrative cost column (2 units per unique version plus setup and lookup); it is not asserted feasible for ambiguous interpretation.

| Comparison | Assist cheaper | Human cheaper | Tie |
|---|---:|---:|---:|
| Repeated extraction, all 1,728 scenarios | 1,128 | 579 | 21 |
| Cached extraction, all scenarios | 845 | 872 | 11 |
| Repeated, zero residual error subset (864) | 699 | 153 | 12 |
| Cached, zero residual error subset (864) | 576 | 279 | 9 |

These are scenario counts, not probabilities or measures of human/AI performance. All-scenario wins can tolerate worse accuracy; only zero-residual-error scenarios meet the stipulated exact human-output condition in this model. Verification cost can outweigh proposal savings. E.g. p=1, v=4, e=1/2, d=1, r=10 gives expected cost 10, above human cost 8 even with perfect correction. If p=1, v=1, e=1/5, d=1/2, r=10, L=20, expected cost 5 but residual error is 10%; this is not accuracy parity. If authoritative information never exists, the perfect detection and repair assumption cannot be inferred from consistency alone.

## Adoption ledger and controls

An interoperability improvement may reduce adopter costs and stayer costs simultaneously. If original adopter/stayer costs are A,S and reductions are gA,gS, the change in incremental adoption benefit is gA-gS, not gA alone. Equal improvements cancel. Count only savings not already included in intrinsic, network or maintenance terms. This release does not map modeled extraction costs into real monthly musician valuations or project collective adoption. v0.73 will investigate matched human–computer semantic integration and development requirements, separately from these translation benefits.

## Reproduction

From the repository root run `python benchmark/translation_interoperability_v0_72.py` and `python -m unittest discover -s tests -p test_translation_interoperability_v0_72.py`. Four result files are included. `MusicalCoordinates/TranslationInteroperability.lean` supplies 14 theorem candidates: abstract exact translation and composition, classifier preservation, collision obstruction, consistency counterexample, signed frame conversion, error partition and monotonicity, expected-cost identities, caching break-even and cancellation of shared technology gains. Formal compilation is pending GitHub. The mathematical cost identities do not validate the stipulated probability model or prove cognitive benefits.
