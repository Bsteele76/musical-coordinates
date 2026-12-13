# v0.62 — Independent mathematical architecture comparison: Prismriver

**Status:** source-informed comparison and finite replica tests; not a head-to-head execution of the two Lean libraries. Research date 2026-12-13. Own verified baseline: publication commit f0bcc68, formal checkpoint aadc390 (v0.60), as reported by the repository owner's workflow screenshots. No changes to earlier proofs or public website.

## 1. Independent reference and scope

Leni Aniva and Claire Wang, *Prismriver: Formalization of Music Theory and Algorithmic Composition in Lean 4*, FARM 2026, DOI https://doi.org/10.1145/3830435.3830954. Preprint v2 (2026-07-12): https://arxiv.org/html/2606.19936v2 , especially §3 and listings 1–6. Upstream https://codeberg.org/aniva/Prismriver ; mirror https://github.com/lenianiva/Prismriver (the source review used browser-visible main, not a pinned checkout). The runtime environment could not resolve GitHub for git ls-remote, and no local Lean executable was present. The comparison therefore uses original Python replicas of inspected equations and existing Musical Coordinates Python routines, plus a new Lean module candidate. No upstream code is vendored, imported or executed; no claim of upstream implementation runtime or independent replication of its proofs. Paper and current source can differ; record precise upstream commit before a future direct build.

## 2. Source-linked comparison

| Feature | Prismriver evidence | Musical Coordinates implication |
|---|---|---|
| Pitches and intervals | `Repr/Scale.lean`, Torsor and Scale; point action and difference | Strong overlap with first principle; do not use as an inclusive-ordinal baseline. |
| Classical interval representation | `Repr/Classical.lean`, Interval, Add, Sub, Neg | Signed letter-step and semitone coordinates; zero identity; componentwise composition. |
| Classical pitch representation | same file, Pitch, nameDistance, HDiv and HSMul | Absolute registered letter plus accidental; retain spelling when required. Potential reversible internal coordinate optimization. |
| Generic interval | same file, KeyInterval | Distinct scale-dependent step distance; relates to our continental-step work, not a reason to conflate it with chromatic distance. |
| Mode / root | same file, diatonic | Root and mode independently parameterize a rotated gap pattern. This is relevant precedent, not evidence of a persistent collection-relative identity across all tasks. |
| Pitch-class projection | `Theory/Dihedral.lean`, pitch_toZMod12, interval_toZMod12 | A useful sounding projection, loses written distinctions and register. Not enough to recover declared local orientation/home. |
| Rotation / reflection | paper §3.1 and Appendix A | Shared transformation algebra; broad independent evidence for point-action abstraction, not an efficiency result. |
| Major/minor triad parity | paper §3.1, Theory/Dihedral.lean | Purpose-specific two-class restriction in that action, not a claim all modes/chords fit two buckets. General chords are lists. |
| Tuning and time | paper §§3–5 and Scale.lean | Abstract tuning, repeating intervals, time, composition and exports broaden the scope beyond our main comparison. |

Source locators (main, accessed on research date):
- https://github.com/lenianiva/Prismriver/blob/main/Prismriver/Repr/Scale.lean (Torsor, Scale, pitchCong)
- https://github.com/lenianiva/Prismriver/blob/main/Prismriver/Repr/Classical.lean (Pitch, Interval, nameDistance, nameDistanceAux, HSMul, HDiv, KeyInterval, diatonic)
- https://github.com/lenianiva/Prismriver/blob/main/Prismriver/Theory/Dihedral.lean (Parity, Triad, pitch_toZMod12, interval_toZMod12)
- https://arxiv.org/html/2606.19936v2 (paper §3 and Appendix A, including the representation-level transformation action; the separate Repr/Dihedral.lean page was not retrievable in this review).

**Assessment:** The first principle has two components: distance arithmetic and permanent contextual identity. Prismriver clearly implements the former; the latter, in the exact collection-relative sense of our project, has not been established from this review. Its abstract torsor gives a choice of origin and a common action; it does not force triangulation. Its inspected classical instance uses natural-letter distances in spelling operations. Whether to convert depends on the output contract. Do not attribute mandatory triangulation or arbitrary code switching to the entire library. It is a stronger competitor than the earlier forced-interface models.

## 3. Matched interval addition

Using v0.39's `signed_fold` and the source's componentwise signed addition, enumerate every ordered semitone pair in [-12,12]. Both projected scalar profiles take 625 additions for 625 tasks. When exact name-step information is required, independently vary both name distances in [-4,4], producing 50,625 cases. Both two-coordinate profiles take 101,250 additions. The scalar comparison explicitly omits the unused letter component; it is not an execution of the full classical `Interval` addition. No inherent ordinal advantage over this architecture is established. Surface labels such as a perfect fifth can be rendered downstream; the internal displacement is four letter steps and seven semitones.

## 4. Reversible spelling-preserving coordinates

Define F(n) as the sounding semitone coordinate of natural registered letter n: 12*floor(n/7)+LAND[n mod 7], LAND = [0,2,4,5,7,9,11]. This uses the paper's C0 reference convention (not MIDI). A spelled pitch is (n,a) with accidental a. A displacement is (k,s), signed letter and semitone distances.

The classical action represented by the inspected source computes n'=n+k and a'=a+s-(F(n')-F(n)). The source traverses natural-letter gaps in `nameDistanceAux`. Our exact alternative coordinate change is (n,a) -> (n,F(n)+a) = (n,z), with inverse (n,z) -> (n,z-F(n)). The action then becomes (n,z)+(k,s). Both recover identical written pitches, not just sounding pitches. F need not be linear for the general transport identity. This is a coordinate isomorphism, not a claim of new music-theoretic discovery. It is equally available to Prismriver and our project.

71,485 combinations: n,k in [-14,14], a in [-2,2], s in [-24,24] in steps of 3. All source-inspired gap-walk, closed-distance and flat-core replicas agree exactly. Single-action counts exclude conversion of resident input/output, explicitly priced separately in sequences. Gap-walk: 214,455 outer scalar additions/subtractions, 517,650 gap additions and 517,650 gap reads. Closed-distance: 285,940 scalar additions/subtractions and 142,970 evaluations of F. Flat core: 142,970 scalar additions/subtractions. Each F evaluation is an opaque counted event, not a free or unit-cost primitive; branch/index calculation, allocation, and actual runtime excluded for all profiles. This is not a universal efficiency percentage. The gap-walk count is a source-level arithmetic illustration, not profiled Lean runtime.

For fair written-input/written-output contracts, 290 sequences at each length 1,4,12 retain spelling throughout and recover exact final written pitches. For 12 steps, the gap-walk counts 10,440 outer scalar additions/subtractions plus 11,600 gap additions and reads; closed-distance 13,920 scalar additions/subtractions plus 6,960 F evaluations; flat core 6,960 internal scalar additions/subtractions plus 580 boundary additions/subtractions and 580 F evaluations. No intermediate written outputs are requested. If required, the flat profile must render each such output and its corresponding cost must be charged. Composing displacements offline is also an available optimization to both architectures and is not tested here.

Counterexamples to discarding spelling: C-sharp vs D-flat and augmented second vs minor third. Equal sounding projection in 12-EDO does not imply equal spelling. Outside 12-EDO, sounding equivalence itself may fail. Preserve required information with independent coordinates, not forced suppression of the letter axis. Our finite model does not implement Pythagorean or other tuning systems; general torsor ideas are valuable extensions.

## 5. Collection/home information is separate

Every nonempty subset of twelve pitch classes is checked against all twelve rotated diatonic collections. Of 4,095 subsets, 762 fit at least one collection; 390 fit more than one; 372 fit exactly one; 3,333 fit none. This is a set-membership census, not an inferred key distribution. E.g., C–E–G fits C, F and G collections (our clock 4,9,11). Each compatible collection can be paired with seven home declarations as a mathematical possibility, not a claim of equal tonal plausibility. A complete explicit collection does not identify the chosen home by itself. This supports the contextual information contract in v0.44, not a claim that Prismriver cannot attach context. An application may carry the scale instance and home as state. Both architectures must receive equivalent context when it is requested.

## 6. Matched frame workloads

3,456 starting/workload configurations: 12 anchors × 12 starting points × 4 voice counts (1,3,6,12) × 3 lengths (1,4,12) × 2 signed transposition sequences. Each is run under three output contracts and three policies = 31,104 executions. All start with identical registered absolute voices and declared anchor, update the anchor at each transposition, preserve ordered voices, and produce the requested final output(s). This is a generic architectural control motivated by the inspected torsor, not a replica of a complete Prismriver transposition workflow. Own v0.57 codec used for absolute/local conversion. Eager absolute stores and updates each note. Deferred absolute retains input with a changed anchor and derives a shared shift only if needed. Local stores local coordinates, moves anchor, renders absolute output when needed. All profiles receive the same transpositions. Output contracts: local-only, absolute-only, both. Common anchor updates are recorded separately; noncommon counts include actual note updates, coordinate conversions and shared-shift subtraction.

| Contract, 12 steps | Eager absolute | Deferred absolute | Local |
|---|---:|---:|---:|
| local only | 82,368 | 6,336 | 6,336 |
| absolute only | 76,032 | 7,488 | 12,672 |
| both | 82,368 | 13,824 | 12,672 |

Each row totals 1,152 configurations per profile, with 13,824 common anchor updates per profile. Absolute-only one-step counterexample: eager 6,336, local 12,672, deferred 7,488. Even over long sequences deferred absolute can beat the fixed local strategy for absolute-only outputs. A strong context-aware planner can choose which frame to retain. This is exactly the second principle: use the relevant frame, not force every operation through the relative layer. No claim that any policy is mandatory in Prismriver. A retained relative or deferred state is portable. No internal integration-cost measurement on Prismriver's DSL; that remains separate.

## 7. Formal extension and research judgment

`MusicalCoordinates/IndependentCoordinateComparison.lean` contains 13 theorem candidates: two inverse identities, injectivity, action transport, exact recovery, composition in each representation, signed/sounding projection, spelling collision and distinctness, context non-recovery and active translation invariance. The proofs concern an original abstract pair model, not upstream Lean objects. Formal compilation awaits GitHub Actions. No proof placeholder. The finite tests use the concrete natural-note map and independently check the walk formula. Existing verified modules unchanged; root import appended.

The architectural argument is strengthened as an independently observed design pattern, not as proof that this particular external library is slower. Prismriver's direct signed arithmetic ties and its generalized point/interval algebra is an important model to learn from. A common coordinate core with optional spelling and independent context could unify both approaches. Its time/tuning/composition/export facilities are not matched by this audit; no overall ranking. Future direct comparison requires a pinned upstream checkout, compatible Lean environment, equivalent registered/spelled and contextual outputs, and running both libraries. A comparison to the paper and source is not a substitute for that experiment. Human learning costs, curriculum completeness and adoption remain unmeasured.

## 8. Reproduction

From repository root: `python benchmark/prismriver_comparison_v0_62.py` regenerates JSON and three CSVs. `python -m unittest discover -s tests` runs the available suite. No new third-party dependency. Source-derived mathematical formulas are independently implemented rather than copying upstream Lean files. Existing references/publication are left as of v0.61 until the comparison is verified.
