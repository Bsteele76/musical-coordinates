# v0.71 — Beginning versus experienced musicians

**Phase III: comparative adoption economics.** Baseline: v0.70 repair 02, commit `64544ab` (successful Lean/Python and Pages workflows reported by the maintainer). This additive release leaves v0.70 and the public v0.68 publication unchanged.

## Question and boundary

A beginner needs instruction regardless of which language is selected. The economic comparison is therefore the difference in *future* acquisition requirements, not the entire cost of learning a new architecture. An experienced musician has already paid historical acquisition costs; those costs are sunk. The capabilities acquired can reduce the future costs of either alternative. No assumption is made that the musician must relearn music. Conversely, a common mathematical relationship does not guarantee that a person already knows how to use the new interface.

The model uses the declared v0.66 prerequisite graphs, not an independently validated minimum curriculum, empirical time estimates, or a claim that knowledge transfers automatically. It retains the same future eight competency targets and information contract for both alternatives. The "experienced" cohort means someone who has mastered all eight *modeled* competencies in the starting curriculum, not every skill of a real expert musician.

## Reproducible method

`benchmark/cohort_economics_v0_71.py` imports the v0.66 prerequisite-closure implementation and the v0.69 exact annuity implementation. For each profile it computes a complete requirement set R and an already-acquired set K, then computes remaining entries as R minus K. No past spending is charged again. The existing architecture retains all acquired entries. The prospective architecture receives shared-entry credit under the semantic policy or only domain-entry credit under a deliberately conservative domain-only stress policy. An equivalent-foundation control retains identical knowledge under both policies; there is no artificial forgetting when the foundation is unchanged. Routes are namespaced by originating profile because identical task names do not establish identical routing semantics. This is a conservative choice, not a measured barrier. Different lessons are weighted by their declared category, not their length or difficulty. The coarse version merges inverse operations according to v0.66.

Three matched comparisons:

- preselected specialized versus native preselected (both receive externally supplied choices);
- shared specialized rules versus native with routing where required;
- equivalent foundation versus itself (control; no assumed inherent gain).

The third comparison is an architectural tie in acquisition requirements, not a real trial of different surface vocabularies. The main scenario grid still varies hypothetical recurring gains for that control; nonzero gains in those rows are externally stipulated counterfactuals, not credited to a change of identical mathematics. For an equivalent architecture with no extra recurring gains and positive setup or compatibility cost, adoption cannot win.

Five nested starting competency sets: none, melody, melody+construction+harmony, those three plus guitar/staff/modal, and all eight. Prior learning is modeled as mastery of the prerequisite closure, without forgetting. The 256-subset census independently evaluates every possible prior task set, not just these selected nested cohorts.

Both alternatives have the same necessary musical targets. Exact common costs are omitted from both economic ledgers because they cancel. Let S and A be the costs of the respective future learning sets, M the additional adoption setup, G the recurring savings (excluding initial acquisition and compatibility), C the extra recurring compatibility burden and Q the discounted end-of-period annuity. The initial incremental cost is A + M - S, which may be negative. Net benefit is S - A - M + Q(G - C); adoption is strictly preferred if positive. Break-even requires G - C >= (A+M-S)/Q when Q is positive. The initial difference may favor adoption even without recurring gains; negative recurring gains can reverse that initial advantage. G and C are hypothetical commensurate cost units; no mapping from prerequisite counts to dollars or human learning time is asserted. Do not count the same acquisition saving again in G. Maintenance differences can be included in C or subtracted from G once, not both. No cohort-specific horizon or network burden is assumed automatically. No terminal value, uncertain future costs, partial adoption dynamics or empirical network effects are estimated here.

The economic grid uses 3 comparisons × 2 contracts × 2 granularities × 5 prior cohorts × 2 transfer policies × 2 weighting schemes = 240 acquisition cases, crossed with 2 setup levels (0,4), 2 horizons (12,60), 3 recurring gains (0,1,3), 2 additional compatibility levels (0,2), and 2 monthly discount rates (0,1%) = 11,520 scenarios. The domain-expensive weighting assigns domain entries five units and other entries one unit; the equal scheme assigns one each. The separate subset grid uses 3 × 2 × 2 × 2 × 256 = 6,144 cases with equal entry weights. All are exhaustive within these declared grids, not representative samples or probabilities.

## Results

Fine-grained matched preselected comparison, equal weights, semantic transfer:

| Prior competency | Local stay / adopt | External stay / adopt |
|---|---:|---:|
| None | 33 / 30 | 33 / 31 |
| Melody | 21 / 21 | 21 / 21 |
| Three subjects | 12 / 12 | 12 / 12 |
| Six subjects | 6 / 6 | 6 / 6 |
| All eight | 0 / 0 | 0 / 0 |

The beginner's modeled local acquisition advantage is three entries (one when grouped); the grouped external contract ties even for a beginner. In the matched fine local subset census, the unified architecture has lower remaining acquisition counts in 56 of 256 prior task subsets and ties in 200. For fine external these counts are also 56 and 200; for coarse local they are 32 and 224; for coarse external every subset ties. These are comparisons of prior-knowledge subsets with **all eight future goals**, not the partial future curriculum subsets investigated in v0.67.

Conservative domain-only transfer, matched local fine: prior melody 21 / 28; prior three subjects 12 / 24; prior six subjects 6 / 19; prior all eight 0 / 13. These are deliberately pessimistic bounds within the declared policy, not actual retraining estimates. The equivalent-foundation control ties across every prior cohort and contract with zero setup and recurring differential.

Shared-rule local curriculum: beginner 40 / 30, all-eight experienced 0 / 0. Shared-rule external curriculum: beginner 40 / 37, all-eight experienced 0 / 6, because six required output routes are treated as new associations. This shows how matched external outputs may impose real remaining interoperability learning, even where the core transfers.

Example, fine local preselected, equal weights, four-unit setup, 60 months, no discount, one unit monthly recurring gain and zero additional compatibility: beginner initial incremental cost 1 and cumulative benefit 59; experienced semantic transfer cost 4 and benefit 56; experienced domain-only cost 17 and benefit 43. If monthly compatibility becomes 2, net benefit in those three cases becomes -61, -64 and -77 respectively. The same economic environment need not make adoption attractive for every starting position.

Across the selected 11,520 scenarios: 5,600 favor adoption, 5,368 favor staying, 552 tie. These counts depend on the chosen grid and are not estimated adoption rates. A separate CSV reports the full breakdown.

## Formal scope

`MusicalCoordinates/CohortEconomics.lean` states 12 theorem candidates about finite-set novelty, monotonic reuse, requirement inclusion, incremental reconciliation, sunk-cost cancellation, break-even, transfer, unequal prior acquisition savings and the equivalent-foundation boundary. The finite-set statements are generic; they do not prove that the declared curriculum is minimal or that learners have mastered its entries. Lean verification must occur in GitHub Actions.

## Interpretation and next steps

For a beginning musician, compare alternative educational investments. For an experienced musician, compare only remaining learning, additional setup and future operating costs. The historical cost of learning the established system does not justify either staying or switching, but the knowledge and connections already acquired are economically relevant. The v0.70 network burden can be inserted into the recurring ledger without double-counting compatibility. Real adoption costs, transfer rates, horizons and preferences require measurement.

v0.72 will investigate deterministic and AI-assisted interoperability, including ambiguity and verification. v0.73 will investigate human–computer semantic alignment and innovation costs. These potential savings must be measured separately and reconciled against existing intrinsic, integration and compatibility ledgers.

## Sources within the project

- v0.66: `docs/CURRICULUM_EFFICIENCY_v0_66.md`, `benchmark/curriculum_efficiency_v0_66.py`
- v0.67: consolidated educational efficiency assessment (prior task subset distinction)
- v0.69: `benchmark/migration_economics_v0_69.py`
- v0.70: `docs/NETWORK_COMPATIBILITY_v0_70.md`, verified repaired module

No new external empirical claims or cost data are introduced in this release.
