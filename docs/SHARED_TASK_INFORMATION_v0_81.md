# v0.81 — Shared musical information and cross-task transformations

## Research objective

The two corrections (stable geographical identity/signed displacement and independent reference frames) expose a reusable pitch geometry. v0.77–0.80 established the generating lattice, conditional architectural necessity, task information sufficiency and selective views of a retained source. v0.81 examines how much information is common across task boundaries, not how fast a person thinks. v0.82 will compare reconstruction, answer caching and navigation with explicit operation/storage/acquisition weights and matched controls.

Three distinct measures must not be conflated: (1) overlap of required primitive field names referring to the same object and state, (2) exact joint/conditional answer information, and (3) acquisitions when fields have changed or been forgotten. A field is not a bit, and a shared field is not automatically a retained current value. The same geometry can be used by conventional software or conventional musicians; the semantic architecture rather than the vocabulary is the object of the comparison.

## 1. Field overlap and selective views

For task A and task B with sufficient primitive field sets R_A and R_B, partition R_B into R_A ∩ R_B and R_B \\ R_A. These sets are disjoint. If the retained source agrees on the shared fields and the newly supplied source agrees on the additional fields, it agrees on the entire target task view. This yields the same answer under a sufficient-view contract. The 12 task masks are read from the v0.80 result file and preserve its task definitions. The masks are locally minimal among the tested primitive subsets, not globally minimal encodings. The 144 ordered pair profiles (including 12 self-pairs) have 145 shared and 227 additional field occurrences. Their 132 distinct-task transitions have 114 shared and 227 additional fields (341 required occurrences; 33.43% overlap). No task frequencies are inferred. A different object, register or collection can invalidate shared values.

## 2. Exact answer reuse, independent of field counts

On the 4,116 matched v0.79 pair states (p,q,h,a), evaluate the four task answers: ascending local interval (both continental and chromatic components), ordered relative triad, tonic-relative degree, and absolute pitch class. For every ordered pair, partition states by the first answer and count distinct second answers in each fiber. The worst-case number of extra fixed-width bits with a decoder conditional on the first answer is ceil(log2(max fiber answer count)); this is not effort, entropy under an assumed distribution, or storage of a decoder. The joint answer count is independently checked against the set of ordered answer pairs. In each of the 12 nonself pairs the first answer alone is insufficient; an explicit collision witness is supplied. Conditional bits range from 3 to 4; self-pairs need zero. The four-answer vector has 4,116 distinct values (13 bits) versus 14 bits when separately fixed-width encoded. The joint vector distinguishes every state in this finite domain. This does not imply its encoding is efficient to generate or memorize.

## 3. Four matched layouts and all task orders

Use v0.79's exhaustive sufficient subset inventories for the same four tasks on the same pair states. For each of 24 orders per layout, enumerate combinations of inclusion-minimal sufficient subsets, minimizing acquired field occurrences under static retained-union or previous-view-only policies. Isolated minimum is the sum of each task's minimum subset size. Union minima independently checked over all subsets of the original layout. Counts below sum across the 24 orders; fixed state, equal field occurrence weights, acquisition only, no decoder cost.

| Layout | Isolated | Previous only | Retain union |
|---|---:|---:|---:|
| A ordinal/star | 168 | 102 | 96 |
| B permanent point/star | 144 | 100 | 96 |
| C ordinal/anchor | 216 | 108 | 96 |
| D permanent point/anchor | 168 | 96 | 96 |

All four tie with four acquired fields per order under full static retention; B beats D in isolated acquisition. D reaches the retained bound even with previous-view-only retention in these four-task orders. A/B/C can match D with the retained union, so no universal dominance is established. In particular, earlier v0.79 field dependency comparisons do not imply one layout has less independent information. A/B's two star fields are dependent. These are minimum field occurrences, not measured runtime or actual human mental storage.

## 4. Changing-context workflows

A synthetic common source has 12 primitive fields: p,q (the same two point identities throughout each step), h (home), a,b (registered anchors represented in 0..11 for this workload), k,l (registers), t (transposition), heard (ideal exact input), x (foreground address), pattern and absolute (independent absolute chromatic input). Fields with different roles are not silently conflated. All 12 prior readouts use the same specified semantics and independent original v0.79 answer functions. The 84 initial anchor/home combinations, four fixed permutations of the 12 tasks and three update regimes produce 1,008 sessions and 12,096 task steps. Each is evaluated under four retention policies for 48,384 exact answer comparisons. The sessions are synthetic, not observed musicians, and the common source is not the entire universe of pitch tasks. Some anchor pairs extend the earlier cross-frame finite subset, but the same formula is evaluated. Voice assignments, tuning and construction rules are held fixed, and acoustic inference is outside scope.

The static regime changes nothing. The context regime updates anchor(s) by two modulo twelve every third step and changes home on another third of steps; the mixed regime additionally changes point identities, registers, foreground and independent inputs on a specified schedule. Changes are exogenous, with reliable change notifications (not priced). A version increases only when the field changes; even a later return to the old value invalidates the version. No stale value is reused. Preloaded is charged for all initial fields and every change. Retained is charged only for first acquisition or refresh of required fields, not all unneeded updates. Previous retains only fields in the immediately preceding task. Isolated discards all task inputs after each step. All policies use identical readout formulas, not a claim that any layout or person must adopt a particular policy. An independent timeline oracle counts each field's acquisitions from its use times and intervening changes and matches all 4,032 policy/session accounts.

| Regime (336 sessions each) | Isolated | Previous only | Retained on demand | Eager preload/refresh |
|---|---:|---:|---:|---:|
| Static | 10,416 | 6,636 | 4,032 | 4,032 |
| Context changes | 10,416 | 6,804 | 4,872 | 7,392 |
| Mixed changes | 10,416 | 7,224 | 6,804 | 15,792 |
| Total | 31,248 | 20,664 | 15,708 | 27,216 |

Retained on demand saves 15,540 acquisition occurrences against isolated (49.73%) and 4,956 against previous-only (23.98%). These are counts under this stipulated retention model, not runtime or proof of an advantage over equally capable caching. Eager refresh loses against isolated in mixed changes; retaining the source is not synonymous with processing it all. The retained totals break into 12,096 first acquisitions and 3,612 refreshes. In the required-field ledger, the remaining 15,540 occurrences are reused (10,584 immediately previous and 4,956 hidden). Hiding a field is not forgetting it. Version tracking, notification, access, storage, derivation, retrieval and output costs are unpriced; no efficiency advantage is inferred without them.

## 5. Derivation across reference frames

For registered local endpoints p and q, cross-frame distance is local distance plus anchor difference. Across the 3,969 prior cross-frame states, check both forward and reverse identities: 7,938 checks. Local signed movement alone leaves up to seven possible cross-frame answers; the anchor difference supplied or derived resolves them. A change in absolute reference is genuine information, but the already derived local movement need not be recomputed. Common octave and common anchor shifts cancel in signed voice differences. This is an example of reuse beyond field overlap. Deriving or acquiring the anchor difference is not assumed free.

## 6. Lean scope

`MusicalCoordinates/SharedTaskInformation.lean` formalizes field partition/disjointness, symmetric overlap, monotonicity of additional requirements, agreement on unions, recombination, sound version reuse, joint sufficiency, answer-cache collision and registered displacement identities. The results apply to specified sufficient-readout and sound-notification contracts; they do not assert a unique lattice, universal savings, or cognitive superiority. Lean compilation is pending CI. The Python audit independently evaluates the finite workloads; it is not a proof of all Lean declarations.

## Reproduction and next phase

From repository root: `python -m benchmark.shared_task_information_v0_81` regenerates `results/shared_task_information_v0_81.json`; `python -m unittest discover -s tests -p test_shared_task_information_v0_81.py` runs targeted tests. Prior v0.77–0.80 dependencies are carried forward from their verified releases with repairs applied. v0.82 will price matched reconstruction, exact answer caching (including invalidation/key and lookup costs), shared-state navigation and hybrid controls. Preserve legitimate conventional efficiencies and separate acquisition, derivation, display, storage and switching costs. The cognitive generative-memory-palace hypothesis remains to be examined directly.
