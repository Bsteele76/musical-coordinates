# Musical Coordinates v1.02 — Knowledge acquisition and curriculum optimization

Baseline: verified v1.01 commit `f2b7cb1` (author's workflow screenshot). The v1.00 platform version and citation remain frozen. This supplement introduces a candidate instructional-order optimizer, not a new mathematical architecture or an empirical study.

## Objective

Keep all 50 competencies, 95 prerequisite links and 12 milestones from v1.01. For fixed acquisition costs and a candidate topological ordering, milestone readiness is the maximum completion cost of its prerequisites. Normalize five educational group weights and divide each weight equally across that group's milestones. Minimize the weighted readiness cost J = sum(w_m C_m). For total cost T, integrated milestone readiness over [0,T] equals T - J. This is a mathematical identity about the model, not a measurement of how much knowledge a learner possesses.

The five groups are foundation, practical/auditory readiness, integrated musical applications (a proxy for access to reusable competencies, not an independent information-overlap metric), interdisciplinary transfer and conventional literacy. Geographical continuity is an instructional design condition, not a separate measured outcome. The optimizer uses three assumed track-cost scenarios and three preset priority profiles; the web interface permits custom weights. The search includes all three v1.01 baselines, 1,500 seeded randomized topological candidates per saved case, and up to ten passes of adjacent-swap improvement. No global-optimality guarantee.

Optional early-practice guard: first echo no later than the task-first baseline plus 3 units, performed phrase no later than the task-first baseline plus 6 units. These are modeling choices, not validated thresholds. Optional review budget adds one unit between blocks of five completed competencies, excluding the last block; no forgetting or learning gain is modeled. All settings retain exactly the same learning objectives.

## Selected results (balanced weights, equal acquisition costs)

| Schedule | Weighted readiness cost | First echo | Performed phrase | Mathematical map | General transfer |
|---|---:|---:|---:|---:|---:|
| Task-first | 36.64 | 5 | 8 | 45 | 50 |
| Integrated | 24.11 | 16 | 26 | 12 | 44 |
| Foundation-first | 23.71 | 16 | 26 | 12 | 39 |
| Best found, unguarded | 22.23 | 6 | 24 | 15 | 17 |
| Best found, guarded | 24.20 | 4 | 12 | 22 | 23 |

The integrated and foundation-first baselines are ineligible under the early-practice guard, which has deadlines 8 and 14 respectively. The guarded order costs 2.0 more weighted readiness units than the unguarded order, but offers early practical milestones. It does not dominate every baseline on every milestone. All orders cost 50 units in this scenario. With nine review units, the total is 59. Do not equate these units with hours or human learning time.

## Prerequisite audit and implementation

Fifteen of the 95 direct links are transitively redundant. The Python reference verifies that removing these links preserves the complete transitive closure; the source graph has not been modified. All other links are provisional instructional hypotheses, not automatically necessary cognitive prerequisites. Early exploration is compatible with later formal mastery. For example, musical imitation can precede the definition of registered pitch; the existing integrated melodic representation objective still requires registration and echo. Revise objectives before relaxing substantive links.

- `docs/research/v102/`: accessible controls, milestone table, cumulative step curves, full teaching order, filter and local JSON export; method page.
- `docs/research/v102/report.cjs`: deterministic reproduction of 18 factorial cases and one review-budget case.
- `results/curriculum_optimizer_v1_02.json`: saved settings, three baseline orders and best order per case, scores, candidate counts and redundancy audit.
- `benchmark/curriculum_optimizer_v1_02.py`: independent evaluator for the 76 saved orders; validates prerequisites, completion, score, area via discrete summation, guard eligibility and baseline comparisons.

Run `node docs/research/v102/report.cjs`, `python benchmark/curriculum_optimizer_v1_02.py`, `node --test integration/model/*.test.js`, and the existing Python/browser test discovery. See the QA file for local scope. GitHub Actions verification is pending for v1.02. The original v1.01 files are unchanged except the homepage, research hub and README navigation additions. No Lean declarations added, no independent instructional review or human outcomes claimed.
