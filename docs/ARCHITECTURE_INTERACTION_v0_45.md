# Stage III-A — Four-architecture interaction experiment (v0.45)

## Master argument
Stage I (v0.39–41) isolates inclusive arithmetic, movable point labels and measurement selection on one plane. Stage II (v0.42–44) gives both sides signed coordinates and isolates repeated frame conversions, changes of orientation and context transmission. Stage III asks whether retaining both original design decisions yields a necessary compensating advantage. This release is the first controlled factorial experiment, NOT the completed general dominance proof.

## Contract and procedure
Each workload has a fixed registered collection anchor, registered starting pitch, initial/final storage frame (star or planet), and ordered groups of nonempty signed movements. Each group aggregates its movements into a signed distance and applies a local operation in a specified frame: chromatic translation, snapping to a chromatic residue in the current octave, or walking the registered continental lattice (including starting oceans). All four profiles receive equivalent pre-encoded input, and must preserve final pitch in the requested frame and the anchor. An independent reference checks the full semantic trajectory as well. The intermediate trajectory is an audit, not required transmission; its conversion costs are excluded equally on all sides. The starting coordinate is supplied in its chosen frame. No user-facing chord or note spelling is claimed.

- A: direct inclusive-label merge, decode the group result, return to pinned home frame after each local operation.
- B: signed merge, pinned frame.
- C: direct inclusive-label merge, decode group result, retain frame between operations.
- D: signed merge, retain frame.

For each nonempty group of k moves, all profiles incur k−1 merges and one local application. Ordinal profiles additionally incur k−1 unit corrections (V39.direct_compose_correct) and one group-result decode. The decode/merge counters concern this specified algorithm, not an irreducible minimum over implementations. A and B incur two conversions per opposite-frame visit; C and D count actual frame changes between required visits and final home (V43.retained_le_pinned). All groups have a fixed anchor; collection-changing workloads from v0.43, modal relabeling from v0.40, measurement selection from v0.41, and transmission from v0.44 are not re-benchmarked as crossed factors here. No claims on all music notation follow from this bounded comparison.

## Formal structure
`MusicalCoordinates/ArchitectureInteraction.lean` imports the actual earlier formal modules. `group_equivalence` uses the arbitrary-length direct inclusive fold theorem from V39. `pinned_run_correct` and `pinned_trace_correct` use V43's semantic interpreter and inverse frame views. `four_results` and `four_traces` establish semantic equivalence for arbitrary lists of groups with arbitrary local functions parameterized by their aggregate movement. `measuredCost` derives the model from group lengths and visit schedule. It uses nonnegative weights for merges, correction, group decode, local application and frame conversion. `measured_zero_interaction` and `measured_dominance` show additivity and weak dominance of D in this *separable* cost model. These are Lean theorem candidates pending CI, not locally compiled.

The cost accounting is deliberately transparent: let W be common work, O the ordinal-specific extra cost, P pinned conversion cost, R retained conversion cost. Then A=W+O+P, B=W+P, C=W+O+R, D=W+R. Since O≥0 and R≤P, D≤A,B,C. A+D=B+C. The equality is expected from separability; it is not an empirical discovery of zero interaction in all musical notation. The Python benchmark independently implements the arithmetic and frame switching and checks measured counts against that model. The Lean model is not a proof of Python code correctness.

## Results
1,152 workloads = 12 orientations × 2 home frames × 6 patterns × 4 group counts × 2 variants. Negative and positive starting pitches, zeros, mixed directions, cancellation, octave-sized displacements and continental walk operations are included. 4,608 base comparisons, 13,824 control comparisons (including repeated base rows). All match the independent reference. Each profile has 20,736 group merges and 11,808 local operations. Unit weights for additions, corrections, group decodes, conversions and local applications; correction-selection predicates are tracked separately, not added to the unit sum.

| Profile | Merges | Corrections | Decodes | Frame conversions | Local apps | Unit sum |
|---|---:|---:|---:|---:|---:|---:|
| A | 20,736 | 20,736 | 11,808 | 11,808 | 11,808 | 76,896 |
| B | 20,736 | 0 | 0 | 11,808 | 11,808 | 44,352 |
| C | 20,736 | 20,736 | 11,808 | 5,328 | 11,808 | 70,416 |
| D | 20,736 | 0 | 0 | 5,328 | 11,808 | 37,872 |

Ordinal correction and normalization savings = 32,544. Frame conversion savings = 6,480. Total = 39,024 (50.75% of the illustrative equal-weight sum). A+D−B−C=0 in every workload. D strictly cheaper than A in all these cases because each has at least one ordinal group-result decode under the defined algorithm. Not a claim of 50.75% less human cognitive load or runtime. The 63,360 short-circuit predicate evaluations per ordinal direct profile are counted separately; arbitrary local functions' internal implementation costs are common and excluded beyond the one application counter. Parsing, input encoding, storage, precomputation, data layout and actual machine execution costs are excluded.

## Optimized controls and limitations
Normalize inclusive input labels once per occurrence and merge signed distances: A and C then incur 32,544 decodes, zero unit corrections and zero correction-selection predicates. The unit sum ties the direct ordinal implementation, but the work mix differs. This is not a globally optimal normalized implementation: reusable lookup tables, same-direction batching and encoding once per distinct label can do better under suitable input and storage assumptions (see v0.39). Do not interpret this as an ordinal lower bound.

Chromatic fusion: since translation commutes with the frame anchor, directly apply it in the current frame. This shortcut is available to every profile. Pinned profiles' conversions fall from 11,808 to 9,840; retained profiles' conversions fall from 5,328 to 3,888. D's unit sum becomes 36,432; A's becomes 74,928. Fused workload counts remain separate from the base theorem; the shared translation identity is formalized but the full fused interpreter is tested only in Python. A shortcut can reduce the marginal benefit of a correction without demonstrating a necessary benefit of retaining both original choices.

## The actual synergy question
Two independent comparisons do NOT imply dominance of D in a general interacting system. Example: D=50, B=70, C=80, A=40. Both isolated corrections are preferable to their corresponding single-defect controls, yet a hypothetical combined shortcut reverses the ranking. `isolated_not_enough` formalizes this counterexample; it is not measured music data.

Let A = D + O + F − J, where O and F are isolated overheads, and J is a compensating credit (allowing overlapping savings). Then D≤A iff J≤O+F. `credit_threshold` formalizes this without truncated natural subtraction. For this separable base model J=0. To establish dominance beyond that model, we need to show that any genuine joint shortcut can be reproduced at no greater cost, or bound J. We must preserve required semantic information and count setup/storage/decoding when relevant. A shortcut that merely discards information is inadmissible for a richer contract. Compact traditional spelling under required diatonic provenance (v0.41) is a genuine counter-pressure on character counts. A lazy ordinal display, dual-coordinate cache, and optimized conventional semantics should receive equal privileges. Stage III-B (v0.46) is the next investigation of partial remedies and strongest shortcuts. Stage III-C (v0.47) should attempt a procedure translation with explicit cost and output guarantees; don't present the separable theorem as a proof over arbitrary programs.

## Reproduction
From repository root: `python benchmark/architecture_interaction_v0_45.py` and `python -m unittest discover -s tests -p 'test_*v0_45.py' -v`. The new benchmark imports the existing v0.39 Python module, which must remain installed in the repository. CSV and JSON results included. Run repository Lean workflow for formal verification. Website unchanged.
