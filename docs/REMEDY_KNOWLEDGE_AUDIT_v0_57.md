# v0.57 — Remedy selection and knowledge dependencies

## Research question and scope

Stage III of the intrinsic architectural investigation: can specialized compensatory rules be factored into shared principles, and can they be omitted when the task requires only permanent contextual information? This release follows verified v0.56 (988143c). It keeps the earlier mathematical modules and benchmarks unchanged. The v0.50 inventory identifies 20 candidate mechanisms; v0.52–56 audit representative families. This release tests the address-and-distance interface underlying eight illustrative task families, not complete implementations of those 20 mechanisms. No adoption, migration or network-effect costs enter the model.

The terms "rule" and "dependency" here refer to entries in an explicitly supplied directed acyclic graph. They are not irreducible mathematical axioms, independent human memories, measured learning times or optimal descriptions. We do not assume that historical conventions require separate implementations, that a teacher cannot share rules, or that a musician must use a particular notation for any task. Domain-specific useful knowledge (harmony, rhythm, physical fingering, construction templates, perception, complete spelling and performance syntax) is held outside this address-layer ledger and must be added equally when relevant. A student may need a surface vocabulary even when its numeric mapping is an identity. That vocabulary is not measured here.

## Matched observation contract

The sender holds a registered local semitone point p and signed displacement d. Both parties know orientation a and home h. The receiver must recover p, d, p+d, membership of the destination in the fixed diatonic collection, and the retained orientation and home. The requested-view variant also requires the exact specified numeric message as an observation. Register is retained in integers, not collapsed mod 12; membership alone is modulo 12. Local-to-local work is compared to local-to-local work; absolute or home-relative outputs that are actually requested are common legitimate work.

Three point views: collection p, absolute p+a, home-relative p-h. Each is inverted by its corresponding operation. The home-relative model is a signed registered chromatic displacement, not a full Roman numeral degree grammar. Two distance conventions: signed d and abstract inclusive E(d)=d+1 if d>=0, d-1 otherwise. Inclusive decoding inverts that mapping on valid messages. Zero is encoded as +1; 0 and -1 are invalid labels. Python validates them but validation of already valid messages, loop control, dispatch internals, token parsing and modular reduction internal to membership are outside the logical arithmetic counts. Membership is a single abstract query in every profile. Each encode/decode pair preserves exact observations. The finite census tests all 12 anchors, 7 home offsets, 12 local pitch classes and three signed distances (-4,0,7), crossing registers. Separate regressions exercise broader integer ranges.

## Policy inventory (deliberately hypothetical)

| Interface family | Numeric point view | Distance field |
|---|---|---|
| Roman | tonic | inclusive |
| Nashville | collection | signed |
| Do-based solfege | tonic | signed |
| La-based solfege | collection | signed |
| Absolute chord | absolute | inclusive |
| Fretboard | absolute | signed |
| Figured intervals | collection | inclusive |
| Modal map | collection | signed |

These are proxy interfaces that exercise different numerical adapters. They do NOT claim that Roman numerals or Nashville charts explicitly contain a signed displacement field, that figured bass is based on a collection rather than its bass, or that every CAGED user makes absolute conversions. They are an interface policy imposed for a controlled comparison. Actual musical conventions were explored separately in v0.52–56. In particular, six-based Nashville and La-based solfege are granted stable collection identities; signed internals are permitted wherever specified. The required-view contract grants factored adapters to everyone, including the siloed profile: a common optimized control, not a claim that separate curricula change automatically.

Four policies: (1) siloed: each family has a separate copy of the corrective rules and an explicit family-to-interface association; (2) factored: identical adapters shared but the family-specific view still required by policy; (3) native: keep the local point and signed displacement when no specific view is required; (4) retained_local: conventional control that retains the same local representation. The last two are identical on these tasks, by design. Optimized conventional practice may reach the same architecture; the finding is about structural choices rather than labels or ownership.

## Rule/dependency ledger

Common foundation: registered point, declared anchor, declared home, signed displacement, apply displacement, collection membership. The last two depend on the relevant point/distance/context concepts. The native and retained-local policies use that same foundation across all eight families. Absolute encoding and decoding each depend on a registered point and anchor; tonic encoding and decoding each depend on a registered point and home; inclusive encoding and decoding each depend on signed displacement. Collection and signed identity operations add no adapter entry. Siloed copies are a declared separate-teaching model; the factored graph counts those identical operations once. Explicit routing associations are separate entries and depend on the applicable adapters. The graph is a declared inventory, not a proof that its nodes are all necessary for every human or minimal. A caller-supplied interface can remove routing associations; selecting the view and knowing its vocabulary can still be legitimate requirements. The full graph is in remedy_rule_dependencies_v0_57.csv. All 256 task subsets across 4 profiles and 2 contracts are in remedy_knowledge_subsets_v0_57.csv (2,048 rows). Empty task subset has no required nodes. Dependency edges are structural metadata, not added to node counts.

| Local-only policy | Common rules | Adapter entries | Routing associations | Total entries | Dependency edges |
|---|---:|---:|---:|---:|---:|
| Siloed | 6 | 14 | 8 | 28 | 40 |
| Factored | 6 | 6 | 8 | 20 | 28 |
| Native | 6 | 0 | 0 | 6 | 4 |
| Retained-local conventional | 6 | 0 | 0 | 6 | 4 |

Siloed -> factored eliminates 8 duplicate adapter entries. Factored -> native removes 6 unneeded adapter entries and 8 imposed routing associations in the local-only contract. These are not universal rule savings: a preselected interface does not require runtime routing; an explicit caller-supplied view could also remove the 8 associations from the inventory. In the requested-view contract, all four profiles use the same factored inventory: 6 common, 6 adapter, 8 route entries. If those associations are supplied externally, the common modeled rule inventory is 12, not 20. No special-purpose vocabulary counts are included. Legitimate domain-specific decisions remain in both systems.

## Executable census and reconciliation

24,192 configurations × 4 policies × 2 observation contracts = 193,536 verified executions. Aggregate per-family rows: 64. Every observation is compared against a separately stated expected-result function. The full census is reproducible by running the Python benchmark. All costs below are abstract logical operation counts, not elapsed time. Each profile has 24,192 common displacement additions and 24,192 common membership queries. The two forced-interface profiles additionally perform 12,096 absolute-frame additions/subtractions, 12,096 home-view additions/subtractions, 18,144 inclusive-label arithmetic operations, and 18,144 inclusive sign predicates. Total targeted additional counts are 60,480, with distinct units preserved. Native and retained-local profiles omit these on local-only work. When the view is a required output, all four profiles incur the same counts. Caching, lookup tables, fusion and compiling adapters are independent optimizations; this census deliberately does not charge any of them as compulsory. Earlier v0.50–56 ledgers cover related costs; do not add these counts to those experiments as if independent savings.

## Selection and coordination

Over the same balanced 24,192 cases, a linear scan of eight task tags performs 108,864 equality tests, direct routing requires 24,192 lookups, and a preselected view requires zero runtime dispatch tests/lookups. The benchmark executes the first-match scan for the eight tags and scales by their equal multiplicity; the direct and preselected profiles are declared controls. These units must not be compared as seconds. Among the 56 ordered transitions between distinct interface families, 50 change the numeric (point-view, distance-convention) pair under the forced policy, versus zero in the local-only native policy. A transition is an interface change, not a measured cognitive switch or an additional operation to add to the already counted round trips. Required-view transitions occur equally under every policy.

## The general mathematical condition

For one commensurable cost metric, after matching necessary work W, let R be residual architectural work and A and D be the source and corrected administration costs. Let J be an additional source-only innovation credit, not a duplicate overhead removal. The corrected cost wins or ties precisely when D+J <= R+A. At complete targeted remedy coverage R=0, the secondary claim depends on A and D; a strict advantage requires a strict inequality, and the retained-local control can tie. Independent useful construction and recognition shortcuts remain available to either side. No amount of rule counting establishes a universal human learning-time inequality without a measured cost model. Runtime preselection and shared-rule instruction are counterexamples to the claim that multiple remedy names automatically imply recurring selection or duplicated mathematical knowledge.

## Formal status

MusicalCoordinates/RemedyKnowledgeAudit.lean contains 17 theorem candidates: point and signed inclusive round trips, observation and requested-message parity, frame/home changes, finite inventory monotonicity/union bounds/idempotence, first-match bound, selection and administration cost comparisons. The Lean proofs concern general integer and finite-set models. The finite Python census and dependency closure are separate independent tests, not a certified implementation. Lean is unavailable in the local environment, so compilation awaits GitHub Actions. No new website changes.

## Next

v0.58: cumulative reconciliation under matched task contracts, separating repeated findings, common portable optimizations and residual primary/secondary overhead. Include source-only innovation and required-view controls; no unsupported summation of heterogeneous experiments. v0.59: assessment of intrinsic findings, limitations and academic references before adoption economics. See v0.50 inventory and v0.52–56 individual audits for related-work links and actual musical construction experiments.
