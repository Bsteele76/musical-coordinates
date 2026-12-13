# v0.51 — Executable conditional compression and portability

## Purpose and scope

Extends the verified v0.50 coverage ledger with a concrete semantic model. The two target problems remain (I) ordinalization and (II) unnecessary coupling of reference frames. Stage III tests their combined effects, including shared optimization and the administration of remedies. We do not treat the presence of any historical musical notation as proof that it incurs these particular costs. This is an executable registered-integer expression model, not a full conventional notation interpreter or musician learning experiment. No adoption economics, historical network effects, or switching costs enter the comparison.

## Matched semantics and eligibility

A value is a registered signed integer. A move adds a signed displacement. An ordinal round trip actually computes `V39.decodeOrdinal (V39.encodeOrdinal x)`. A frame pair actually computes `x + a - b`. An ordinal output actually computes `V39.encodeOrdinal x` and is observable. Input consists of the same expression(s) on both sides, with all input data equally available. Every requested output is preserved, not merely the final pitch. Intermediate internal values are not requested; if they are required, they must be supplied as additional output expressions, and their cost is not credited as unnecessary. All expressions are pure, with no side effects. No cache reuse across separately evaluated outputs is assumed. The pair of frame anchors is known when the optimizer runs. A different anchor can change the result, so deleting its pair is invalid. A required ordinal output must remain even after internal round trips are removed. The model assumes mathematical integers, not machine overflow or enharmonic spelling; extension to full musical semantics remains future work.

The optimizer has three independent flags: O removes exact encode/decode round trips, F removes equal-anchor frame pairs, S eliminates addition of zero. S is an independent common-work shortcut, not savings attributable to O or F. Each operation is evaluated, and the Python interpreter counts the actual primitive calls. The Lean cost function counts the corresponding expression nodes with arbitrary nonnegative weights for add, encode, decode, enter, leave. The cost of encode/decode is counted as a logical primitive, not their internal sign tests or machine instructions. All policy combinations receive identical primitive weights. The model grants the structural correction both O and F rules; it does not show that every music representation implements them automatically.

## Formal statements

`MusicalCoordinates/CompressionPortability.lean` imports the verified v0.50 module and uses the verified v0.39 signed-ordinal encoding. It provides proof candidates for semantic preservation for arbitrary finite expressions and output lists, exact weighted reconciliation, credit bounds, matched dominance, composition of policies by Boolean union, idempotence/no second credit, retaining required ordinal output and nonidentity of unequal-anchor pairs, an asymmetric-optimization counterexample, and conditional dominance with administration. No `sorry` or new axioms. Formal compilation is pending GitHub CI, since Lean is not installed locally.

The composition result is important: applying policy p after q produces exactly the same expression as applying their union. Repeating a policy gives no further credit. For matched independent shortcuts and any nonnegative weights, the fully corrected expression has no greater modeled execution cost than a partial policy. This is a conditional theorem over this grammar, not a universal claim about music or arbitrary programs. Extra savings may come from a genuinely independent algorithm. If the corrected architecture cannot reproduce that algorithm at matched cost, its advantage must be tested rather than dismissed. Administration comparison adds actual costs on both sides, and the sufficient theorem requires new administration no greater than old administration. The earlier v0.50 innovation threshold remains relevant.

## Reproducible experiment

1,296 synthetic tasks: 3 starting values × 12 anchors × 3 first signed moves × 3 second signed moves × 2 same/different-anchor cases × 2 output requirements. Each has two ordered observations; the second expression includes the first expression, evaluated independently. Thus repeated computations are counted deliberately and shared caching is not evaluated. There are eight policy choices, yielding 10,368 records. The experiment is designed to contain the actual redundant operations; it is not a representative sample of music or evidence for a universal percentage. It deliberately gives every task at least one removable round trip. The unit-weight totals below are logical operation counts, not durations or cognitive scores.

| O | F | S | Total operations | O credit | F credit | Independent credit |
|---|---|---|---:|---:|---:|---:|
| 0 | 0 | 0 | 20,088 | 0 | 0 | 0 |
| 0 | 0 | 1 | 18,792 | 0 | 0 | 1,296 |
| 0 | 1 | 0 | 14,904 | 0 | 5,184 | 0 |
| 0 | 1 | 1 | 13,608 | 0 | 5,184 | 1,296 |
| 1 | 0 | 0 | 12,312 | 7,776 | 0 | 0 |
| 1 | 0 | 1 | 11,016 | 7,776 | 0 | 1,296 |
| 1 | 1 | 0 | 7,128 | 7,776 | 5,184 | 0 |
| 1 | 1 | 1 | 5,832 | 7,776 | 5,184 | 1,296 |

The targeted overhead is 12,960 operations, all eliminated by O+F. The remaining 7,128 operations include 3,888 additions, 648 required ordinal encodings and 2,592 noncancelling frame operations. Shared zero-move removal saves 1,296 additions on either side. Matched S yields 18,792 versus 5,832 (12,960 operations, 68.97% of the optimized baseline); this percentage applies only to this artificial workload. O+F partial policies and repeated or reordered rules were checked for exact output equality and union equivalence. All 1,296 tasks strictly improve against the uncorrected matched-S control by design. Full O+F remedies and the corrected policy tie in modeled execution when they use identical S. The additional setup/coordination comparison is separate.

## Coordination: concrete but avoidable overhead

The Python optimizer counts visits to each expression node. Three separate passes (O then F then S) visit 34,344 nodes; one fused pass (O+F+S) visits 14,904. Both produce identical expressions. This is a reduction of 19,440 node visits, not a count of human selection decisions. Both architectures may use fusion; the separate-pass example is not an unavoidable disadvantage. It measures one implementation's administration, not the cost of native generation. A native corrected expression may never contain the redundant nodes, but its generation costs must be measured before claiming a total-cost win. Do not add node visits to logical runtime operations without declaring weights. Repeated application is semantically idempotent but can still incur traversal cost.

## Adversarial controls

- `framePair(value 8,5,6)` evaluates to 7, not 8; blanket cancellation would be wrong. Both policies preserve it.
- Required ordinal output for -3 is -4 and requires one output encoding even after internal normalization.
- `move(value 4,0)` has no architectural overhead. Old policy with shared zero-move optimization costs 0, corrected policy denied that optimization costs 1. With matched privileges both tie. This genuine counterexample to an unfair comparison distinguishes shared optimization from correction.
- Shared output requirements, equal input knowledge, equal preprocessing opportunities, and equivalent outputs must be explicit when applying the ledger to real musical procedures. This release does not implement actual Roman numerals, Nashville numbers, movable solfège or Prismriver. Those remain independent subsequent investigations.

## Next step

v0.52 should implement matched Roman/Nashville/solfège encodings, including root identity, chord quality, mode/home changes, fixed collection transposition, required functional output, and already-preselected display. Measure actual conversion, storage, selection and decoding costs rather than treating an entire notation as a coverage mask. Use the v0.50 inventory and the v0.51 executable eligibility/portability framework; compare separate rule acquisition and transition costs later. Academic references from v0.50 remain applicable; no new external citation or claim is needed for this model.

## Reproduction

`python benchmark/compression_portability_v0_51.py`

`python -m unittest discover -s tests`

`lake build` in the complete project. Results are under `results/`. No website, workflow, or earlier proof module is modified. The root library appends a single import, preserving all verified v0.50 imports.
