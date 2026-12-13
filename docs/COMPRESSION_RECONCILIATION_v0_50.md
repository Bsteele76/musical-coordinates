# v0.50 — Compression inventory and reconciliation framework

## Research position

Stage I: isolate ordinalization. Stage II: isolate unnecessary reference-frame coupling. Stage III: test compensating interactions. This release extends Stage III with a ledger for compensatory representations. The word remedy describes a mathematical role, not a claim about the historical motives of musicians. Intrinsic comparisons start from equal semantic information and equal optimization privileges. Historical familiarity, switching, migration, network effects and AI adoption are deferred. No website or previous theorem changes.

## The accounting contract

A baseline procedure must name the task, required observations, information contract, and resources. Identify redundant *occurrences*, not just categories: a particular relabel, inclusive correction or conversion, for example. Let each occurrence carry a nonnegative weight. A pure remedy is a coverage mask on these occurrences. Independent compression of necessary work, additional operations and newly introduced information are not coverage credits. The same occurrence can be removed once only. A remedy's historical label does not establish its mask: the mask must be justified by a matched executable implementation before treating the results as empirical measurements of that mechanism.

For a list H of original overhead occurrences and masks P, removed(P,H) plus residual(P,H) equals total(H). Removal cannot exceed original cost. Repeating a mask is idempotent. For two masks, their individual savings sum to union savings plus overlap. This holds with arbitrary nonnegative atom weights and any finite list of masks. Separate ledgers may be used for ordinalization and frame coupling; a single occurrence cannot be charged to both. Joint-only simplifications may be represented by a separate joint mask after establishing the required semantic equivalence. New algorithms that reduce necessary work are a distinct innovation account, not negative overhead.

If W is matched common work, R residual overhead, and A and D the actual administration costs of the patched and corrected architectures, respectively, compare W+R+A with W+D. Complete coverage ties only if administration also ties; it can lose or win if administration differs. A sufficient dominance condition is D <= A. If a source-only innovation earns credit J (all in the same units), the corrected architecture wins or ties exactly when D+J <= R+A. This prevents the coverage theorem from assuming the universal conclusion. The formal cost theorem is conditional, not an empirical lower bound for every notation or proof that all useful mechanisms are coverage masks.

Track separate counts for arithmetic, conversions, materialized writes, lookup and cache operations, peak storage, predicate checks, independent rules and information loss. Combine only when using a declared cost model. Shared output requirements, including labels and spelling, are charged symmetrically. Count construction of tables and caches when relevant; do not treat them as historical switching costs. A compiled dispatcher, direct lookup or task declaration may make selection free at runtime. Corrected architecture still makes legitimate frame, context and output choices. Rule acquisition is not measured human learning time.

## Inventory

See `results/compression_inventory_v0_50.csv` for 20 candidates, applicability domains, candidate attribution, information boundaries, portability ideas and status. O-label denotes movable identity; O-arithmetic inclusive corrections; O-selection measurement spelling selection; F denotes cross-frame work. Independent / abstraction entries are not automatically architectural waste. Later releases must verify each mechanism's actual behavior. Six-based minor here is a deliberately narrow model of preserving relative-major labels across a relative-major/minor pair, not a full implementation of de Clercq's analytic method. Solfege refers to a particular tonic-relative convention, not every form of solmization. The two-bucket model uses tonic *third quality*, not the claim that all minor-third modes have minor triads.

## Pilot experiment: coverage census, not actual musician cost

The 504 synthetic task configurations cross chord/melody, all 42 ordered distinct modal-home changes, group lengths 2/4/8 and a flag indicating known uniform direction. Each configuration has seven eagerly materialized relative-label rewrites, n-1 inclusive composition corrections, and 2(n-1) redundant conversions in the repeated-round-trip procedure versus a retained local view with final output. These are three disjoint occurrence sets. The two required endpoint conversions and all necessary musical operations are common work and not in the ledger. The workload is a composite illustrative task; the group length need not equal the number of map slots. No claim is made that Roman numeral notation inherently eliminates all conversions: the proxy grants it that idealized benefit if the chord task can retain its context. Nashville receives the identical proxy; solfege the corresponding melody benefit. Six-based receives seven rewrites for the two ordered Ionian/Aeolian transitions only. Batch receives n-2 corrections if uniform; normalization receives n-1 recurring corrections (input/output conversions excluded from this coverage-only experiment). A retained frame covers all redundant conversions; a lazy modal map covers all materialized rewrites. These are masks, not separately executed musical implementations. Overlap is computed by set union; no profiles are charged for administration in this coverage table. All 256 subsets are examined per task (129,024 records).

| Model quantity | Count |
|---|---:|
| Initial ordinal overhead (labels + arithmetic) | 5,376 |
| Initial frame overhead | 3,696 |
| Total | 9,072 |
| Sum of individual credits | 15,456 |
| Union of all credits | 9,072 |
| Duplicate credit avoided | 6,384 |
| Residual after all eight masks | 0 |

A zero residual follows here because the model explicitly grants general normalization, retained frames and lazy identities full coverage. It does not independently prove those strategies are free, or that actual conventional practice always reaches this boundary. The result is an accounting demonstration and a test of the ledger implementation. Future matched implementation comparisons must add setup, input/output, lookup, storage and selection costs.

## Selection and information pilot

The explicit first-match dispatcher over Roman, Nashville and solfege tests 1,008 predicates across the 504 tasks in that order; solfege-first tests 756. The direct binary task-tag test costs 504; preselected display costs zero. Roman and Nashville are alternative chord displays, not two distinct eligible mechanisms that must both run. These results show a conditional overhead and an optimized control, not an inevitable penalty for having several options. Both architectures can use the same dispatcher when display choice is requested. A structural correction eliminates the corrective dispatch only if the decision had no independent purpose.

The seven diatonic modes give 3 major-third and 4 minor-third cases. All seven modal pitch-class profiles are distinct. The two buckets alone cannot be decoded into all seven identities; Lean formalizes a collision. Under a uniform distribution over the seven modes the initial entropy is log2(7) = 2.80735 bits; conditional entropy after bucket recognition is (3/7)log2(3)+(4/7)log2(4) = 1.82213 bits. This is information uncertainty, not learning effort or a claim that staged recognition is pedagogically inferior. Context plus a shared root pattern also permits both Roman and permanent relative encodings to use 4 pattern + 12 orientation slots instead of 48 explicit roots; only the stipulated root and orientation information is compared. Registered voicing, rhythm, spelling and construction are not inferred from these slots.

## Next proof priorities

1. v0.51: extend coverage to conditional and joint masks, prove/verify actual implementation-specific zero-overhead bounds; quantify weighted operation and coordination ledgers without double-counting.
2. v0.52: executable matched Roman/Nashville/solfege experiments across collection and home changes; give conventional controls shared views and optimized selection.
3. v0.53: six-based minor, major/minor abstraction and exact seven-mode knowledge recovery; compare against de Clercq's actual conventions.
4. v0.54–55: construction shorthand, geometry, shared context, spelling, direct pitch space; retain all independent useful compression.
5. v0.56–57: formal rule/dependency inventories, complete cumulative reconciliation and adversarial portability. Do not infer universal dominance from the coverage bound alone.
6. v0.58: reassess intrinsic efficiency before adoption analysis; version numbers are provisional.

## External foundations (not endorsements)

- Trevor de Clercq (2021), *The Logic of Six-Based Minor for Harmonic Analyses of Popular Music*, Music Theory Online 27(4). https://mtosmt.org/issues/mto.21.27.4/mto.21.27.4.de_clercq.html . Relevant to preserving relative tonal labels and Nashville usage; our all-seven-point proposal and cost hypotheses are distinct.
- Leni Aniva and Claire Wang (2026), *Prismriver: Formalization of Music Theory and Algorithmic Composition in Lean 4*. https://arxiv.org/abs/2606.19936 ; workshop https://icfp26.sigplan.org/details/farm-2026-papers/7/Prismriver-Formalization-of-Music-Theory-and-Algorithmic-Composition-in-Lean-4 . Independent precedent for formal music representation; no external software benchmark yet.
- University of Puget Sound, *Music Theory for the 21st-Century Classroom*, Roman Numeral Chord Symbols. https://musictheory.pugetsound.edu/mt21c/RomanNumeralChordSymbols.html . Reference for conventional root numbering and transposition use.

These sources provide precedent, not proof of our numerical comparisons. Full related-work/citation infrastructure remains planned separately.
