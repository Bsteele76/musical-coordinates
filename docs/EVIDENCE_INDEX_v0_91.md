# Claim-level evidence index

**v0.91 · 25 scoped entries.** Links pin the existing source checkpoint `23b8347`; theorem links point to declaration lines in the reconstructed baseline. This is a curated index, not a complete inventory or independent proof certification.

Formal = theorem under its hypotheses; finite model = computed result under a declared contract; prototype/draft/design = untested educational or software work. Successful CI is author-reported from the screenshot, not independent replication.

## F01 — Formal

An invariant distinguishing key factors through permanent identity.

**Scope:** Requires invariance under both contexts and injectivity at fixed context; not a unique storage format.

- [MusicalCoordinates.V78.invariant_key_factors](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/ArchitecturalNecessity.lean#L10)
- [MusicalCoordinates.V78.invariant_key_exact](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/ArchitecturalNecessity.lean#L19)

## F02 — Formal

Ordinal-only and absolute-only keys cannot recover invariant relative identity under unrestricted changing contexts.

**Scope:** Context-complete codecs do recover identity; fixed context is a counterexample to an unrestricted inefficiency claim.

- [MusicalCoordinates.V85.ordinal_only_not_point_key](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/RepresentationalInvariance.lean#L10)
- [MusicalCoordinates.V85.star_only_not_point_key](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/RepresentationalInvariance.lean#L24)
- [MusicalCoordinates.V85.ordinal_overlay_recover](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/RepresentationalInvariance.lean#L41)
- [MusicalCoordinates.V85.star_overlay_recover](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/RepresentationalInvariance.lean#L46)

## F03 — Formal

Calibrated additive displacement is endpoint subtraction.

**Scope:** Assumes additive composition and the given calibration; inclusive labels can encode distance via a different law.

- [MusicalCoordinates.V78.calibrated_distance_unique](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/ArchitecturalNecessity.lean#L71)
- [MusicalCoordinates.V78.positive_label_composition](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/ArchitecturalNecessity.lean#L86)

## F04 — Formal

Local registered distance cancels absolute alignment.

**Scope:** Common alignment only; cross-frame operations need the difference of alignments.

- [MusicalCoordinates.V77.local_distance](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/GenerativeGeometry.lean#L55)
- [MusicalCoordinates.V77.cross_frame_distance](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/GenerativeGeometry.lean#L59)
- [MusicalCoordinates.V77.align_once](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/GenerativeGeometry.lean#L51)

## F05 — Formal

The lattice generates registered pitches; translations add u+5v.

**Scope:** Redundant presentation, not independent pitch dimensions.

- [MusicalCoordinates.V84.horizontal_register](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/UniversalPitchGeography.lean#L14)
- [MusicalCoordinates.V84.vertical_register](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/UniversalPitchGeography.lean#L19)
- [MusicalCoordinates.V84.translated_alignment](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/UniversalPitchGeography.lean#L24)
- [MusicalCoordinates.V84.same_pitch_alias](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/UniversalPitchGeography.lean#L29)

## F06 — Formal

Only undirected constant axes 1 and 5 independently traverse all twelve classes.

**Scope:** Conditional on two distinct full-cycle axes in 12-TET, not shortest-path or learning optimality.

- [MusicalCoordinates.V84.full_cycle_axes](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/UniversalPitchGeography.lean#L10)

## F07 — Formal

A task answer is recoverable from a view exactly when it is constant on view fibers.

**Scope:** Sufficiency is task-specific, not a statement of mental effort.

- [MusicalCoordinates.V79.sufficient_iff_fibers](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/TaskInformationSufficiency.lean#L25)
- [MusicalCoordinates.V79.class_pair_insufficient_for_registered_distance](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/TaskInformationSufficiency.lean#L103)

## F08 — Formal

Changing camera or modal home can preserve source pitch data.

**Scope:** No claim that panning or attention is free.

- [MusicalCoordinates.V80.camera_source_unchanged](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/SelectiveVisualization.lean#L37)
- [MusicalCoordinates.V80.rehome_pitch_invariant](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/SelectiveVisualization.lean#L87)
- [MusicalCoordinates.V80.local_distance_without_stars](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/SelectiveVisualization.lean#L93)

## F09 — Formal

Known and additional facts partition a required set.

**Scope:** Requires stable fact identity and valid retained information.

- [MusicalCoordinates.V86.marginal_partition](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/KnowledgeAcquisition.lean#L8)
- [MusicalCoordinates.V86.pooled_le_private](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/KnowledgeAcquisition.lean#L14)

## F10 — Formal

Cost comparison depends on setup, work and overhead.

**Scope:** Declared scalar costs; no empirically calibrated weights.

- [MusicalCoordinates.V82.reuse_break_even](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/WorkflowStrategyCosts.lean#L22)
- [MusicalCoordinates.V82.setup_break_even](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/WorkflowStrategyCosts.lean#L25)
- [MusicalCoordinates.V82.cache_break_even](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/WorkflowStrategyCosts.lean#L28)

## F11 — Formal

Scoped compatibility maps invert when supplied context; economic break-even is conditional.

**Scope:** Does not show asymmetry of human learning.

- [MusicalCoordinates.V87.alignment_roundtrip](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/CurriculumEconomics.lean#L18)
- [MusicalCoordinates.V87.home_roundtrip](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/CurriculumEconomics.lean#L22)
- [MusicalCoordinates.V87.compatibility_break_even](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/CurriculumEconomics.lean#L26)

## F12 — Formal

Shared signed differences, translations, cyclic shifts and registered quotient/remainder are exact.

**Scope:** Only the specified operations, not literal equivalence of music, history or astronomy.

- [MusicalCoordinates.V88.translation_preserves_difference](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/InterdisciplinaryOverlap.lean#L10)
- [MusicalCoordinates.V88.cyclic_shift_composition](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/InterdisciplinaryOverlap.lean#L16)
- [MusicalCoordinates.V88.quotient_remainder_register](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/InterdisciplinaryOverlap.lean#L23)
- [MusicalCoordinates.V88.historical_cross_epoch_adjustment](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/MusicalCoordinates/InterdisciplinaryOverlap.lean#L46)

## M01 — Finite model

Selective exposure: 30.37% fewer field occurrences with 29,673 correct outputs.

**Scope:** Declared field exposure ledger, not time.

- [benchmark/selective_visualization_v0_80.py](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/benchmark/selective_visualization_v0_80.py)
- [results/selective_visualization_v0_80.json](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/results/selective_visualization_v0_80.json)
- [docs/SELECTIVE_VISUALIZATION_v0_80.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/SELECTIVE_VISUALIZATION_v0_80.md)

## M02 — Finite model

Retention: 49.73% fewer field acquisitions versus isolated tasks.

**Scope:** Available to all retained controls with the same field requirements.

- [benchmark/shared_task_information_v0_81.py](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/benchmark/shared_task_information_v0_81.py)
- [results/shared_task_information_v0_81.json](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/results/shared_task_information_v0_81.json)
- [docs/SHARED_TASK_INFORMATION_v0_81.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/SHARED_TASK_INFORMATION_v0_81.md)

## M03 — Finite model

Component reuse reduces arithmetic 54,288→33,792 but increases equal-weight cost 126,864→151,728 in the stated static workflow.

**Scope:** Cost weights can reverse winner; no universal dominance.

- [benchmark/workflow_strategy_v0_82.py](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/benchmark/workflow_strategy_v0_82.py)
- [results/workflow_strategy_v0_82.json](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/results/workflow_strategy_v0_82.json)
- [docs/WORKFLOW_STRATEGY_COSTS_v0_82.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/WORKFLOW_STRATEGY_COSTS_v0_82.md)

## M04 — Finite model

The unweighted class graph {2,3} has mean path length 1.5 versus 1.667 for {1,5}.

**Scope:** All 15 axis pairs; includes zero-distance destination, not visual complexity.

- [benchmark/universal_geometry_v0_84.py](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/benchmark/universal_geometry_v0_84.py)
- [results/universal_geometry_v0_84.json](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/results/universal_geometry_v0_84.json)
- [docs/CONSOLIDATED_THESIS_v0_84.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/CONSOLIDATED_THESIS_v0_84.md)

## M05 — Finite model

Static patchwork preserves 19,152/107,604 shared occurrences; invariant key preserves all.

**Scope:** Typed-key contract; fixed-context common charts and convergent core can tie. Cache can avoid all online codec work.

- [benchmark/representational_invariance_v0_85.py](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/benchmark/representational_invariance_v0_85.py)
- [results/representational_invariance_v0_85.json](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/results/representational_invariance_v0_85.json)
- [docs/REPRESENTATIONAL_INVARIANCE_v0_85.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/REPRESENTATIONAL_INVARIANCE_v0_85.md)

## M06 — Finite model

Materialized records: 4,312 private, 1,953 native pooled, 325 canonical; both generators require zero precomputed answers.

**Scope:** Record counts not minimum information or human learning costs.

- [benchmark/knowledge_acquisition_v0_86.py](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/benchmark/knowledge_acquisition_v0_86.py)
- [results/knowledge_acquisition_v0_86.json](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/results/knowledge_acquisition_v0_86.json)
- [docs/KNOWLEDGE_ACQUISITION_v0_86.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/KNOWLEDGE_ACQUISITION_v0_86.md)

## M07 — Finite model

Matched schedules: all math-ready at 8 vs 16, first conventional communication at 10 vs 6; balanced tie 177.

**Scope:** 22 equal-cost bundles; fixed sequencing policy and selected prerequisites.

- [benchmark/curriculum_economics_v0_87.py](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/benchmark/curriculum_economics_v0_87.py)
- [results/curriculum_economics_v0_87.json](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/results/curriculum_economics_v0_87.json)
- [docs/CURRICULUM_ECONOMICS_v0_87.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/CURRICULUM_ECONOMICS_v0_87.md)

## M08 — Finite model

Six scoped subjects: 52 separate vs 26 shared-core units.

**Scope:** Perfect reuse, equal costs, zero bridge overhead; not measured transfer.

- [benchmark/interdisciplinary_overlap_v0_88.py](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/benchmark/interdisciplinary_overlap_v0_88.py)
- [results/interdisciplinary_overlap_v0_88.json](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/results/interdisciplinary_overlap_v0_88.json)
- [docs/INTERDISCIPLINARY_OVERLAP_v0_88.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/INTERDISCIPLINARY_OVERLAP_v0_88.md)

## M09 — Finite model

Expanded representation audit: 3,257 state occurrences; enriched labels can remove ambiguity and pitch-only encoding may omit spelling.

**Scope:** Bounded input/output contracts; full historical date and directed cyclic pitch-distance controls.

- [benchmark/educational_barriers_v0_88.py](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/benchmark/educational_barriers_v0_88.py)
- [results/educational_barriers_v0_88.json](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/results/educational_barriers_v0_88.json)
- [docs/INTERDISCIPLINARY_OVERLAP_v0_88.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/INTERDISCIPLINARY_OVERLAP_v0_88.md)

## P01 — Design hypothesis

Stable geography may aid acquisition, retention and generalization.

**Scope:** Targeted external research motivates experiment; no effect estimate or human outcomes.

- [docs/COGNITIVE_EVIDENCE_v0_83.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/COGNITIVE_EVIDENCE_v0_83.md)
- [results/cognitive_evidence_register_v0_83.csv](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/results/cognitive_evidence_register_v0_83.csv)
- [docs/COGNITIVE_EXPERIMENT_PROTOCOL_v0_83.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/COGNITIVE_EXPERIMENT_PROTOCOL_v0_83.md)

## P02 — Prototype

Four instructional conditions and common candidate forms with exploratory transfer questions.

**Scope:** Self-paced adult demonstration, not validated assessment or causal experiment.

- [docs/LEARNING_LAB_v0_89.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/LEARNING_LAB_v0_89.md)
- [docs/research/v089/lab-core.js](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/research/v089/lab-core.js)
- [integration/model/learning_lab.test.js](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/integration/model/learning_lab.test.js)

## P03 — Draft protocol

Adult feasibility design, synthetic allocation, fixed-context transitions and missing-score bounds.

**Scope:** No ethics approval, recruitment, participants or efficacy estimate; later independent review required.

- [docs/PILOT_PROTOCOL_v0_90.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/PILOT_PROTOCOL_v0_90.md)
- [docs/research/v090/pilot-core.js](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/research/v090/pilot-core.js)
- [integration/model/pilot_protocol.test.js](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/integration/model/pilot_protocol.test.js)

## P04 — Design hypothesis

Foundation-first and cross-subject instruction may improve lifetime acquisition and transfer.

**Scope:** Separate controlled studies needed; school-age outcomes untested.

- [docs/CURRICULUM_ECONOMICS_v0_87.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/CURRICULUM_ECONOMICS_v0_87.md)
- [docs/INTERDISCIPLINARY_OVERLAP_v0_88.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/INTERDISCIPLINARY_OVERLAP_v0_88.md)
- [docs/PILOT_PROTOCOL_v0_90.md](https://github.com/Bsteele76/musical-coordinates/blob/23b8347/docs/PILOT_PROTOCOL_v0_90.md)

[Main thesis](CONSOLIDATED_THESIS_v0_91.md) · [Adversarial review](ADVERSARIAL_REVIEW_v0_91.md) · [Education guide](EDUCATIONAL_RESEARCH_GUIDE_v0_91.md).
