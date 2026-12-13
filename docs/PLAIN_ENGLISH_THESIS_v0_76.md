# Is there a more efficient way to represent music?

**Musical Coordinates · Research paper v0.76 · December 13, 2026**  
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

Other open questions include direct pinned Prismriver execution, broader scores, full notation and contextual chord contracts, and deeper assessment of four partially audited compression mechanisms.

## 11. Is changing the standard worth it?

Intrinsic efficiency and adoption economics are distinct. A historical standard offers valuable access to collaborators, scores, courses and software. But using that network does not necessarily require retaining every representational convention internally. Remaining is not necessarily free: internal code switching and corrective acquisition can recur. Compare prospective alternatives, not past expenditures. A beginner must learn one foundation or another; an experienced musician may transfer existing musical knowledge, but may also need to learn a new interface or terminology.

The v0.69–74 studies model the conditions under which migration, rather than remaining, is economically preferable. In one illustrative five-year network example, the native availability required for break-even falls from 40% to zero when cross-standard interoperability is complete and inexpensive. This is a conditional threshold, not an estimate of current adoption. The v0.71 matched local beginner comparison counts 33 versus 30 prerequisites; for a fully trained musician with complete semantic transfer, remaining requirements tie at zero. A conservative domain-only transfer assumption instead leaves 13 new mathematical entries. These are declared entries, not hours or dollars.

Exact conversion is distinct from interpretation. In v0.72 all 1,536 tested numerical view conversions preserve supplied registered musical data and metadata. A simple consistency test accepts 9,600 candidate interpretations that do not match the original omitted context. Software or AI can assist, but cannot guarantee recovery of unspecified information. The expected cost of errors, verification and correction must be considered, and both architectures receive the same available technological improvements. No actual language model was evaluated.

## 12. The same language should explain and operate on music

In v0.73, native coordinate commands and a conventional direct interface share a mathematical engine. In 29,880 workflows, 209,160 task outputs agree with an independently implemented reference calculation. A forced inclusive, home-relative numerical interface performs 101,952 additional adapter operations under a local contract; both direct interfaces perform zero. Under required external outputs the direct interfaces still perform 184,260 adapter operations. Both generic interface styles support the eight tested configurations without feature-specific code changes. The name-based adapter needs a new mapping for an interval-chain command; a typed adapter avoids that mapping. These are measured prototype properties, not developer hours or evidence that one nomenclature is uniquely extensible.

A musician who understands permanent points, distances and reference frames could potentially understand the mathematical behavior of a fretboard, composition tool or AI-directed operation. A developer could implement the same mathematical relationships without learning an unnecessary second set of semantic conventions. Different visual or auditory interfaces remain useful. The objective is shared semantics, not identical human and machine syntax. Human knowledge transfer and engineering productivity remain hypotheses to test.

## 13. Adoption can be individual, partial and reversible

The v0.74 four-state model considers neither, either or both architectural corrections. In 432 stipulated economic settings, flexible incremental adoption beats the best deferred all-or-nothing strategy in 109 and ties in 323. Mandatory one-at-a-time staging is worse than deferred full adoption in 178. Reversible policies can be preferable when future compatibility changes, but the model assumes known future costs, no terminal value and stipulated feasibility. It is not a prediction of real-world adoption or a valuation of learning from trials.

Economic value and its distribution also differ. In the v0.75 closed musician–educator–developer model, 44 of 216 illustrative cases favor adoption for the combined group while the musician prefers remaining. A licensing fee can transfer benefit without changing total resources consumed. This does not establish social welfare or imply that each individual creates the full portfolio benefit. Price each cost event once; do not count eliminated internal translations again as technological savings.

## 14. Conclusion and research boundary

A collection of locally optimized musical representations is not necessarily a globally optimized architecture. Preserve musical information, genuinely useful compression and rich contextual descriptions. Separate intrinsic structure from historical network advantages, and compare future costs rather than assume either that remaining is free or that adoption is always beneficial. The same mathematical language can underlie human explanation and software operations. The formal results are conditional, the computational results bounded, and the educational and economic advantages require empirical measurement.

**Publication checkpoint:** v0.75 assessment `6e719ee`; v0.74 mathematical checkpoint `5382fdd`. Author-supplied screenshots show Lean/Python #112 and browser #55 green for v0.75; Pages #108 was green for v0.74, and v0.75 Pages status was not visible. The recovered inventory contains 560 theorem/lemma declarations in 36 of 68 imported modules (32 not individually inventoried); 527 available local regression tests passed in v0.75. These are not counts of independent discoveries, participants or actual learner trials. No new Lean statements or regression execution are claimed for publication v0.76. See the [economic assessment](https://github.com/Bsteele76/musical-coordinates/blob/6e719ee/docs/ECONOMIC_ASSESSMENT_v0_75.md) and [research hub](https://bsteele76.github.io/musical-coordinates/research/).

## Selected references
- David Lewin (2007 edition). [Generalized Musical Intervals and Transformations](https://doi.org/10.1093/acprof:oso/9780195317138.001.0001).
- Trevor de Clercq (2021). [The Logic of Six-Based Minor for Harmonic Analyses of Popular Music](https://mtosmt.org/issues/mto.21.27.4/mto.21.27.4.de_clercq.html).
- Leni Aniva and Claire Wang (2026). [Prismriver: Formalization of Music Theory and Algorithmic Composition in Lean 4](https://arxiv.org/abs/2606.19936).

[Full references and research lineage](https://bsteele76.github.io/musical-coordinates/research/references/). These works provide relevant precedents; none independently validates the efficiency comparisons reported here.
