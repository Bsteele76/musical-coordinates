# Intrinsic quantitative evidence — v0.49

These figures are measurements of the named procedures, not a pooled experiment. Lower is better only within a matched task and metric. Percentages compare the specified baseline to the specified alternative; different baselines, workload distributions, units and required outputs prevent pooling. Source paths are relative to the existing repository. The v0.48 data were independently reaggregated from all 11,656 CSV rows in this release; earlier rows below were extracted from recovered benchmark summaries and documentation.

| Version | Metric and matched comparison | Baseline | Alternative | Reduction / interpretation |
|---|---|---:|---:|---|
| .39 | Arithmetic units, direct ordinal vs native signed (135 cases) | 11,740 | 5,870 | 50%; signs/validation excluded |
| .39 | Arithmetic units, uniform-direction batch vs native signed (35 cases) | 1,074 | 1,044 | 2.79%; batch shortcut narrows gap |
| .40 | Materialized point rewrites, eager vs permanent (96 cases) | 13,376 | 0 | 100% of writes; lazy ordinal also zero |
| .40 | Summed map entries, seven modal tables vs permanent map | 6,384 | 912 | 85.71% of materialized entries; not unique stored facts or cognition |
| .41 | Registered magnitude label vocabulary, 0–12 | 26 | 13 | 50% fewer labels; extra spelling is meaningful if requested |
| .41 | Encoding lookups, preferred traditional vs short/long | 13 | 13 | tie |
| .41 | Characters, distance-only preferred vs short/long | 26 | 23 | 11.54%; semitone numeric control uses 16 |
| .41 | Characters, spelling-required conventional vs separate fields | 52 | 98 | separate-field representation longer; shared display .46 restores 52 |
| .42 | Conversions, final output | 16,320 | 768 | 95.29% of conversions |
| .42 | Conversions, all outputs | 16,320 | 8,544 | 47.65% of conversions |
| .43 | Conversions, declared queries, fixed star vs dual cache | 11,784 | 3,384 | 71.28%; adjustments 7,440 vs 9,360 |
| .43 | Conversions, all states, fixed star vs dual cache | 36,168 | 6,816 | 81.16%; adjustments 7,440 vs 14,784 |
| .44 | Numeric transmission characters, absolute vs contextual | 32,340 | 27,720 | 14.29%; equal headers and declared context |
| .44 | Opposite-frame derivations, 8 rounds, uncached vs retained | 59,136 | 7,392 | 87.5%; cache reads/writes extra |
| .45 | Logical units, A vs D (1,152 cases) | 76,896 | 37,872 | 50.75%; separable base model |
| .46 | Functional view derivations, optimized traditional vs coordinate cache | 1,628 | 1,628 | tie; common mechanism |
| .46 | Physical template arithmetic operations, 360 tasks | 3,744 | 3,744 | tie; common geometry |
| .46 | Characters, compact display with required spelling | 52 | 52 | tie; shared compact display |
| .47 | Logical units, A vs D (2,880 cases) | 169,272 | 114,480 | 32.37%; full observation contract |
| .48 | Logical units, matched optimized (2,914 cases) | 135,195 | 112,986 | 16.43%; finite policy family |
| .48 | Logical units, matched optimized, 24 passage variants | 1,584 | 1,208 | 23.74%; two reductions and one original example |

## Strongest comparison: revised v0.48

| Workload group | Cases | A optimized | D optimized | Savings | Reduction | D wins / ties / losses |
|---|---:|---:|---:|---:|---:|---|
| Synthetic | 2,880 | 132,372 | 110,556 | 21,816 | 16.4808% | 1,584 / 1,296 / 0 |
| Passage | 24 | 1,584 | 1,208 | 376 | 23.7374% | 24 / 0 / 0 |
| Adversarial | 10 | 1,239 | 1,222 | 17 | 1.3721% | 5 / 5 / 0 |
| All | 2,914 | 135,195 | 112,986 | 22,209 | 16.4274% | 1,613 / 1,301 / 0 |

A source-only optimization beats fixed D in 296 cases (288 synthetic, 8 stress). Matched optimized profiles tie or favor D in the census. Fixed A totals 173,813; fixed D 117,140. No legacy fee is present in these rows. Costs include the modeled cache resources; offline optimization search excluded. The comparison uses equivalent native operands and observations, not translation of a legacy corpus. Migration is in `results/adoption_appendix/`, deliberately not included in the table.

## Source map

| Version | Existing evidence source |
|---|---|
| .39 | `results/single_plane_distance_v0_39.json` |
| .40 | `results/permanent_point_identity_v0_40.json` |
| .41 | `results/measurement_selection_v0_41.json` |
| .42 | `results/reference_frame_locality_v0_42.json` (sum across both directions for each output contract) |
| .43 | `results/collection_transitions_v0_43.json` |
| .44 | `results/context_transmission_v0_44.csv`, `.json`; `docs/CONTEXT_TRANSMISSION_v0_44.md` |
| .45 | `results/architecture_interaction_v0_45.json` |
| .46 | `results/shared_shortcuts_v0_46.json` |
| .47 | `results/architectural_dominance_v0_47.json` |
| .48 | `results/adversarial_audit_v0_48.csv`, `.json`; `docs/ADVERSARIAL_AUDIT_v0_48.md` |

## Phase II measurement priorities

1. Preserve required musical information before counting costs.
2. Separate primitive mathematical arithmetic, reference-frame switches, coordinate updates, label selection, reads/writes, storage, rule inventories and transmission lengths.
3. Include matched best-known controls, native setup costs and optimizer search/selection if they are part of the workload. Distinguish offline compilation from online execution.
4. Expand to full registered multi-voice chord and melodic tasks with explicit rhythm/context contracts and representative passages, not just transposed copies of two reductions.
5. Report distributions, ties, losses, worst/best cases and sensitivity to weights; do not report one universal efficiency percentage. Study education with separate empirical methods.
