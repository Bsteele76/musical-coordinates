# Musical Coordinates — Intrinsic Architectural Efficiency

**Research consolidation v0.49 | Baseline: v0.48, commit `ff92de8` | Phase I: establish; Phase II: quantify; Phase III: deferred.**

This document consolidates the three-stage mathematical argument. It is a research report, not a claim that every traditional musical representation is inferior, a measured study of cognition, or an adoption forecast. The formal source of the central result is `MusicalCoordinates/ArchitecturalDominance.lean`, verified in the reported v0.47 GitHub workflow. The adversarial extension is `AdversarialAudit.lean`, verified in the reported revised v0.48 workflow. This release introduces no new Lean theorem and changes no existing proof, benchmark, workflow or website.

## Abstract

Musical information can be organized as permanent point identities, signed distances and independently available absolute and contextual reference frames. This research isolates two architectural choices: inclusive ordinal measurement (and related movable naming conventions) and unnecessary coupling of reference frames. It then tests whether combining those choices supplies a compensating efficiency that requires retaining them. Within the specified procedure language and logical cost model, a verified transformation preserves the final musical state and every defined intermediate observation while requiring no greater modeled cost; strict improvement has a concrete witness. In a subsequent finite shared-optimization census of 2,914 workloads, the optimized coordinate profile uses 112,986 cost units versus 135,195 for the optimized original profile, a 16.43% reduction. The coordinate profile wins 1,613 workloads, ties 1,301 and loses none under that comparison. A stronger source profile beats the *fixed* coordinate profile in 296 cases, demonstrating the importance of equivalent optimization opportunities. These findings support a conditional architectural dominance argument, not a universal lower bound for all possible music algorithms. Historical familiarity, legacy-input conversion and network effects are excluded from the intrinsic comparison and deferred to a separate study.

## 1. Principles asserted and proof strategy

The three design principles are:

1. **Don't ordinalize — coordinatize.** Separate permanent point identity from signed displacement.
2. **Once the landscape is known, don't triangulate.** Operate in the reference frame relevant to the task; convert when information from another frame is genuinely required. This is bidirectional.
3. **Optimize for knowledge, not nostalgia.** Evaluate the intrinsic architecture independently of historical installed knowledge and compatibility advantages. This is a design objective, not a theorem of mathematics.

The proof strategy is distinct from the principles. First, isolate the ordinal problem entirely within one plane. Second, grant both alternatives signed point-and-distance arithmetic and isolate unnecessary coupling of two planes. Third, investigate combined costs and potentially compensating mechanisms. Architectural dominance is the target conclusion, not a fourth design principle.

The research phases are also distinct from the proof stages. Phase I establishes the architecture-level argument, Phase II measures its magnitude, and only after assessment should Phase III investigate adoption and network economics. Quantification appears throughout Phase I as supporting evidence; it is not yet a comprehensive estimate for music education or practice.

## 2. Common semantic model and fairness contract

The contextual planet has twelve pitch-class locations, with seven foregrounded continental points at chromatic offsets `[0,2,4,5,7,9,11]` and five oceans. Its internal geography is independent of absolute pitch and its selected modal home. A registered coordinate distinguishes octave copies; modulo 12 alone cannot recover register. A continental displacement counts steps in the seven-point geometry, not semitones. The absolute star plane tracks physical pitch. In signed chromatic coordinates, with registered anchor A, planet P and star S, `S = A + P` and `P = S - A`.

The collection clock (1=A, 4=C, 11=G, etc.) selects a pitch-class orientation; it does not by itself identify the registered anchor. Modal homes are independently selected; changing the home does not move the underlying geographical points. Active transposition changes the anchor and sounding pitch together; passive reframing changes the anchor while preserving sounding pitch. Pure chromatic operations can be independent of either orientation. Other landscapes may be useful; the current formal proofs do not establish a specialized grammar for every pentatonic, octatonic or other non-diatonic framework.

Every comparison must declare its input and output information, including whether it requires exact register, collection/home, spelling, construction provenance, ordered events or intermediate observations. Information not required should not be imposed on either side. Information required must be supplied or recovered by both. Inference from incomplete input is not guaranteed recovery. Equal shortcuts and shared contextual information are allowed. Native input is assumed equally available. Intrinsic setup, cache storage, lookup, and required outputs may have costs; legacy switching costs are not included. Units such as characters, rule categories, arithmetic operations and stored entries must not be added without a stated weighting model.

The present work compares defined algorithms and representations, not everything a traditional musician does. Traditional external labels can be rendered from coordinate internals. A traditional implementation that already retains permanent coordinates or signed distances can share the mathematical advantage. A tie is informative, not a failure of the argument.

## 3. Stage I — Isolate ordinalization

### I-A. Signed displacement (v0.39)

With no absolute pitch involved, encode signed displacement d as an inclusive label E(d): d+1 for d >= 0, d-1 for d < 0. The canonical zero label is +1. The valid signed ordinal labels exclude 0 and -1. V39 proves reversibility, correct composition, associativity/cancellation, and the failure of raw label addition: `E(a+b) != E(a)+E(b)` for every pair of integers. A signed unit correction is sufficient under the defined encoding. This proves that directly adding these inclusive labels does not coincide with adding displacements. It does not prove all implementations must perform a correction at every merge: normalization and batch correction are possible.

The direct-merge benchmark counts 5,870 arithmetic units for signed and 11,740 for direct ordinal over 135 workloads. A uniform-direction shortcut narrows the gap to 1,044 versus 1,074 on 35 eligible workloads. These are arithmetic-only counts, not execution times or learning measurements. The mathematical gain comes from direct displacement arithmetic, not from choosing a particular letter or glyph.

Key declarations: `V39.decode_encode`, `raw_sum_ne`, `unit_correction_suffices`, `direct_run_equivalence`, `direct_merge_overhead`, `normalize_once_equivalent`.

### I-B. Permanent identities (v0.40)

For permanent registered point p and home h, the home-relative address is p-h. A change of home from h to k leaves p unchanged and changes the relative address to p-k. V40 proves exact round trips, registered versions, cyclic label changes under noncongruent home shifts, map retrieval equivalence, and changed-label counts across lists of transitions. Over all 42 distinct ordered pairs of seven homes, materialized degree views change 294 continental labels or 504 chromatic labels (separate views), whereas permanent labels change zero. This is a count of changed slots, not an inevitable physical write cost. Lazy views avoid bulk rewrites by keeping permanent backing addresses; precomputed functional tables can be cheaper for repeated home-relative queries. The useful functional relationship must still be calculated or retrieved when required.

Key declarations: `V40.permanent_invariant`, `relative_changes`, `all_chromatic_home_changes`, `view_preserves_knowledge`, `relative_trace_exact`.

### I-C. Measurement selection (v0.41)

The canonical chromatic vocabulary maps the 12 distance residues one-to-one to zero, short/long labels and tritone, with direction and octave information separate. The bounded conventional census permits nonnegative simple intervals 1–8 with single augmentation/diminution and sounding magnitude 0–12. It contains 26 spellings for 13 registered magnitudes, exactly two per magnitude. Additional diatonic spelling is real information when requested. When only chromatic displacement is required, a canonical lookup suffices on either side. The explicit traditional spelling-selection algorithm incurs 85 predicate tests across the 26 spellings; this is not a lower bound for all musicians or implementations. Preferred traditional labels and short/long labels tie at 13 encoding and 13 decoding lookups on the distance-only task. The conventional compact spelling is 52 characters against 98 in the experimental separate-field format when both chromatic distance and diatonic span are required. The shared compact display in v0.46 preserves that useful feature at 52 characters.

Key declarations: `V41.canonical_unique`, `canonical_complete`, `registered_roundtrip`, `bounded_alias_census`, `no_sound_only_spelling_decoder`, `span_and_sound_determine_quality`, `finite_selection_test_count`.

**Stage I conclusion:** inclusive direct arithmetic, movable materialized identities and unnecessary spelling-selection procedures produce specified additional operations. Canonical controls and lazy backing representations may remove those costs. That is a structural finding, not a claim of universal inferiority of every ordinal-based notation or a measured human-learning advantage.

## 4. Stage II — Isolate the reference-frame problem

### II-A. Locality in both directions (v0.42)

Give both alternatives signed coordinates. Conversion between registered frames is invertible. For fixed anchor, a sequence of local functions can be evaluated within its own frame while cancelling intermediate inverse-conversion pairs. When n>0 operations require only an opposite-frame final output, the pinned procedure counts 2n conversions, retained locality 2. If every intermediate opposite-frame output is required, retained locality counts n+1. The benchmark gives 16,320 versus 768 conversions for final output (95.29% fewer), and 16,320 versus 8,544 for all outputs (47.65% fewer). These are conversion-specific figures, not total costs. Direct chromatic addition can require zero conversions; the same principle applies from star to planet and planet to star.

Key declarations: `V42.planet_roundtrip`, `star_roundtrip`, `coupled_equals_retained`, `reverse_locality`, `intermediate_outputs_preserved`, `retained_cost_le`, `all_outputs_cost_le`.

### II-B. Moving orientations (v0.43)

For anchor A, star S, planet P, and shift d, active transposition produces (A+d,S+d,P); passive reframing produces (A+d,S,P-d). V43 proves state semantics and traces for mixed lists of local and anchor-changing operations. It also proves a retained frame-visit sequence is no more expensive in switch count than returning to a fixed home after every visit, with the same initial/final frame. Dual caches can cut conversions further but increase adjustment and storage costs. For declared queries, fixed-star storage counts 11,784 conversions and dual caching 3,384, but coordinate adjustments rise from 7,440 to 9,360. Neither frame is universally preferable. If no contextual output is required, absolute or purely chromatic arithmetic may be the best approach. If contextual information is required, preserve it; do not impose an irrelevant frame or discard relevant information. There is no universal modulation-rate threshold.

Key declarations: `V43.transpose_planet`, `reframe_star`, `step_correct`, `run_correct`, `trace_correct`, `retained_le_pinned`.

### II-C. Information preservation (v0.44)

The passage model includes registered anchors, optional declared homes and ordered lists of events containing ordered registered pitches (including duplicates and empty lists). Reversible coordinate transforms preserve the model's semantics. The pitch-only projection forgets anchor and home. E–G–B can be assigned C, G or D collection (Mi, La or Re construction), with independently declared homes. Under the restricted diatonic compatibility model and one registered anchor per collection, 21 contexts per section produce 9,261 three-section schedules that share one pitch-only message. No universal decoder can recover all distinct originals from that message. Both absolute-plus-context and planet-plus-context transmit the required information. The 21 possibilities are admissible declarations, not equally plausible musical interpretations. Modal home or authorial intent is not guaranteed by compatible notes.

The numeric wire benchmark compares 32,340 absolute characters against 27,720 contextual characters, including headers, under a specified experimental serialization. That is not a staff-notation or general coding-theory lower bound. Source frame, receiver requests and caching govern sender/receiver conversion work; retaining a derived frame can reduce repeated work but uses storage. Contextual encoding need not be more efficient for an absolute-only recipient. Rhythms, dynamics, full enharmonic spelling, complete provenance and multiple simultaneous landscapes are outside this contract.

Key declarations: `V44.passage_roundtrip`, `collection_collision`, `change_schedule_collision`, `no_pitch_only_decoder`, `metadata_must_distinguish`, `repeated_query_bound` (repaired source at commit `90f97a4`).

**Stage II conclusion:** repeated unnecessary conversions can be eliminated without changing the modeled musical information. Both frames are independently useful. Encoding and decoding must be compared at matched information levels.

## 5. Stage III — Test compensating synergy

### III-A. Factorial comparison (v0.45)

Architecture A = ordinal and pinned/coupled; B = signed and pinned; C = ordinal and retained/independent; D = signed and retained. The four profiles share semantic instructions, required output and common work. V45 establishes equivalent results and traces, weighted cost dominance and zero interaction in its separable model. If W is common work, O ordinal overhead, and P/R pinned/retained conversion cost, then A=W+O+P, B=W+P, C=W+O+R, D=W+R. With O>=0 and R<=P, D is no more costly; A+D=B+C. The 1,152 workload benchmark reports 76,896, 44,352, 70,416 and 37,872 respectively. A-D=39,024 (50.75% reduction). This additive result is conditioned on separability; `isolated_not_enough` explicitly shows isolated inequalities alone do not determine joint superiority. A hypothetical source-only credit J can offset costs when it exceeds O+(P-R).

Key declarations: `V45.four_results`, `four_traces`, `zero_interaction`, `corrected_dominates_model`, `isolated_not_enough`, `credit_threshold`.

### III-B. Partial remedies (v0.46)

Existing methods may provide useful functional labels, geometrical reuse, canonical lookups, normalization or caching. Their benefit must be tested for dependence on the original architectural decisions. V46 demonstrates functional-view recovery, registered geometry translation and reusable memoization. Simplified Roman/Nashville/movable-solfa views and representative guitar shapes can be implemented as shared mechanisms; the compact traditional interval display can also be preserved. Several profiles intentionally share one implementation: their ties demonstrate availability of the mechanism in both modeled systems, not independent proof about historical teaching methods. If the same shortcut costs S in both, remaining overhead R is not justified by S. An adapter is acceptable only if its cost fits within the savings. No historical causal claim is made about why these systems were invented.

Key declarations: `V46.functional_view_recovers`, `shape_translation`, `memo_read_correct`, `shared_cost_cancels`, `adapter_break_even`, `shared_port_dominates`.

### III-C. The central verified theorem (v0.47)

The strongest general theorem currently in the project is `MusicalCoordinates.V47.architectural_dominance`. It quantifies over arbitrary finite lists of `Event`, a starting frame, a state initially stored in that frame, and a six-field vector of natural-number operation weights. `Instruction` permits grouped displacements, shared local-function shortcuts with declared common fees, active/passive anchor changes and chromatic movement. `compile` maps both alternatives into semantically equivalent visits. The source uses inclusive grouped arithmetic and pinned storage; the target uses signed grouped arithmetic and retained storage. `trace` observes anchor, registered star, registered planet and a list of integer metadata after each event. `run` observes final semantic state, not equality of internal representations. `cost` is an explicit logical count: merges, inclusive corrections, ordinal decoding, local work, switches and observation. Common shortcut fees and one output conversion per observation are charged identically. Input preparation and separate payload I/O are not priced. Arbitrary functions are opaque shared primitives, not arbitrary traditional algorithms whose internal costs have been proved equal.

In formal terms (abbreviated; the exact statement is in the inventory):

- `trace home false (compile false es) s = trace home true (compile true es) s`;
- `meaning (run home false (compile false es) s) = meaning (run home true (compile true es) s)`;
- `cost w home false false es <= cost w home true true es`.

`strict_witness` proves strict improvement on two planet-local visits starting and ending in the star frame at unit weights. The theorem is a constructive transformation within the declared language and cost assumptions. It is not a universal complexity bound over all source programs, nor a proof about arbitrary notation, full-score semantics, human learning, or every optimization policy. It does not directly prove that the v0.40 relabeling and v0.41 spelling costs are included in the v0.47 cost function; those remain supporting results. Payload preservation is exact copying of metadata, not verification of its musical meaning.

The finite v0.47 experiment gives A=169,272 and D=114,480 units, 54,792 fewer (32.37%). D wins 1,800 of 2,880 workloads and ties 1,080. Unit weights are one possible valuation; the general cost theorem accepts arbitrary nonnegative integer weights for its categories.

Key declarations: `V47.compile_eq`, `trace_correct`, `run_correct`, `translation_trace`, `translation_final`, `all_profiles_dominated`, `strict_witness`, `architectural_dominance`.

### III-D. Adversarial extension (revised v0.48)

A chromatic operation scheduled in the other frame can be performed directly: A+(S-A+d)=S+d. V48 proves ordinal-bias fusion, both frame fusion identities and a combined identity; it supplies a concrete counterexample where an optimized source beats the fixed target and a tie when both share the fusion. The finite Python extension grants a two-state flexible frame scheduler and arithmetic policy search (direct, normalization or bias fusion where applicable, with/without memoization). Cache reads, writes and retained entries are priced; sign tests are priced where counted. It excludes offline policy-search cost, models key operations as abstract unit reads, and is not a certified universal optimizer or dual-cache scheduler. The same observation contract is preserved. A source-only optimization beats the fixed target in 296 workloads; with matched available policies the target wins 1,613, ties 1,301, and loses none of 2,914. The finite census supports, but does not generalize, the formal theorem. V48's `shared_choice` is conditional on pointwise dominance of candidate pairs; it is not proof that every conceivable shortcut can be transferred. A genuine challenge remains: prove transferability and cost bounds for a broader admissible optimizer class with search/setup charged as appropriate.

Key declarations: `V48.fused_decode`, `combined_fusion`, `fused_beats_unfused`, `shared_fusion_ties`, `shared_choice`. The separate adapter and migration inequalities are preserved but not counted in the intrinsic evidence.

**Stage III conclusion:** the verified v0.47 procedure transformation establishes weak dominance (with strict witnesses) under its explicit assumptions. The broader v0.48 finite comparison finds no exclusive compensating advantage among the matched policies tested. Neither the verified theorem nor the benchmark rules out all unmodeled algorithms. This is the strongest defensible current architectural conclusion.

## 6. Quantification — do not average unlike experiments

See `QUANTITATIVE_EVIDENCE_v0_49.md` for a cross-version table of different metrics, source files, and limitations. The headline optimized comparison is 135,195 vs 112,986 logical units (16.43% fewer). The 24 passage reductions yield 1,584 vs 1,208 (23.74% fewer), but are small pitch-sequence experiments, not full scores or a representative sample. The large conversion-specific percentages should not be interpreted as total-system efficiency. No sum or mean across these overlapping, heterogeneous workloads is defensible. No character count or operation count directly measures cognition.

## 7. Boundaries and counterarguments

- Traditional interval spellings can encode useful diatonic information. Preserve it when required; canonicalize only when it is irrelevant.
- Functional numbers and familiar shapes can be useful. A fixed backing address is compatible with those views. Caching consumes resources; no blanket claim that caching wins.
- Frequent collection shifts do not erase contextual information when it is part of the message. Use the star frame or another explicitly defined landscape when the task warrants it.
- Source-side optimizations can beat an unoptimized target. Grant equivalent optimization privileges and charge relevant costs; a shared shortcut is not an exclusive architectural advantage.
- Mathematical equivalence can be proved, but learning speed, cognitive effort, composition creativity and performance outcomes require empirical study.
- Installed knowledge and network effects are real but are a separate decision problem. The revised v0.48 migration appendix is deferred adoption evidence, not a loss in the intrinsic comparison. Intrinsic encoding/decoding and symmetric setup remain legitimate costs.

## 8. Research priorities after consolidation

First finish the intrinsic assessment (v0.50 checkpoint). Decide whether additional formal work is warranted: broaden the admissible optimization class, test composition of exact chord/voicing grammars with the dominance language, explicitly price intrinsic sender/receiver/setup and policy-selection costs, and expand the real-musical workload corpus. Report each result in its own units and compare against strong controls. No publication claim should outrun the theorem's scope.

Only after that assessment should we consider historical switching costs and network economics. AI and deterministic translation may reduce the compatibility cost of using different human-facing representations, but translation cannot guarantee recovery of omitted intent. Historical adoption curves may not extrapolate under structural technology changes; future work should use conditional scenarios and current evidence rather than assuming a forecast. No numerical adoption threshold or prediction is asserted here.

## 9. Reproducibility and source status

Baseline `ff92de8`: user-supplied GitHub screenshot shows Lean/Python workflow #76, browser #27 and Pages #73 green. The source inventory recovers 15 modules (10 core, 5 supporting), 251 explicit theorem declarations, 198 of them in the core. There are 47 root imports; 32 earlier source files were not recovered in the available archives and are listed but not counted as audited. The inventory uses the repaired v0.34 and v0.44 snapshots. It is a source-level inventory, not an independent Lean proof-kernel run or live checkout comparison. `python benchmark/consolidation_audit_v0_49.py` checks the recovered source hashes/locations and reaggregates the v0.48 intrinsic CSV against its JSON. The available 156 Python regression methods were rerun locally; Lean/Lake unavailable. Existing GitHub Actions remain the compilation authority. See the inventory and manifest for exact theorem names, paths, archive provenance and dependencies.
