# v0.63 — Harmonic function: useful abstraction, not a substitute for identity

## Question and scope

Can functional classification retain its musical benefit without forcing a separate foundational addressing language? This release completes the principal outstanding **bounded** mechanism audit from v0.50–v0.58. It is not a claim to classify arbitrary tonal music. Harmonic function is not synonymous with root, quality, or modal identity. It describes a role in musical context. No human learning time, actual cognitive switching time, or complete tonal grammar is measured.

## Source basis and explicit partitions

- Open Music Theory, [Harmonic functions](https://open-musictheory.github.io/docs/harmony/harmonicFunctions/): broad T / S (P) / D default grouping, I/III/VI, II/IV, V/VII respectively. The source distinguishes function from a particular root and discusses contextual exceptions.
- Robert Hutchinson, *Music Theory for the 21st-Century Classroom*, [9.4 Harmonic Function](https://musictheory.pugetsound.edu/mt21c/HarmonicFunction.html): a four-function classroom model with tonic prolongation separated, as well as IV–I and cadential I6/4–V exceptions.
- [Open Music Theory 2e, Introduction to Harmony, Cadences, and Phrase Endings](https://viva.pressbooks.pub/openmusictheory/chapter/intro-to-harmony/): weak and strong predominants provide a further alternative treatment of iii/vi. Do not assume one partition is the universal functional truth.
- [A Context-Sensitive Analysis of the Pre-Dominant Function, MTO 32.1 (2026)](https://www.mtosmt.org/issues/mto.26.32.1/mto.26.32.1.brown.html): empirical investigation of predominant function and formal context. Our experiment does not replicate its corpus or statistical conclusions.

Define zero-based relative degree d = (p-h) mod 7 for permanent collection index p and home index h. The partitions are T={0,2,5}, P={1,3}, D={4,6}; and T={0}, L={2,5}, P={1,3}, D={4,6}. L means tonic prolongation. These are simplified default Ionian triad groupings. Rotating them over seven homes is a mathematical address stress test only: it does not assert that e.g. Locrian has classical dominant syntax. The collection anchor uses chromatic semitones above C internally; user-facing clock numbering is A=1 through G#=12 (C=4). In C collection the permanent names are i,d,p,y,x,a,n (Do, Re, Mi, Fa, Sol, La, Ti). Root-position triads are constructed by stacking alternate collection points with octave lift, using LAND=(0,2,4,5,7,9,11).

## 1. Exact information contracts

Function-only output deliberately omits root identity. Exact output retains the classification, the permanent root and deterministic registered root-position triad given the declared anchor. The code does not model arbitrary voicing, quality alteration, rhythm, spelling, inversions or other chord details in that census. Context examples separately include an inversion flag. Function-only messages are not passed off as exact chord data.

For a fixed home, a role f maps multiple roots to one bucket. A lossless two-part message (f, residual rank) selects one root in the bucket. This can be used by either architecture. A permanent root plus context can generate the default role without replacing the root. If the role is an independent analytical judgment rather than the default classifier, preserve it as an annotation; it is not necessarily recoverable from the root alone.

## 2. Exhaustive compression census

All root sequences of lengths 1,2,4 are enumerated for each partition (7+49+2401=2457 per partition, 4914 total). All exact two-part messages round-trip. The fibre of a function sequence is the Cartesian product of its individual buckets, so its size is the product of their sizes. For four roots:

| Quantity | Three functions | Four functions |
|---|---:|---:|
| Root sequences | 2401 | 2401 |
| Distinct function messages | 81 | 256 |
| Ambiguous messages | 81 | 255 |
| Root sequences uniquely recoverable from function | 0 | 1 |
| Largest fibre | 81 | 16 |
| Uniform conditional entropy, bits per four roots | 5.002793 | 3.428571 |
| Direct fixed 3-bit root payload over all sequences | 28812 | 28812 |
| Function-only fixed 2-bit labels | 19208 | 19208 |
| Additional residual bits | 13720 | 8232 |
| Lossless function-plus-residual payload | 32928 | 27440 |

The bit model uses a fixed 2-bit label and then ceil(log2(bucket size)) residual bits, parsed using the known partition. It excludes context, headers, codebook distribution, framing and musical detail beyond roots. Three functions alone save one bit per root but lose identity; with residuals, the mean becomes 24/7=3.42857 bits versus 3 for fixed root coding. Four functions with residuals average 20/7=2.85714 bits, genuinely beating the fixed-width root baseline. That equals the optimum ordinary binary prefix-code average for seven equiprobable symbols (one 2-bit code and six 3-bit codes); it does not establish a universal compression advantage over optimized root coding. Both architectures can use this coding. Under the uniform-root assumption H(root)=log2(7); H(root|function) is the weighted logarithm of bucket sizes. Actual musical chord frequencies are not uniform or independently sampled by assumption in reality; this is an exhaustive synthetic census.

A T-P-D-T four-stage message admits 36 roots sequences under the three-function default (3×2×2×3), and 4 under the four-function default (1×2×2×1). It is not an exact chord progression. I–ii–V–I and I–IV–V–I are examples of different realizations. In a task asking for a functional plan, this abstraction is legitimate, and choosing a realization is new musical work rather than a lossless decoding operation.

## 3. Independent benefit: indexed candidate generation

Given a four-function-stage message, an exhaustive implementation scans all 2401 root sequences and short-circuits mismatching roles. An indexed implementation reads four bucket lists and enumerates exactly their Cartesian product. Across all 337 function messages (81+256), both produce the same 4802 exact outputs; exhaustive scans 809137 candidates and makes 1104460 label comparisons; indexed reads 1348 bucket lists (plus enumerates the same outputs). This compares declared algorithms, not minimum complexity. Both need the mapping, and the indexed implementation stores member lists containing seven roots per partition. Output enumeration, memory and accesses are separate resources. Either foundational system can adopt the indexed method, and the naive scan is not a necessary conventional procedure.

## 4. Home transitions and geographical identity

For each partition, all 42 ordered unequal home pairs ×12 anchors ×7 roots =3528 root events. Every tonic-relative degree changes; permanent roots and registered triads stay identical. Default role changes 2688 times (three buckets) or 3024 times (four). Those role changes are not all waste: a new home can legitimately change the analytical perspective. What is unnecessary in this contract is replacing the underlying root identity. These are mechanically rotated partitions, not tonal claims in each mode. Transposition of the anchor changes sounding pitches but leaves the root index and relative degree unchanged when the home index is retained.

## 5. Repeated analysis-to-construction handoff

Each policy receives identical anchor, permanent root and home. A session contains eight root events, each requesting a default functional label and optionally exact root/triad. 12 anchors ×7 initial roots ×7 initial homes=588 sessions per policy/partition/contract/home schedule. Across 2 partitions ×2 contracts ×2 schedules ×5 profiles: 23,520 profile-sessions, 188,160 profile-events. These are repeated handoffs, not a full real-time notation or ear-training simulator. The sequence of roots is offsets (0,3,4,0,5,1,4,0); home either fixed or advances mechanically by one per event. All emitted observations are matched to the reference. Common construction operations, task scheduling, input generation, and ordinary memory access outside the named adapter lookups are not counted. Costs are disjoint; no arbitrary cognitive penalty assigned.

| Policy | Runtime arithmetic per 4704 exact events | Function reads | Rank / inverse reads | Extra index entries |
|---|---:|---:|---:|---:|
| Function + residual rank relay | 18816 | 4704 | 4704 / 4704 | 0 |
| Tonic-relative degree relay | 18816 | 4704 | 0 / 0 | 0 |
| Retained permanent root, computed default function | 9408 | 4704 | 0 / 0 | 0 |
| Retained permanent root, indexed function | 0 | 4704 indexed | 0 / 0 | 49 |
| Conventional retained-root control | 9408 | 4704 | 0 / 0 | 0 |

Each subtraction, addition, and modulo is one counted logical operation. Forward degree conversion costs two; recovering a root from a relative degree costs two. Indexed function builds a reusable 7×7 table once (98 arithmetic operations and 49 class reads; 49 extra entries), and all subsequent calls reuse it. Setup is reported once per row as a cold comparison; it is not repeated per session, nor should it be summed across rows as if they were a single implementation. An indexed conventional retained-root system can use the exact same table; the conventional control intentionally implements identical arithmetic to the unindexed native core. No claim of unique ownership of the optimization. In the function-only contract, no inverse conversion is performed: all unindexed profiles cost 9408 arithmetic operations and the index costs zero at runtime, with its setup resources. If the input already is a tonic-relative degree, the forward conversion need not occur; if a precomputed label suffices, it can be relayed directly. A root already retained in a conventional implementation can eliminate inverse relabeling, too. These profiles impose handoff storage choices; the conversion counts are not mandatory human costs.

## 6. Context and limitations of the classifier

The four-label classroom default gives IV a predominant role and I a tonic role. The following sourced contextual examples show why a root-only classifier cannot replace full functional analysis: IV–I may be treated as tonic prolongation, while IV–V is predominant; cadential I6/4–V is dominant-function in the cited classroom model, not root-position tonic. We implement these as two deliberately simplified overrides. They are not universally valid solely from adjacent chords; phrase position, voice leading and analytical convention matter. Preserve context or annotation where needed. Thus classifying by actual harmonic function can add musical information independently of root identity, while compressing to labels can omit other information. These are separate issues.

## 7. Formal scope and conclusion

`MusicalCoordinates/HarmonicFunctionAudit.lean` contains 18 theorem candidates: bounded range, exact two-part code recovery and injectivity, collisions and impossibility of universal function-only decoding, finite cyclic root recovery, home and role change witnesses, retained root invariance, exact handoff, and the two contextual-example distinctions. Lean is unavailable locally; GitHub compilation is pending. Lean's invalid-code fallback is a total definition; theorems concern valid encoded inputs. Python rejects invalid messages. The Python operation counts are not Lean-certified runtime measurements. The prior project proofs are unchanged.

Harmonic function is an independent musical abstraction, not inherently a patch. It may also bypass some address work under particular input/output contracts. Its useful compression and indexing are portable, while replacing exact identity with functional labels incurs recovery or irrecoverable information loss if exact information is later requested. Keep function as a view/annotation over the shared identity; do not confuse functional role changes with unnecessary renaming. The two fundamental problems remain ordinalization and unnecessary triangulation. With this release all twenty original mechanisms have at least bounded or partial coverage (16 bounded direct, 4 partial); broad tonal-function analysis remains outstanding. No additive savings across unrelated studies, no universal percentage, no empirical learning claim.
