# Stage III-C — Procedure transformation and architectural dominance (v0.47)

Baseline: v0.46, verified commit 046ab1e per GitHub Actions screenshot. This additive module imports SharedShortcutRemedies and uses V39, V43 and V45 results through it. The old files, including the v0.44 repair, are not replaced. Only the root import file and new files are included in the update.

## Research question

The three-stage argument is (I) isolate inclusive ordinal arithmetic and movable identities, (II) isolate unnecessary frame coupling, (III) test whether combining those choices has an indispensable compensating benefit. The design principles remain permanent points and signed distance, locality of reference frames, and knowledge rather than historical familiarity as a design objective.

The v0.47 result is a **restricted architectural dominance theorem**, not a proof that every existing musical notation or every implementation of it is worse. It extends v0.45's fixed-anchor grouped-operation model to mixed operations with active and passive anchor changes, shared local shortcuts, arbitrary-length traces and retained metadata. It does not consolidate every previous proof into a single universal cost model.

## 1. Typed input and output contract

A shared semantic instruction consists of a group of signed displacements and a local function parameterized by their total, a shared local shortcut, an active transposition, passive reframing, or a chromatic shift. The two procedures receive equivalent, already prepared arithmetic operands. On the ordinal side the group is represented by V39's direction-tagged inclusive labels. The native side uses signed inputs. The literal preparation cost is excluded on both sides. This is not a legacy-file migration benchmark; an adapter cost must be added if a legacy-only input must be normalized.

Each event also contains a list of integer metadata values. These could encode a modal home, a spelling tag, an authored annotation, or a display choice. The theorem preserves this opaque payload exactly; it does not claim to calculate or validate those interpretations. Every event returns (registered anchor, absolute registered pitch, contextual registered pitch, payload). The final semantic state is the registered anchor and absolute pitch. The start and end storage frames are identical. Empty programs are supported.

The local functions may be arbitrary Int -> Int or Int -> Int -> Int in Lean. They are *shared primitives*, not claims that all such functions have identical real execution times. A local-work fee or shortcut fee must be valid for the specified common implementation. Python uses additions, reflections and periodic landscape snapping as concrete examples. These are synthetic operations, not transcriptions of real scores.

## 2. Compiler and semantic proof

`compileOne true` and `compileOne false` map the shared instruction to a local operation. On a group, the source calls V45.ordinalGroup and the target calls V45.signedGroup. V45.group_op_equivalence makes the operation equal. The shared shortcuts and the anchor changes compile identically. `compile_eq` extends this to arbitrary lists of events.

`visitStep` visits the scheduled frame, executes the operation and optionally returns to a fixed storage home. `visit_meaning` follows from V43.step_correct and the fact that changing storage frame does not alter musical meaning. The trace and run proofs use induction on instruction sequences. `step_frame` proves that each compiled operation leaves storage in its scheduled frame before the optional return. Active transposition is scheduled in planet coordinates and passive reframing in star coordinates, so the anchor update does not need an extra coordinate adjustment. Both sides get this optimization.

`translation_trace` establishes equality of every observation, including all payloads. `translation_final` establishes equality of the final semantic state. `architectural_dominance` combines these with the cost inequality. The final stored coordinates agree semantically because both return to the same home.

## 3. Cost accounting and theorem

Costs are logical primitive counters, not machine instructions, time, human cognitive load, or empirical learning speed. Both procedures begin in the same storage frame. The cost model counts one shared merge per additional operand in a group, one common local operation (or supplied fee for the shared shortcut), one observation charge per event, and one conversion to produce its other coordinate. The latter is charged to both even if only one frame is stored. Payload transmission and observation overhead other than this conversion are common; a suitable observation weight may price shared work. A local function's common fee can be set to match its workload, but this release's group fee is uniform.

The direct ordinal implementation adds one correction per merge and one decode per group, with sign-selection predicates excluded (as in V39). The pinned procedure enters and leaves each scheduled frame; the retained procedure changes storage only as needed and returns home at the end. V43.retained_le_pinned proves that this switch count is no greater. The operation-frame theorem explains why the compiled schedule is valid. The cost comparison uses V45.corrected_dominates_model.

For any nonnegative integer weights for merges, corrections, decoding, local operations, conversions, observations and the supplied common shortcut fees, the corrected profile costs no more than the other three profiles. The weight on frame switching also prices required output conversions. The Python vector checks are stronger than a single equal-weight sum: each measured component is no greater. Strict improvement requires a positive charged eliminated operation. A concrete Lean witness uses two consecutive shared local planet operations with star storage home. It needs two storage switches instead of four while preserving both observations.

The dominance conclusion is conditional on the common primitive/shortcut class, matched inputs, outputs and cost definitions. It does not rule out an unmodeled primitive that saves work only in the original architecture, a different optimized storage policy, a compact display with different costs, a useful cache with its own storage and update costs, or a nontrivial migration/adapter cost. The theorem `adapter_bound` gives the exact break-even condition for an additional adapter: its price must not exceed the eliminated overhead. V45's counterexample to inferring dominance from isolated comparisons still applies outside the modeled language. The proof does not assume every shortcut is free; it assumes the specified shared shortcut is available at the same stated fee. A wider claim requires extending the language and validating that assumption for each new primitive.

## 4. Reproducible benchmark

Standard-library Python enumerates 12 orientations, 3 registered offsets, 2 storage homes, 8 workload patterns and 5 lengths (0, 1, 2, 8, 32). This yields 2,880 workloads and 11,520 runs across A (ordinal/pinned), B (signed/pinned), C (ordinal/retained) and D (signed/retained). It implements the explicit state transitions and records actual executed counters. An independent state oracle works with registered absolute pitches and declared anchors; it checks every intermediate observation and final state. A separate closed schedule/count formula checks each recorded cost. All comparisons pass. The two interpreters share local primitive definitions by design. Python testing does not constitute a machine-checked refinement proof between Python and Lean.

| Counter | A | B | C | D |
|---|---:|---:|---:|---:|
| Merges | 24120 | 24120 | 24120 | 24120 |
| Corrections | 24120 | 0 | 24120 | 0 |
| Decodes | 14040 | 0 | 14040 | 0 |
| Local work | 21096 | 21096 | 21096 | 21096 |
| Shared shortcut fees | 11592 | 11592 | 11592 | 11592 |
| Storage switches | 24768 | 24768 | 8136 | 8136 |
| Required output conversions | 24768 | 24768 | 24768 | 24768 |
| Observations | 24768 | 24768 | 24768 | 24768 |
| Unit-weight total | 169272 | 131112 | 152640 | 114480 |

D saves 54,792 units (32.37%) relative to A: 38,160 ordinal corrections/decodes and 16,632 storage switches. It strictly improves 1,800 workloads, ties 1,080, and loses none. Ties include empty workloads, some direct chromatic tasks, and other cases with no charged removable overhead. The interaction is zero per workload because the two factors act on independent counters in this model, not because a general interaction is impossible. Required output conversions remain on both sides. Do not compare this percentage directly with v0.45; the workload and output contract differ.

Reproduce: `python benchmark/architectural_dominance_v0_47.py`; `python -m unittest discover -s tests -v`. CSV and JSON are included. Local regression covered the v0.36–v0.47 Python suites (144 passing tests); older suites were not rerun here. Lean compilation is pending GitHub Actions because Lean and Lake are not available in this environment.

## 5. Research position and next steps

Stage I and II foundational results and Stage III-A/B are verified in the previous GitHub runs. Stage III-C now has an explicit procedure language, a constructive semantic-equivalence proof candidate and a restricted weighted dominance proof candidate. After Lean verification, v0.48 should stress-test this boundary: imported ordinal-only inputs, storage/caching and adapter costs, efficient conventional controls that preserve exact context and spelling, real passages with multiple simultaneous voices, and possible fused operations. If a corrected implementation loses on a required metric, report it as a counterexample to that proposed stronger claim rather than hiding it. No universal efficiency, cognitive-load or publication-readiness claim is established by this release alone.
