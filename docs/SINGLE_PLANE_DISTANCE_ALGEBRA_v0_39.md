# Musical Coordinates v0.39 — Stage I-A: single-plane distance algebra

## Central thesis and proof architecture

Design principles: (1) Don't ordinalize — coordinatize. (2) Once the landscape is known, don't triangulate. (3) Optimize for knowledge, not nostalgia. The first two are architectural proposals; the third is a design objective. Dominance is a target conclusion, not an extra axiom.

Three-stage argument:
1. Isolate inclusive ordinal distances and movable point identities within one plane. Prove semantic equivalence and characterize extra work under defined procedures. Separately investigate point relabeling and measurement-selection complexity.
2. Give both alternatives proper signed distances. Isolate repeated reference-frame coupling, in both directions. Preserve all required contextual information, including explicit perspective changes. Charge necessary conversions, setup, cache maintenance, and decoding separately from redundant conversions.
3. Test the joint architecture for compensating advantages, including partial remedies and genuinely fused operations. Seek an output-preserving, cost-nonincreasing translation over an explicit class of procedures. A strict saving for at least one task plus no increase for every task in that class establishes scoped dominance. Stages 1 and 2 alone cannot imply Stage 3. Do not assume additive costs or absence of interactions.

## Scope of this release

Only Stage I-A. The planet has twelve contextual chromatic locations, seven foregrounded continental points and five oceans. Use unbounded integer lifts for register. One continental cycle is 7 steps and one chromatic cycle is 12 semitones. No absolute pitch, collection orientation, modal-home transition, or instrument appears in the experiment. The algebra applies to either unit separately: do not add a continental displacement to a chromatic displacement without a specified conversion. The chromatic length of a continental movement can depend on the starting point.

We compare exact signed displacement, not diatonic spelling plus quality, not pitch-class-only distance, and not a claim about all of traditional music notation. Identical input movement sequences and required final signed displacement are used. Direction is preserved, including movement beyond an octave, exact cancellation and zero.

## Formal definitions

Let d be an arbitrary integer displacement. Define a canonical signed inclusive label E(d):

- d >= 0: E(d) = d + 1
- d < 0: E(d) = d - 1

The sign stands for a separately communicated direction (not a claim that negative interval numbers are standard printed notation). Zero has canonical label +1, i.e. unison. Exclude 0 and -1 as labels; these would otherwise duplicate or invalidate zero. D(o) reverses the offset for valid labels. The distance-only comparison intentionally excludes enharmonic spelling, which will be addressed in Stage I-C with matched information requirements.

The correct composition is E(D(a)+D(b)). For any semantic displacements x,y, the candidate theorem `raw_sum_ne` states E(x)+E(y) != E(x+y). This holds even for mixed direction and zero. `unit_correction_suffices` states that exactly one of a signed +1 or -1 adjustment produces the intended label. `direct_compose_correct` verifies a raw-label implementation that adds the labels then selects this correction using sign conditions. This is a statement about the algebra of these labels, not a machine-instruction lower bound.

Examples:

| Signed moves | Signed result | Inclusive labels | Direct composition |
|---|---:|---|---|
| +2,+2 | +4 | +3,+3 | 3+3-1=5 |
| -2,-2 | -4 | -3,-3 | -3-3+1=-5 |
| +5,-3 | +2 | +6,-4 | 6-4+1=3 |
| +7,-7 | 0 | +8,-8 | 8-8+1=1 |
| +14,+7 | +21 | +15,+8 | 15+8-1=22 |

The Lean module also contains inverse/injectivity, identity, associativity, cancellation, arbitrary-length run equivalence, direct run equivalence and cycle/register theorems. These are theorem candidates until GitHub compiles the file. The Python cross-check is independent evidence for a bounded domain, not a substitute for the Lean proof.

## Cost model and controls

Count only binary addition, explicit unit correction, arithmetic conversion and known batch adjustment. Sign decisions, dispatch, validation, acquisition of initial input, storage, output formatting, mental effort, and wall-clock time are excluded. This is an accounting of specified arithmetic actions, not an optimality proof across all algorithms or hardware.

For N >= 1 input moves, start from the first input and merge the remaining N-1. Signed-native fold uses N-1 additions. Direct external-label fold uses N-1 additions and N-1 signed unit corrections. For this explicitly chosen implementation the count doubles, not necessarily its runtime. Empty and singleton cases have no merges. Each procedure returns the equivalent net displacement in its native representation, not a different musical result.

Two stronger controls:
- Ordinal decode-batch: decode each external input once, add in signed space, encode the final output once. For N>1 this uses N-1 additions + N input conversions + 1 output conversion. The conversion cost is counted only at actual boundaries. If signed inputs are already cached, acquisition cost is sunk and the core fold ties signed-native; encoding the final ordinal result is needed only if that is required. Do not claim every ordinal procedure pays a correction per merge.
- Ordinal uniform batch: if all input labels have the same direction convention and length is known, sum them raw and apply a single adjustment of magnitude N-1. This is a genuine competing shortcut: it approaches the signed arithmetic count as N grows. The cost excludes testing eligibility and deriving the known adjustment constant; both alternatives receive the same metadata. Do not compare this subset with the full corpus. This is a Python-tested control, not a universal Lean theorem for arbitrary optimized algorithms.

The cost model deliberately does not charge an extra step for every alternative interval spelling or for sign selection. Those costs must be independently modeled rather than assumed. Inclusive counting is invertible: there is no semantic impossibility, only an arithmetic mismatch between the direct labels and the additive displacement line.

## Finite results

135 deterministic sequence workloads, 6,005 input moves, 5,870 merges. Across those same workloads:

| Profile | Additions | Unit corrections | Input/output conversions | Total |
|---|---:|---:|---:|---:|
| Signed native | 5,870 | 0 | 0 | 5,870 |
| Direct ordinal fold | 5,870 | 5,870 | 0 | 11,740 |
| Ordinal decode-batch | 5,870 | 0 | 6,130 | 12,000 |

For the 35 uniform-batch-eligible cases, signed native = 1,044, direct ordinal = 2,088, uniform batch = 1,074. Thus the optimized shortcut narrows the gap to 30 arithmetic operations on the identical subset. The benchmark's 440 profile rows include all three full-corpus profiles and the eligible subset. The workloads are synthetic, not a representative song corpus.

Exhaustive Python pairs [-36,36]^2: 5,329. Triples [-12,12]^3: 15,625. Additional tests cover round trips, invalid labels, zero, signed cancellation, local register movement, periodicity and empty sequences. A second implementation of the continental lift walks individual gaps rather than using quotient/remainder. This includes all octave crossings in the tested domain. Data and reproducible script are included.

## Research sequence after v0.39

- v0.40: Stage I-B, fixed point identities versus tonic-relative degrees, including registered/ocean locations and map lookup costs. Compare optimized permanent numeric addresses; do not confuse numbers with ordinalization.
- v0.41: Stage I-C, canonical measurement names and required selection rules. Test short/long/tritone against standard interval labels and direct signed semitones. Distinguish a larger vocabulary from a required naming decision, and preserve spelling when requested. Complete Stage I before proceeding.
- v0.42–43: Stage II, independent frames and both directions of triangulation. Use same point-and-distance arithmetic on both sides. Account for necessary conversions and optional context, multiple collection changes, and alternative foregrounded landscapes.
- v0.44: Stage II information contract, explicit context, authored intent, recoverability and sender/receiver costs. Absolute-only omission is not an efficiency win at equal information. Conventional explicit context is a required control.
- v0.45–47: Stage III factorial comparison, partial remedies, adversarial shortcut tests and procedure translation. Demonstrate no compensating superiority only for a defined grammar, operations and cost model, if supported. Do not equate absence of an observed interaction with a general proof.
- v0.48–49: actual musical workloads, magnitude and consolidation. Human learning/cognitive claims require separate empirical work. No website change until mathematical foundation is ready.

Existing v0.38 root imports retained. Previous proofs remain in the graph. Version labels are provisional milestones, not promises of results. This module is additive and independently imports Mathlib.
