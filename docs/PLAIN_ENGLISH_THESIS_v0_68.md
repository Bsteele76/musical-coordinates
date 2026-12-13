# Is there a more efficient way to represent music?

**Musical Coordinates · Research paper v0.68 · December 13, 2026**  
Robert Steele (Bob Steele) · Preliminary research, not peer reviewed

## Abstract
Music theory contains useful specialized representations, but optimizing each representation separately does not necessarily optimize the whole system. Musical Coordinates separates permanent contextual points, signed distances and absolute pitch orientation. We investigate two architectural problems: inclusive ordinal measurement and movable point identities, and unnecessary coupling of absolute and contextual reference frames. Formal models and finite benchmarks show when correcting these properties eliminates redundant work while preserving specified musical information. Existing remedies can eliminate much of the original overhead; shared compression and caching are valuable on either architecture. Yet even perfect local remedies may require additional translation between activities. We distinguish these integration costs from musical work, from necessary external output, and from migration economics. New independent-source comparisons, passage-based workloads and curriculum-dependency models extend the argument to the organization of knowledge. The evidence supports a conditional architectural claim, not a universal efficiency percentage or a measured human learning advantage.

## 1. Music has a geography
Imagine a planet with seven continents and five oceans: twelve pitch-class locations, seven of them foregrounded in a diatonic collection. Above it are twelve stars representing absolute pitch classes. Rotating the planet aligns the collection with different stars. Choosing a musical home on the planet changes the perspective without moving the continents. Register is additional information, not recoverable from a twelve-position clock alone.

For example, collection 4 on our clock is the C-oriented collection. Its seven points Do, Re, Mi, Fa, Sol, La and Ti correspond to C, D, E, F, G, A and B. A home of La gives coordinate 4:6 (A Aeolian); Do gives 4:1 (C Ionian). These are the same collection with different homes. The collection-relative name La stays La. It is not an assertion that A is always the sixth degree of every musical context. Tonic-relative degree remains useful when that relationship is the actual question.

The model is not limited to seven sounding pitches. The five ocean positions are available, and pure chromatic work need not impose any diatonic orientation. Other collections can use their own geometry. Absolute register, rhythm, spelling, instrument positions and compositional intent can be retained as separate data when required.

## 2. Two problems, not a rejection of musical knowledge
**Don't ordinalize — coordinatize.** A traditional third counts both endpoints, so it measures two moves along a seven-point scale. Two successive ascending thirds span four moves, conventionally a fifth. Direct distance arithmetic is 2 + 2 = 4. Signed displacement avoids the correction required by raw inclusive addition. This does not say that every use of an ordinal number is bad: the issue is using inclusive labels as arithmetic quantities or changing foundational point labels whenever home changes. Numbers can serve as permanent coordinates too.

**Once the landscape is known, don't triangulate.** If I want to move from Do to Mi on the current collection, I should not need to consult absolute pitch names merely to rediscover a local relationship. If I want to sound it on a particular instrument, I do need absolute pitch and physical position. The same principle applies in reverse: chromatic work need not be routed through a diatonic collection unnecessarily.

**Optimize for knowledge, not nostalgia.** Compare systems with the same required information, giving each useful independent shortcuts. Historical familiarity is real, but belongs in a later adoption analysis rather than being counted as an intrinsic mathematical property.

## 3. Test each problem separately, then together
The first proof stage isolates inclusive arithmetic and changing point identities within one plane. The second grants both systems signed arithmetic and examines unnecessary reference-frame round trips. The third asks whether the combined architecture supplies benefits that require the original problems. Our v0.47 Lean theorem proves an observation-preserving cost comparison within its specified procedure language, with a strict improvement witness. It does not establish a lower bound on every possible representation of music.

The matched v0.48 experiment gives both profiles their declared optimization choices. Across 2,914 workloads the optimized original profile uses 135,195 counted logical units and the optimized coordinate profile 112,986, a 16.43% reduction. There are 1,613 wins, 1,301 ties and zero losses in that comparison. A stronger original profile beats the fixed coordinate profile in 296 cases; equal optimization opportunities matter. The ten adversarial stress cases show only a 1.37% aggregate reduction. These are different workloads, not estimates of the proportion of all musical work that can be removed.

## 4. Why existing compression mechanisms matter
Roman numerals can avoid repeatedly using absolute roots for harmonic analysis. Nashville numbers and La-based solfège can preserve relative collection identities. Reusable chord templates, CAGED shapes, movable fingerings and cached maps offer real efficiencies. Major/minor recognition can also be a useful first division: in our bounded exact-cue model, beginning with third quality can be part of an optimal decision tree. But a successful search shortcut is not necessarily the best organization of the entire musical language.

The question is not whether these practices are useful. It is which benefits come from removing existing overhead, which are independently useful, and which omit information not needed in a particular task. A chord symbol normally does not specify an exact registered voicing, for example. A shorter code is not an equal-information improvement if required information has simply disappeared. Conversely, demanding irrelevant spelling or voicing is unfair to a compressed representation.

In the v0.58 integrated explicit-representation workload, 69,216 of 146,496 counted operations are targeted architectural overhead. Separate remedies appear to save 73,248, but 4,032 are duplicate credits. The total removable overhead is 69,216. Both fully corrected architectures tie at 77,280. Shared signed templates independently compress representation fields and already bypass 61,152 ordinal operations. Granting both profiles that dictionary narrows the matched operation gap from 47.25% to 7.95%, with lookup and storage costs separately recorded. Neither percentage is a universal estimate.

## 5. The missing cost: code switching
A musician moves between notation, hearing, harmonic analysis, chord construction and playing. Each activity may use a locally efficient code. Even if all the remedies work perfectly in isolation, they may impose translations at their boundaries. There may also be extra knowledge about when a remedy applies and how its code relates to the others.

For a simple progression C–Am–F–G, tonic-relative Roman numerals in C major are I–vi–IV–V; Nashville numbers can be 1–6m–4–5. The collection-relative roots are Do–La–Fa–Sol. These are useful views. If the task changes to A Aeolian while the collection stays fixed, conventional tonic-relative Roman numerals become III–i–VI–VII; the permanent collection roots do not change. A six-based convention can retain those identities too. Exact staff output needs register, duration and spelling; those cannot be inferred uniquely from the chord names. We are advocating a common foundational language, not the elimination of distinct musical information.

The v0.60 relay experiment isolates this issue. Each task has zero within-task corrective arithmetic, but in 96 interleaved 16-stage sessions the forced specialized numerical interfaces use 8,704 codec operations, 8,608 of them between tasks. Grouping the same tasks halves the arithmetic to 4,352. Whole-object caching reduces interleaved relay arithmetic to 2,272; component caching to 1,184; a menu optimizer to 1,152. Both a native coordinate core and a conventional retained-local core need zero codec arithmetic for the local-only contract. Common work is not zero. The codes are numerical proxies, not full implementations of staff notation or real musicians' mental processes.

When exact external views are requested, the necessary output costs remain. In the blocked relay control the forced interface uses 4,352 codec operations, beating the uncached native renderer's 6,336. Native cached output is another available optimization. The conclusion is not that every coordinate implementation wins, but that unnecessary internal switching is avoidable when a common core suffices.

## 6. A system-wide rather than task-local question
If every task has some applicable remedy, it does not follow that one remedy is applicable to all tasks. Local savings can disappear or transfer costs when the task changes. We need to account for corrective rules, selection, actual conversions and recovery of missing information, without double-counting. Costs measured in rules, fields, arithmetic operations and human time must remain distinct until a common weighting is justified.

After matching portable independent innovations, let R be residual primary overhead, T additional transition work, A extra administration for the patched system, D the corrected system's corresponding administration and J an exclusive innovation credit available only to the original. On a common nonnegative cost scale the corrected system wins or ties if D + J ≤ R + T + A. Even when R = 0, transition and administration may remain. If both architectures remove those costs, a tie is expected. No particular educational weight for T or A is assumed.

## 7. Standardize the geography, not the adjectives

The words we use to describe music do not all serve the same purpose. A signed distance measures a relationship; a chord-quality term can classify a construction; harmonic function describes a contextual role; a word such as bright or ominous may communicate a listener's or author's interpretation. These layers should be distinguished rather than made into competing systems of fundamental addresses.

For example, within collection 4 the G–B–D construction belongs to Sol. With Do as home it is V in conventional C-major analysis; with La as home it is VII in A Aeolian; with Sol as home it is I in G Mixolydian. The permanent collection identity is unchanged, while its relationship to home changes. Whether a particular chord functions as a dominant also depends on musical context. A cadential tonic triad over the dominant bass can participate in dominant function. We preserve that information rather than trying to infer every description from the root.

The v0.63 audit compares simplified three- and four-function partitions. Each compresses 2,401 four-root sequences into 81 or 256 function messages. This is useful for describing a plan, not for recovering an exact progression. A four-function code with residual identity can beat a fixed-width root code but ties an optimal binary prefix code for seven equally likely roots. Either architecture can use the index. The original twenty-mechanism register now has sixteen bounded direct and four partial investigations; it is not an exhaustive assessment of musical practice.

In v0.64 identical classifiers return identical descriptions when their inputs are preserved. A materialized home-relative catalog of geographical facts may require rekeying when home changes, whereas permanent keys do not. A lazy conventional catalog can also preserve stable keys. Contextual descriptions can legitimately change: stable identity does not imply permanent function. Additional descriptive knowledge is valuable, and a clearer geography is a candidate foundation for organizing it, not a proof of improved human perception.

## 8. Independent work and musical passages

Prismriver, the independent Lean 4 research by Aniva and Wang, already uses signed letter-step and semitone coordinates. Our v0.62 source-derived replicas tie on 625 scalar and 50,625 two-coordinate interval cases. We also investigated reversible written pitch coordinates, preserving the difference between C-sharp and D-flat whenever spelling matters. The actual upstream library was not executed; the source comparison is not an independent replication of our claims. Lewin's work on musical transformations and de Clercq's six-based minor are important precedents. Our focus is comparative architectural and educational cost, not priority for musical geometry.

The v0.65 corpus contains five short source-derived pitch reductions (Beethoven's Ode to Joy, Bach's BWV 846, Frère Jacques, Greensleeves and Scarborough Fair) and three constructed exercises. Across 5,040 profile workflows, the local-output forced interface uses 120,096 representation operations; signed forced uses 60,336; retained local uses 42,516; cached local uses 26,136. Common music work and cache resources are separate. The cached absolute alternative uses 26,712. When external outputs are required, the uncached absolute model beats the uncached local model (90,216 vs 113,346). With equal runtime resource weights, cached absolute also narrowly beats cached local (60,696 vs 61,200). This is why the relevant frame, not a universally preferred storage format, is the principle. These excerpts are not a representative statistical sample or full notation/fingering assessment.

## 9. What does a beginning musician need to learn?

Compare students starting without prior investment in either mathematical language. Both should acquire the same musical competencies. In v0.66 we declare eight bounded objectives: melody, harmony, construction, guitar pitch locations, notation information, modal geography, editing and descriptive knowledge. We count prerequisite entries and reuse them when new objectives are acquired, assuming perfect retention.

| Matched curriculum comparison | Specialized | Unified |
|---|---:|---:|
| Siloed local, fine entries | 62 | 30 |
| Shared rules, local | 40 | 30 |
| Preselected local, fine | 33 | 30 |
| Preselected local, grouped | 30 | 29 |
| Preselected external, fine | 33 | 31 |
| Preselected external, grouped | 30 | 30 |

All seventeen necessary domain entries are preserved in the fine-grained model. The 22 additional associations in the siloed model are stipulated instructional associations, not 22 distinct laws that every musician must learn. The strongest comparisons give both sides shared rules and equivalent supplied choices. An architecturally equivalent conventional curriculum ties. Grouping inverse rules into lessons can narrow the apparent advantage. The counts are not measured lesson hours or minimum cognitive units.

The v0.67 audit examines all 255 nonempty subsets of eight objectives. Even when the full grouped external curriculum ties at 30 entries, the unified profile uses fewer entries for 60 subsets and ties for 195. This is useful for thinking about partial curricula, but not a probability distribution over students. Curriculum order affects the timing of acquisition; final sets remain invariant under perfect retention. A learner may need fewer new entries in one subject because they learned extra prerequisites earlier. We cannot infer actual human transfer from raw set overlap.

## 10. What remains to be tested

The educational companion sets out the formal curriculum model, its strongest controls, and a proposed randomized comparison with well-taught conventional curricula. We would measure equivalent task accuracy, time to competency, transfer, retention and observable boundary errors. No learner data have been collected; independent curriculum review, a feasibility pilot, consent and appropriate ethics review are needed. Do not infer a percentage reduction in human learning time from these experiments.

Migration is a separate question. A unified internal language may reduce recurring internal code switches, but existing learners, scores and collaborators can require initial retraining and continuing external translation. AI may reduce those costs but adds verification and cannot restore unspecified source information. A migration break-even has not been measured. Future work also includes direct pinned Prismriver execution, broader scores, full notation and contextual chord contracts, and deeper assessment of four partially audited compression mechanisms.

## 11. Conclusion

A collection of locally optimized musical representations is not necessarily a globally optimized architecture. Preserve the mathematical geography and all genuinely useful musical information; make independent compression, function and description available without unnecessary foundational code changes. The goal is more knowledge of music, not less. The formal evidence is conditional, the quantitative evidence bounded, and the educational benefit remains an empirical question.

**Research checkpoint:** v0.67 assessment commit `8265c35`; latest new mathematical module v0.66 at `421f98d`. Author-supplied screenshots show v0.67 Lean/Python #102, browser #47 and Pages #99 successful. The v0.67 recovered audit reports 400 passing available Python tests, 481 theorem/lemma declarations across 30 of 62 root imports. The other 32 imports were not individually inventoried. This publication adds no proofs and does not independently rebuild Lean. See the [research hub](https://bsteele76.github.io/musical-coordinates/research/) and [repository](https://github.com/Bsteele76/musical-coordinates).

## Selected references
- David Lewin (2007 edition). [Generalized Musical Intervals and Transformations](https://doi.org/10.1093/acprof:oso/9780195317138.001.0001).
- Trevor de Clercq (2021). [The Logic of Six-Based Minor for Harmonic Analyses of Popular Music](https://mtosmt.org/issues/mto.21.27.4/mto.21.27.4.de_clercq.html).
- Leni Aniva and Claire Wang (2026). [Prismriver: Formalization of Music Theory and Algorithmic Composition in Lean 4](https://arxiv.org/abs/2606.19936).

[Full references and research lineage](https://bsteele76.github.io/musical-coordinates/research/references/). These works provide relevant precedents; none independently validates the efficiency comparisons reported here.
