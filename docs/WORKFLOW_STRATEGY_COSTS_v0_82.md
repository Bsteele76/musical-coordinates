# v0.82 — Reconciliation, answer caching and geometrical navigation

## Research question

Can retained musical geometry reuse intermediate relationships across otherwise different tasks more cheaply than isolated reconstruction or complete-answer retrieval? This is a conditional operation-accounting experiment, not a human learning trial. The two architectural corrections are invariant geographical identities/signed displacement and independent reference frames. v0.77–0.81 established generative pitch geometry, conditional necessity, task sufficiency, selective views and shared information. v0.82 prices a set of executable policies without assuming that human spatial navigation is cheaper than recall.

## Matched workload and controls

The twelve v0.79 task contracts and their sufficient primitive views from v0.80 are unchanged. v0.81 supplies initial states (12 anchors × 7 homes), four task orders and three deterministic update regimes. Each order is extended to 36 steps in two ways: three interleaved cycles, or three consecutive repetitions of each task before switching. This gives 2,016 base sessions, repeated under three cache budgets (16, 64, 256 logical scalar slots), or 6,048 budget/session combinations. Five policies evaluate every step; 1,088,640 outputs are checked against the original v0.79 reference functions. The state trajectory is identical between policies; changing the order changes which tasks encounter the exogenous updates. The updates continue across all 36 steps rather than resetting each cycle. Every session starts cold.

| Policy | Source information | Derived information |
|---|---|---|
| Isolated reconstruction | Reacquire task inputs | Recompute each answer |
| Retained reconstruction | Retain current task input values on demand | Recompute each answer |
| Whole-answer cache | Same retained source | Cache exact task + sufficient input values |
| Navigation | Same retained source | Cache reusable components of common geometry |
| Hybrid | Same retained source | Both answer and component cache, sharing one budget |

All policies have the same fixed geometry and instrument tuning; even isolated reconstruction gets the same direct arithmetic formulas. This intentionally grants a strong conventional control. A conventional implementation with the same geometry, source retention and component policy has the same vector; no benefit is exclusive to the terminology. The isolated comparison is a retention contrast, not a claim that conventional musicians forget all input information. Navigation is operationalized here as reuse of derived geometric components, not literal pixel panning, measured mental rotation or a guarantee that a human can retain a complete map. Uncached geometric navigation is identical to the retained reconstruction kernel in this experiment.

Shared components are local triads, registered relative pitch, realized pitch class and local voice delta. For example, a registered triad can reuse the relative triad construction; cross-frame voice delta can reuse the local delta and add the anchor difference. Pure local and cross-frame movements have equal musical output contracts across policies. Answer keys include the task and every sufficient input value; component keys include all arguments. Return to an old input value permits safe reuse of that exact pure-function output, while the source acquisition ledger follows the earlier version-based invalidation policy. No stale answer is accepted. Reliable external change notifications are assumed and unpriced. Retained source fields have an equal budget-exempt footprint for the four retained policies; isolated reconstruction is not charged a fictitious cache. No acquisition advantage is attributed to navigation versus the other retained controls.

## Costs and limits

Eleven separately recorded cost coordinates: input acquisition, field read, arithmetic (including modulo), fixed-geometry read, comparison, cache key logical slots processed, probe, LRU touch on hit, inserted logical slots, evicted logical slots, and cumulative resident cache slots at task boundaries. A probe is a logical operation, not a claim of constant actual hash-table time. Slot count is recursive: each tuple contributes one tag/length slot plus child slots; scalars count one. It is not bytes or independent bits. A foreground membership check is one abstract geometry read; a guitar string bound test is charged two comparisons regardless of short circuit. Fixed tables, tuning, common source storage/notification, task dispatch and output construction are not individually priced; read counts count required fields, not machine instructions. Cache bookkeeping beyond the stated coordinates is not measured. The cache capacity is an incremental logical-slot budget, not a cap on full process memory. Exact value keys, LRU and shared budget apply to both answer and component entries; oversize entries are not retained. Cache probes, hits, misses, residency, insertion/eviction balance and acquisition counts are checked. Task boundary counts are diagnostic only: there is no assumed extra switching penalty. A direct numerical comparison of the five strategies tests a restricted policy family, not an exhaustive minimum across all algorithms.

Weights are explicitly hypothetical. Unit-work gives each event one unit except resident slot-step (zero). Acquisition-heavy raises acquisition to ten. Arithmetic-heavy charges eight per arithmetic operation and two per geometry read. Cheap-retrieval charges four for acquisition/arithmetic, two for geometry reads, one for reads/comparisons/probes and zero for keys, touches, inserts, evictions and residency. Storage-sensitive uses acquisition/arithmetic four, geometry two and one for all other coordinates. Optional differential setup costs of 0, 12 or 48 units per session are charged to navigation and hybrid in the sensitivity grid; these are adverse hypothetical setup costs, not measured curriculum costs. Common setup cancels; a different learning model can reverse the differential. There are 270 aggregate sensitivity cells (3 budgets × 3 regimes × 2 schedules × 5 weight profiles × 3 setup settings), each representing 336 sessions: 90,720 policy-choice scenarios. These are overlapping evaluations of the same workloads, not probabilities of real-world outcomes.

## Results

Static interleaved sessions, 64-slot budget, 336 sessions:

| Policy | Acquisitions | Arithmetic | Whole-answer hits | Component hits |
|---|---:|---:|---:|---:|
| Isolated reconstruction | 31,248 | 54,288 | 0 | 0 |
| Retained reconstruction | 4,032 | 54,288 | 0 | 0 |
| Whole-answer cache | 4,032 | 54,288 | 0 | 0 |
| Navigation | 4,032 | 33,792 | 0 | 6,048 |
| Hybrid | 4,032 | 43,284 | 0 | 3,528 |

Navigation removes 20,496 arithmetic occurrences (37.75%) relative to retained reconstruction in that condition, but it adds key, probe, touch, insertion and storage costs. Unit-work cost is 126,864 retained reconstruction versus 151,728 navigation; arithmetic-heavy is 529,056 versus 399,360 (24.51% fewer weighted units). Both use equal source retention. Under mixed updates in the same interleaved 64-slot condition, arithmetic-heavy favors retained reconstruction (545,436 versus 632,880). A component cache can thrash or generate unnecessary overhead; navigation with no memoization remains a viable shared-geography policy.

At 16 slots, static interleaved answer caching has zero hits; grouping the identical 36 tasks yields 8,064 answer hits across 336 sessions. At 256 slots, static interleaved answer caching also achieves 8,064 hits. Under cheap-retrieval and no differential setup at 256 slots, static interleaved costs are retained 324,000; answer cache 151,680; navigation 227,568; hybrid 132,528. Hybrid is not an oracle: at 64 slots, unit-work static interleaved, its cost is 485,092 compared with navigation 151,728. Whole-answer and component entries compete for storage. An oracle minimum of two costs is only a lower bound for an ideal selector, not the implemented hybrid.

Across 90,720 scenario evaluations, unique winners: retained reconstruction 61,509; whole-answer cache 11,235; navigation 8,820; hybrid 9,072; isolated reconstruction zero; ties 84. This grid is a sensitivity demonstration, not a probability distribution or prevalence forecast. Every nonisolated policy wins some conditions. Isolated has equal computation with additional acquisition under these nonnegative weights and equal shared constants. Do not equate a component-cache advantage with a measured cognitive advantage.

## Direct four-layout readout control

A separate static audit uses the original 4,116 complete pair states and four matched v0.79 tasks, under four supplied layouts (65,856 readouts). A and B contain supplied absolute pitches and C/D contain the anchor; A/C contain ordinal degrees and B/D permanent points. Direct stored outputs are read without artificial conversion. Ordinal differences and absolute pitch differences are used directly whenever sufficient for the interval contract. No encoding, acquisition, context updates, caching, or setup is charged in this separate control.

| Layout | Field reads | Arithmetic | Geometry reads |
|---|---:|---:|---:|
| A ordinal/star | 32,928 | 45,276 | 12,348 |
| B point/star | 32,928 | 45,276 | 12,348 |
| C ordinal/anchor | 49,392 | 90,552 | 24,696 |
| D point/anchor | 28,812 | 53,508 | 24,696 |

D is not always best on isolated readouts of already materialized fields. A/B have lower arithmetic and geometry reads in this particular mix, while D reads fewer fields. Supplying encoded star/degree values without charging their generation favors those readouts as intended. Do not pool this ledger with the twelve-task retention experiment; it answers a different question. These are explicit algorithms, not optimality proofs.

## Formal scope and next phase

`WorkflowStrategyCosts.lean` adds fifteen theorem declarations concerning conditional break-even thresholds, common-cost cancellation, cache-key sufficiency and collisions, equal ledgers, storage and setup effects, and component reuse. It does not prove a global optimum or that humans are caches or rotate pictures with fixed cost. The cognitive question remains whether the common structure is easier to acquire, retain and transfer than individually organized answers/procedures. Spatial memory and retrieval cues belong in v0.83 with literature and empirical design, not guessed weights presented as human measurements.

Reproduce from repo root: `python -m benchmark.workflow_strategy_v0_82`; `python -m unittest discover -s tests -p test_workflow_strategy_v0_82.py`. The JSON contains all per-session vectors, aggregate results, weights and sensitivity winners. Lean requires CI compilation. Prior geometry sources are carried forward unchanged; the existing public website and research papers are unchanged.
