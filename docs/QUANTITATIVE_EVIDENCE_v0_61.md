# Quantitative evidence and limitations

These ledgers compare specified operations, storage fields or rule inventories under explicitly defined contracts. Do not aggregate percentages across experiments. A lower count of one resource is not a Pareto result across every resource. The verified source checkpoint reported by the author is `aadc390`.

## Primary architectural tests
| Release and measure | Original | Corrected or matched alternative |
|---|---:|---:|
| v0.39 direct signed inclusive arithmetic | 11,740 | 5,870 |
| v0.39 eligible batch arithmetic | 1,074 | 1,044 |
| v0.40 continental label changes | 294 | 0 |
| v0.40 chromatic label changes | 504 | 0 |
| v0.42 final-output frame conversions | 16,320 | 768 |
| v0.42 all-intermediate frame conversions | 16,320 | 8,544 |
| v0.48 matched logical units, all 2,914 cases | 135,195 | 112,986 |
| v0.48 synthetic subset | 132,372 | 110,556 |
| v0.48 musical-passage subset | 1,584 | 1,208 |
| v0.48 adversarial subset | 1,239 | 1,222 |

The v0.48 total is a 16.43% reduction in counted units, with 1,613 wins, 1,301 ties and no losses in the matched comparison; the optimized original beats fixed coordinates in 296 cases. Materialized labels are not necessarily physical writes. Refer to [v0.59 assessment](https://github.com/Bsteele76/musical-coordinates/blob/aadc390/docs/INTRINSIC_EFFICIENCY_ASSESSMENT_v0_59.md) for original source provenance and detailed contracts.

## Compensation and independent compression
| v0.58, 8,064 events | Value |
|---|---:|
| Explicit baseline | 146,496 |
| Ordinal / identity overhead | 65,184 |
| Frame overhead | 4,032 |
| Gross individual remedy credits | 73,248 |
| Duplicate credits | 4,032 |
| Net correction | 69,216 |
| Fully corrected explicit total | 77,280 |
| Shared-template forced total | 101,472 |
| Shared-template corrected total | 93,408 |
| Template accesses, each template profile | 16,128 |
| Explicit fields | 46,704 |
| Template fields including dictionary | 16,271 |

Explicit and template reductions: 47.25% and 7.95% respectively. The dictionary contains 23 signed patterns and 143 stored fields. It bypasses the same 61,152 ordinal operations targeted by normalization, so do not credit both separately. Fully corrected conventional and native cores tie. The field reduction is separate from arithmetic and lookup counts. [v0.58 report](https://github.com/Bsteele76/musical-coordinates/blob/aadc390/docs/CUMULATIVE_RECONCILIATION_v0_58.md) · [policy totals and evidence](https://github.com/Bsteele76/musical-coordinates/tree/aadc390/results).

## Stateful integration: v0.60
96 starting objects × four orders × two edit modes × two output contracts × seven policies = 10,752 sessions; 16 stages each = 172,032 task executions. Tables below are specific groups of 96 sessions, not all runs combined.

| Local-only interleaved relay | Codec operations | Cache lookups |
|---|---:|---:|
| Forced | 8,704 | 0 |
| Whole-object cache | 2,272 | 1,536 |
| Component cache | 1,184 | 1,920 |
| Optimized menu | 1,152 | 0 |
| Native / conventional retained-local | 0 | 0 |

Forced entry 96, between-task 8,608, within-task and exit zero. Blocked forced relay 4,352 with the same task multiset. Forced edited interleaved 10,624; whole cache 10,624; component cache 7,456; optimized menu 1,536; native / retained-local zero. All edited local profiles perform 1,152 common edit macros. Zero codec operations are not zero musical work.

| Required-view edited interleaving | Codec operations |
|---|---:|
| Forced | 10,624 |
| Component cache | 7,456 |
| Optimized menu | 7,104 |
| Native uncached | 6,336 |
| Native component cache | 4,256 |

In the blocked relay required-view case, forced 4,352 beats uncached native 6,336. Rendering required output is legitimate. Cache hits, writes, peak fields, offline candidate edges and invalidation remain separate. Source: [v0.60 report](https://github.com/Bsteele76/musical-coordinates/blob/aadc390/docs/WORKFLOW_INTEGRATION_v0_60.md), [aggregate CSV](https://github.com/Bsteele76/musical-coordinates/blob/aadc390/results/workflow_totals_v0_60.csv), [full session CSV](https://github.com/Bsteele76/musical-coordinates/blob/aadc390/results/workflow_sessions_v0_60.csv).

## Reproduction and scope
Use the scripts under `benchmark/` and tests under `tests/` at the verified checkpoint. With the project's Lean toolchain and Mathlib available, run `lake build` and the repository's CI verification; follow the workflow's exact commands. The prior local QA reports 314 available Python tests passed (`python -m unittest discover -s tests` in the recovered regression workspace); a complete historical suite could require additional dependencies. v0.59 recalculated 11,656 v0.48 CSV rows and 64 v0.58 policy aggregates. v0.61 is a publication update only; it has not independently rerun all benchmark suites or compiled Lean. See the archived results and new source inventory. No human-time, adoption-economics or representative-population estimates have been established.
