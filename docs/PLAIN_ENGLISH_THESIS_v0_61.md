# Is there a more efficient way to represent music?

**Musical Coordinates · Research paper v0.61 · December 13, 2026**  
Robert Steele (Bob Steele) · Preliminary research, not peer reviewed

## Abstract
Music theory contains useful specialized representations, but optimizing each representation separately does not necessarily optimize the whole system. Musical Coordinates separates permanent contextual points, signed distances and absolute pitch orientation. We investigate two architectural problems: inclusive ordinal measurement and movable point identities, and unnecessary coupling of absolute and contextual reference frames. Formal models and finite benchmarks show when correcting these properties eliminates redundant work while preserving specified musical information. Existing remedies can eliminate much of the original overhead; shared compression and caching are valuable on either architecture. Yet even perfect local remedies may require additional translation between activities. We distinguish these integration costs from musical work, from necessary external output, and from migration economics. The evidence supports a conditional architectural claim, not a universal efficiency percentage or a measured human learning advantage.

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

## 7. Implications and open questions
Mathematical musical spaces long predate this project, including Lewin’s generalized intervals and transformations. De Clercq’s six-based minor provides a concrete existing precedent for retaining relative identities, and Aniva and Wang’s Prismriver provides an independent Lean 4 formalization of musical theory. Our particular research question concerns architectural costs and workflow integration. Direct comparison with Prismriver remains future work.

Specialize in genuinely different musical information: rhythm, harmony, construction, physical geometry and listening. Do not needlessly specialize the mathematical address of the same relationship. This suggests a more reusable foundation for education, but learning time, transfer and error rates must be measured with people. The next intrinsic investigations include independent implementation comparisons, harmonic-function categories, complete contextual chord grammar and more representative musical passages.

Migration is a separate question. A unified internal language may reduce recurring internal code switches, but existing learners, scores and collaborators may still require initial retraining and continuing external translation. AI-assisted adapters may reduce these costs; missing source information remains missing. Neither the break-even time nor a universal adoption recommendation has been established.

## 8. Conclusion
A collection of locally optimized musical representations is not necessarily a globally optimized architecture. Correcting the underlying mathematical problems can preserve independent compression while reducing unnecessary corrective knowledge, translation and integration work. The strongest claim is conditional on the information contract, permitted optimizations and cost model. The evidence concerns architecture, not ownership of familiar terms; a conventional implementation that adopts the same structural properties may tie.

**Research checkpoint:** v0.60 repair commit `aadc390`; Lean/Python workflow #95 and Pages #92 shown successful in the project author's GitHub Actions screenshot. The reported 314 Python tests were run locally for v0.60. See the companion formal thesis, evidence ledger, theorem inventory and references for scope and reproduction. [Repository](https://github.com/Bsteele76/musical-coordinates) · [Research hub](https://bsteele76.github.io/musical-coordinates/research/).

## Selected references
- David Lewin (2007 edition). [Generalized Musical Intervals and Transformations](https://doi.org/10.1093/acprof:oso/9780195317138.001.0001).
- Trevor de Clercq (2021). [The Logic of Six-Based Minor for Harmonic Analyses of Popular Music](https://mtosmt.org/issues/mto.21.27.4/mto.21.27.4.de_clercq.html).
- Leni Aniva and Claire Wang (2026). [Prismriver: Formalization of Music Theory and Algorithmic Composition in Lean 4](https://arxiv.org/abs/2606.19936).

[Full references and research lineage](https://bsteele76.github.io/musical-coordinates/research/references/). These works provide relevant precedents; none independently validates the efficiency comparisons reported here.
