# v0.64 — Mathematical geography and descriptive knowledge

## Research question

Standardize the geography, not the adjectives. The two architectural problems remain unnecessary ordinalization and unnecessary frame coupling. Descriptive knowledge is not a third architectural problem. The question is whether a stable mathematical foundation makes equivalent classifications and annotations easier to attach and reuse, without denying the value of specialized musical terminology.

Separate the following information contracts:

1. **Measurement**: registered points, signed displacement, declared orientation and modal home, exact construction. A term such as a distance or a chord-quality name may encode information already determined by this data. If exact written spelling is required, retain that additional coordinate (v0.62); a semitone count alone does not recover every interval name.
2. **Deterministic classification**: a function of explicitly supplied musical data and a specified rule. The rule itself is knowledge; the label is derivable given the rule and all its inputs. Derivability is not a claim that the label is useless or that it costs nothing to compute.
3. **Contextual analytical description**: may depend on inversion, temporal relations, tonal home, style, or other explicitly retained context. Harmonic function is not in general a function of root distance alone. v0.63 supplies only bounded classroom examples and mechanical rotations of a partition, not a general tonal-analysis engine.
4. **Independent annotation**: author- or listener-supplied description. Preserve it as data when required. No claim that geometry determines emotional response, or that the same word has the same meaning across every context.

The same word (e.g. dominant) may name a degree, a chord construction or a contextual function. This is a distinction between information types, not an attempt to abolish vocabulary.

## Formal model

If E encodes geometry/context G and D(E(g)) = g, then any classifier f on G can be transported as f ∘ D, yielding f(D(E(g))) = f(g). For independent annotation a, preserve the triple (g, f(g), a). The classifier can depend on a larger G than sounding pitch or root. If a projection identifies two states which f distinguishes, no decoder/classifier using only that projection can reproduce f on both. A classifier may of course factor through a smaller projection if it is constant on that projection's fibres. The new Lean module proves the transport and obstruction statements, stable attachment and home-key changes, v0.63 context counterexamples, nonnegative weighted monotonicity and a cache break-even equivalence. They do not prove that classifier execution is cheaper merely because it is portable.

## Synthetic cross-domain experiment

Source dependencies: `benchmark/remedy_knowledge_v0_57.py` (the actual previously tested numeric codecs) and `benchmark/harmonic_function_v0_63.py` (the actual triad and bounded function rules). The 7,056 geometry/context states cross 12 orientations, 7 roots, 7 homes, 3 signed displacements (-4,0,7), 2 inversions (0,2), and 2 successor choices (home and four continental steps from home). Each is paired with two independent author annotations, yielding 14,112 sessions per profile/contract. Four task probes (melody, harmony, construction, instrument) each ask for the identical descriptor bundle: displacement, exact root-position triad offsets, default four-bucket role, contextual role, plus permanent identity and annotation. They are deliberately repeated queries, not realistic complete notation, playing or listening tasks. Inversion is a context input to the role rule; the triad-offset descriptor is explicitly root-position. No human emotional inference is attempted.

Numeric task views: collection/signed, tonic/inclusive, absolute/inclusive, absolute/signed. Point values are local semitone offsets; these are not literal Roman numeral or staff grammars. Each forced profile materializes its prescribed view and decodes it to the common input before applying the same classifiers. Native and conventional-local retain the same input; their implementations tie by design. Under the required-view contract, all profiles also output the identical prescribed numeric message; retained profiles encode once and do not decode a message they did not use as their resident state. Forced profiles use the same round-trip input to the classifier even when output is requested. The optimized alternative is to retain the common input (not a claim all existing musicians are forced to round-trip). Both forced and retained policies can use identical per-session cache; one cache entry is reset each session. Cache key includes all classifier inputs and excludes annotation because it is carried separately. All output observations checked against direct retained reference.

14 profile/contract rows: 197,568 profile-sessions, 790,272 profile-task events, excluding additional reference executions. The common descriptor bundle is counted as a single classifier call; its internal computations are not also counted as adapter arithmetic. Cache reads include misses; writes count actual insertions; peak entries are per session, not sum across sessions. The accounting vector contains eight distinct resources. Adapter rule count is a declared inventory of named encode/decode rules with siloed copies by task or shared factoring, plus nonidentity route associations. Common musical classifier rules and underlying domain knowledge are held equal and excluded from this adapter inventory; these are not estimates of minimum knowledge or human memory. Required-view routing is charged equally within relevant profiles.

### Results per 14,112-session local contract

| Profile | Adapter arithmetic | Sign predicates | Classifier calls | Cache reads | Cache writes | Peak entries | Adapter rules | Routes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Siloed | 141120 | 56448 | 56448 | 0 | 0 | 0 | 10 | 3 |
| Factored | 141120 | 56448 | 56448 | 0 | 0 | 0 | 6 | 3 |
| Retained (either architecture) | 0 | 0 | 56448 | 0 | 0 | 0 | 0 | 0 |
| Factored cached | 141120 | 56448 | 14112 | 56448 | 14112 | 1 | 6 | 3 |
| Retained cached (either) | 0 | 0 | 14112 | 56448 | 14112 | 1 | 0 | 0 |

Required-view retained profiles additionally need 70,560 arithmetic operations and 28,224 sign predicates, plus three adapter rules and three routes, for the entire contract. Forced profile counts remain unchanged. Zero adapter operations does not mean zero description work. Classification cache lowers calls by 75% at the cost of accesses and storage.

## Attachment transition experiment

Materialize seven stable collection-geography tags (permanent index, next natural step length, root-position triad offsets) keyed either by absolute pitch class, by tonic-relative degree, or by permanent collection point. Enumerate all ordered distinct home-only changes (504), orientation-only changes (924), and simultaneous changes (5,544), for 6,972 transitions. Rebuild actual changed associations and assert exact post-transition map. A tag includes the permanent index, so reassociations are identifiable even when other descriptors coincide. In a materialized tonic-key map all seven keys change under a home change; in a materialized absolute-key map all seven change under an active orientation shift. The permanent map needs no rekeys in any case. A lazy conventional map retaining permanent keys has identical cost by construction. This tests one specified materialized data structure, not a lower bound on every conventional catalog. Map rekey counts are distinct from calculations, and not added to the classifier workflow (different workload). A separate common counter reports legitimate changes of the mechanically rotated four-bucket class. Do not credit these as architectural savings.

| Change | Absolute map rekeys | Tonic map rekeys | Permanent/lazy rekeys | Common function-label changes |
|---|---:|---:|---:|---:|
| Home only | 0 | 3528 | 0 | 3024 |
| Orientation only | 6468 | 0 | 0 | 0 |
| Both | 38808 | 38808 | 0 | 33264 |

## Cost sensitivity and controls

No universal weights are asserted. `descriptive_sensitivity_v0_64.csv` records six explicit hypothetical weighting schemes over adapter arithmetic, adapter sign predicates, classifier calls, cache reads/writes, peak session entries, rule inventory and routing associations. All weights nonnegative; inventory and peak capacity charged once per profile census. Do not sum results across incompatible contracts. `descriptive_pareto_v0_64.csv` tests componentwise weak improvement with at least one strict improvement. Matching cache policies, retained representation is no worse in each measured coordinate (and strictly better in some) than forced factored representation; under weights that ignore these resources the scalar scores can tie. This result is limited to the specified competing algorithms and included resources. A cached forced profile can beat an uncached retained one when classification is expensive: for the local contract with call weight 8, cache read/write and adapter arithmetic/predicate weights 1, costs 381,024 versus 451,584. Matching the cache gives retained 183,456. With equal runtime weights, retained uncached costs 56,448, versus 84,672 cached. Cache choice is a real resource tradeoff, not an architectural feature exclusive to one system. The control profiles share code and tie by design; no claim about independent software performance.

## Interpretation and limitations

The portable classification result is exact if the complete classifier inputs are retained. It is not true for arbitrary lossy projections, nor does it establish all adjectives are derivable from distance. Stable keys reduce rekey work in a materialized relative catalog, not necessarily the cost of actual human knowledge acquisition. Classifier evaluation and caching, required views, contextual reclassification and descriptive annotations remain legitimate work. Cost weights are illustrative rather than empirically estimated. This is a bounded numerical workflow with repeated descriptors, not a representative corpus or an integrated score/ear-training experiment. A stronger future study should use independent tasks and representative passages, independently assess curriculum dependencies, and test human learning/transfer. No publication, migration or network-effect assumptions in this release.

## Reproduction

From repository root with prior benchmark files installed: `python benchmark/descriptive_knowledge_v0_64.py`; `python -m unittest discover -s tests`. CSV and JSON output written to `results/`. Lean compilation via existing GitHub Actions. Prior module imports preserved; no new external dependency. Verified prior checkpoint: v0.63 commit `97d7418` (user-supplied successful Actions screenshot). v0.64 Lean candidates not yet compiled locally.
