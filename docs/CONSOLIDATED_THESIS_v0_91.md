# Musical Coordinates: an invariant geography for musical knowledge

Robert Steele (Bob Steele) · Research publication draft v0.91 · December 14, 2026

**Status:** Preliminary, author-led research; not peer reviewed. Mathematical statements are restricted to their formal domains. Finite experiments are constructed computational comparisons, not observations of learners. Baseline commit `23b8347` (successful Lean/Python #131, browser #70, Pages #128, as shown in the author's screenshot). This edition consolidates prior work; it introduces no new Lean theorems and reports no human trial.

## Abstract

Can pitch knowledge be organized so that learning one musical activity builds directly on knowledge acquired in another? Musical Coordinates proposes permanent relative pitch identities, signed displacements and independently accessible absolute and relative frames. In twelve-tone equal temperament (12-TET), these distinctions support a repeating lattice with semitone and fourth/fifth axes, selective views, and context-specific conventional readouts. We distinguish necessary semantic properties from a preferred drawing, information sufficiency from human effort, and local task efficiency from global acquisition and reuse. Matched computational comparisons reveal conditional reductions in identity churn, bridge recovery, materialized records and repeated prerequisite exposure, while equivalent conventional cores and generative formulas can tie. We propose beginning-learner-first curricula that retain conventional literacy and connect shared principles with general education. The cognitive advantages are hypotheses, to be tested against strong instructional controls. The paper's contribution is a synthesis of an explicit pitch representation, its formal contracts, auditable benchmarks and a prospective educational research program, not a proof of universal superiority.

## 1. The objective: optimize future learning

The decision facing an experienced performer is not the decision facing a beginner. The former already possesses substantial procedural and representational knowledge; the latter must acquire it. A rational decision to retain an existing system does not establish that recreating its acquisition path is optimal for a child. The community's need for mutually understood communication is a third objective. Historical repertory, conventional notation and teachers' expertise deserve preservation; they need not dictate every internal data representation.

Three design rules guide the project: (1) don't ordinalize — coordinatize; distinguish a permanent point from a measurement relative to a chosen origin; (2) once the landscape is known, don't triangulate — avoid requiring absolute realization for a purely relative task; (3) optimize for knowledge, not nostalgia — evaluate beginner acquisition and lifetime usefulness while accounting for compatibility. These are design objectives, not claims about every teacher's motivation or every historical notation's inferiority.

The comparison concerns pitch relationships in a defined model. Music also involves duration, rhythm, articulation, meter, timbre, expressive intonation, musical syntax and cultural practice. An efficient pitch representation is not a complete musical education.

## 2. First correction: point identity is not distance from home

Use the seven diatonic offsets D = {0,2,4,5,7,9,11} in a fixed twelve-class foreground. Assign permanent diatonic IDs 1 through 7 to these positions in order. A modal home h is selected independently. For zero-based diatonic indices i and h, the conventional inclusive degree is 1 + ((i−h) mod 7). It is a useful readout of tonic relationship, not a unique invariant point key when h can vary freely.

For registered chromatic positions p and q, signed distance is d(p,q)=q−p. Then d(p,q)+d(q,r)=d(p,r). Inclusive interval counts have a different composition law and a conventional generic third is not necessarily four semitones. Both conventions can encode useful information; generic interval quality and spelling can distinguish relationships that equal-tempered pitch alone cannot. Our proposal makes uniform chromatic displacement directly available and retains spelling when required.

| Permanent identity | In C collection | Degree from Do | Degree from La |
|---|---|---:|---:|
| Do / 1 | C | 1 | 3 |
| Mi / 3 | E | 3 | 5 |
| La / 6 | A | 6 | 1 |

The ambiguity is not inevitable when context is retained. With h, the inverse i=(degree−1+h) mod 7 is exact. The formal obstruction concerns the ordinal alone. If a key is invariant to freely changing h and a, and distinguishes points, it factors through permanent point identity (v0.78). This permits any equivalent labels, including conventional labels used in a fixed reference chart.

## 3. Second correction: distinguish stars and planet

Let r be a registered local pitch, A the registered alignment, and s=A+r the absolute realization. The public collection clock uses A=1, A♯=2, B=3, C=4, continuing chromatically to G♯=12; this is not the internal C-zero pitch-class integer. Here a=A mod 12 is the alignment residue in a consistent numeric frame. The seven foreground points have selectable modal homes, while the five complementary chromatic positions also retain identities. The user-facing modal numbers 1 through 7 run Ionian, Dorian, Phrygian, Lydian, Mixolydian, Aeolian, Locrian. Thus collection 4, home 6 is A Aeolian. A third control provides registration; pitch class by itself does not determine octave.

A purely local registered distance needs no absolute alignment: (A+q)−(A+p)=q−p. If endpoints belong to different alignments A and B, their cross-frame distance is (B−A)+(q−p). Absolute outputs, alignment changes and cross-frame comparisons legitimately require context. Neither plane is a new acoustic dimension. The star/planet metaphor expresses semantic reference frames, not literal celestial mechanics. Conventional musicians can and do use relative operations without absolute conversion; the theorem does not claim otherwise.

## 4. Local remedies and the strongest baseline

Roman numerals describe tonic-relative harmony; Nashville notation supports transposable chord charts; solmization can organize auditory relationships; staff notation provides a rich performance interface; familiar patterns provide rapid recognition. Six-based minor preserves important relative-major/minor correspondences (de Clercq 2021, below). These are genuine functions, not merely defects. We grant portable local optimizations, and in v0.85 explicitly set isolated-task costs equal for the comparison. If one alternative has a local advantage, it must enter the total-cost comparison rather than be ignored.

A musician can retain a shared invariant core while speaking conventional terminology. An equivalent implementation is a valid control, not a result to exclude by definition. Conversely, using several proficient specialized representations does not itself demonstrate that their keys preserve identity under context change. The empirical prevalence of each mental strategy is unknown.

## 5. Constructing one generative pitch geography

On integer coordinates x,y define L(x,y)=x+5y; x increases rightward and y downward. Horizontal travel is +1 semitone and vertical travel +5. Pitch class is L mod 12. For absolute registered output add A. A translation (u,v) adds u+5v; modulo 12 this selects an alignment. Both individual axes traverse the full set of pitch classes. The 12×12 periodic tile presents 144 grid cells but only 12 pitch identities; each class occurs 12 times. L(x+5k,y−k)=L(x,y), so the registered projection is redundant. A grid cell is not recoverable from pitch class alone.

A row gives the chromatic cycle when register is suppressed, a column the fourths cycle (reversed fifths modulo 12), and a registered row an integer line. Wrapping both axes yields a torus; the sphere is a teaching metaphor, not an equivalent topology. Among distinct undirected constant interval representatives 1..6, only 1 and 5 are coprime to 12. Thus requiring each of two distinct axes to traverse all 12 classes uniquely selects this pair up to order/reversal. The requirement is a design choice, not a universal optimum. The v0.84 graph audit finds {2,3} shorter on an unweighted pitch-class path metric than {1,5} (mean 1.5 vs 1.667). Tonnetz-style third/fifth geometry is a valuable alternative view, especially for harmony.

The seven/five foreground can be exposed selectively; the twelve-class plane remains available even without a diatonic foreground. On an instrument with open-string pitch b at row y and fret f, setting x=f+b−A−5y gives A+L(x,y)=b+f. Thus guitar tuning irregularities enter the physical projection, not the abstract geography. This says nothing about optimal fingering. Rhythm, spelling, voice order, register, dynamics and instrument constraints must be retained if the requested output depends on them.

## 6. Information organization: visibility, churn and overlap

A view V of a state S is sufficient for an answer R precisely when equal views imply equal answers (v0.79). A hidden field is harmless only for tasks whose answers do not depend on it. Panning or changing a selected home can preserve the underlying data even though a display changes (v0.80). No theorem assigns zero cognitive cost to panning. A finite view cannot magically hold unlimited detail at once.

In the Phrygian-to-Aeolian example, the triad on point 3 is 3–5–7, and the triad on point 6 is 6–1–3. Mi is a shared point (E in collection 4). Its root-relative ordinal changes from 1 to 5 if each root is selected as the origin. Its permanent identity does not. A conventional fixed-tonic chart can also preserve this identity. The problem is not all changes of viewpoint, but changes of the foundational key when the underlying relationship did not change.

The v0.85 finite audit counts 42,336 diatonic ordinal changes across home-changing transitions and 77,616 absolute realizations changed on relative points across alignment-changing transitions; permanent relative labels remain fixed. These are label changes, not separate mandatory mental operations. With uniform independent context, a raw degree has seven candidate points (log2(7) ≈ 2.807 bits of conditional uncertainty); an absolute pitch class has twelve (log2(12) ≈ 3.585 bits). Context can resolve both. This is information displacement, not necessarily irreversible loss.

In its static workflow regime, the specified patchwork preserves 19,152 of 107,604 shared point occurrences directly under a typed-key contract. The permanent-key and convergent controls preserve all 107,604; a common absolute or tonic chart also ties when its relevant origin remains fixed. A precomputed bridge cache removes online codec calculation but accesses translation keys. Batch transformations, alternative semantic keys and retained shared state can change the comparison. Counts of occurrences are not independent facts or milliseconds.

## 7. Knowledge economics: acquiring structures rather than all answers

For known fact set K and task requirements Q, the new materialized keys are Q minus K; shared keys are Q intersect K. The v0.86 finite query contract finds 4,312 private table records, 1,953 native-pooled records and 325 permanent semantic records. Both conventional and coordinate formula generators need zero precomputed answer records and generate the withheld answers. No unconditional memory or learning advantage follows from record counts. The useful distinction is between retaining individual answers, retaining rules, and organizing the rules and their readouts in a stable common structure.

Earlier v0.80–82 models show why an honest total cost must include more than arithmetic. Selective exposure retained 29,673 correct answers with 30.37% fewer exposed field occurrences; retaining shared information saved 49.73% field acquisitions relative to isolated tasks under v0.81. All retained strategies can benefit. In the v0.82 static interleaved example component reuse reduces arithmetic from 54,288 to 33,792, but equal-weight total work increases from 126,864 to 151,728; arithmetic-heavy weights reverse the comparison. No weighting is measured human time. An optimal hybrid may combine navigation, calculation and automatic recall. The architecture is meant to support all three.

For equal local work compare setup, acquisition, translation, retrieval, navigation and maintenance. If the conventional local advantage exceeds switching savings, the conventional workflow can win. Avoid charging a cached lookup, label change and equivalent reconstruction as three independent mandatory operations.

## 8. Beginner-first instruction with conventional literacy

Teach the common mathematical landscape selectively: landmarks and sound, directed distances, selectable home, fourth/fifth relationships, independent stars and register, then applications and physical mappings. Progressively expose the same structure rather than requiring a complete diagram on the first day. Conventional notation can be introduced as soon as it is useful, without making it the sole foundational key.

The matched v0.87 model includes eight shared foundations, six compatibility units and eight application units. All strategies eventually acquire the same 22 units. In the balanced optimized schedules, foundation-first makes all modeled mathematical prerequisites available at unit 8 rather than 16, while task-first reaches first conventional communication at unit 6 rather than 10. Both tie on combined readiness cost (177); delaying all bridging scores 206. Cost weighting changes the winners. This is a scheduling result under assigned unit costs, not evidence that children learn twice as fast.

The educational claim can be evaluated even if conventional nomenclature remains dominant. Compare geography foundation G plus bridge B and switching S_G against legacy foundation L plus integration I and switching S_L. Geography-first wins when G−L+B < I+S_L−S_G (equal other costs). AI and deterministic translation may lower bridge costs, but this is a scenario, not a forecast or requirement. Context-complete codecs can be reversible in either direction; the potential pedagogical asymmetry is learning an encoding after acquiring a structure versus constructing the structure from specialized encodings. That asymmetry must be tested.

## 9. General education: one reusable mathematical dataset

Music historically belonged to the mathematical quadrivium alongside arithmetic, geometry and astronomy. This motivates, but does not prove, the modern educational proposal. The same pitch dataset supplies integer displacement, modular cycles, weighted grids, translations, periodicity and ideal acoustical ratios. In 12-TET, f(n)=f0·2^(n/12) provides a direct connection between additive pitch steps and multiplicative frequency. Real instruments, tuning and perception require additional physical knowledge.

| Subject | Shared structure | Conventional barrier or useful control |
|---|---|---|
| Mathematics | Uniform signed pitch line | Natural letters have unequal semitone steps; full interval quality can recover distance. |
| Geography | Landmark and measurement origin | A tonic-relative number without home cannot recover a fixed point. |
| Astronomy | Offset frames and cyclic transformations | Absolute pitch alone omits relative alignment; physical rotation is only an analogy. |
| History | Signed line and origin | BC/AD has no year zero; astronomical normalization preserves dates. History itself is not periodic. |
| Physics | Ideal frequency ratios and octave doubling | Conventional acoustics already teaches these; connect to the same operational coordinates. |
| Computing | Arrays, modular arithmetic, algorithms, graphs | Integer pitch-class notation already supports numeric operations; it is a legitimate equivalent control. |
| English / language | Referent vs encoding and translation | Enharmonic spelling can carry information absent from pitch class; natural-language translation is not a bijective codec. |

In v0.88's six selected exercise families, nine core bundles occur 35 times and 17 local bundles remain. Full reuse reduces an illustrative ledger from 52 to 26 units; incomplete reuse and bridge costs can reverse the result. The original ledger does not include history or language as extra counted subjects; the expanded audit treats them as examples. The 3,257-state comparison includes favorable controls: absolute pitch-class pairs already determine directed cyclic distance, complete historical labels recover years, and pitch-only encoding can lose spelling. We do not establish that conventional notation causes music's institutional status in schools. The hypothesis is that making shared mathematical operations directly available may improve cross-subject integration. Neither mathematical overlap nor a coherent visual analogy guarantees transfer.

## 10. Cognition: the final, independent question

A generative memory palace is our name for a landscape where locations and distances have semantic meaning and can generate answers, not merely arbitrary mnemonic associations. A learner may navigate it visually, verbally, tactilely or auditorily. Stable cues and structured knowledge could improve retention and generalization; mental navigation may also be slow, unnecessary or cognitively demanding. A learner may recall a practiced answer directly. No universal learning style or guaranteed spatial advantage is asserted.

The v0.83 targeted literature register is not a systematic review. Research on transfer emphasizes multiple contexts and prior understanding; it motivates explicit cross-context exercises rather than automatic transfer claims (National Research Council 2000; National Academies 2018, below). External research is not replication or endorsement of this project. Musical task learning, cross-domain transfer and retention must be measured independently. A null, negative or heterogeneous result would constrain the educational thesis without invalidating the formal identities.

## 11. Experimental platform and prospective tests

The v0.89 laboratory provides four candidate instructional conditions: A optimized conventional instruction; B integrated lattice with conventional absolute labels; C permanent identities and separated frames taught via tables/rules; D the relative visual geography. Common forms have 64 scored items plus four lead-ins, with 48 practice items and eight exploratory nonmusical questions per form. These are candidate instruments, not validated psychometrics. B/D differ in framing and labels; C/D differ in interaction and display; A/D compares packages rather than isolated causes. The common absolute response format may favor prior conventional literacy. Instructional equivalence needs independent review.

The v0.90 protocol proposes a 40-adult feasibility pilot, balanced allocation and alternate-form order, candidate math baseline, fixed-context switching blocks, immediate and seven-day assessment. The proposed dose is four 45-minute sessions; the existing prototype is shorter. The primary future efficacy question (seven-day held-both accuracy D versus A) is separate from feasibility thresholds. Missing score bounds do not replace confidence intervals or causal analysis. The public simulator uses synthetic data only; the laboratory is an adult demonstration with voluntary local exports, not recruitment or a trial. No participants have been tested. Eligibility, accessibility, musical baseline, allocation concealment, material matching, consent and appropriate independent ethics review remain prerequisites; work involving minors requires separate safeguards. A feasibility sample is not a powered efficacy test. Curriculum ordering and bidirectional transfer merit separate controlled experiments.

## 12. Adversarial review and conclusion

The strongest defensible result is conditional: a pitch geography that requires permanent distinguishable identities, invariance to home/alignment changes and independently recoverable readouts must implement those semantic distinctions in some form. We supply one constructive realization and quantify selected representational consequences against declared controls. We do not establish a unique data structure, shortest path geometry, optimal notation for every task, or universal pedagogical superiority. Related mathematical music theories predate this project (e.g., Tymoczko 2006). Originality must be assessed at the level of the proposed combination and specific formal contracts, not by claiming to invent geometry or relative pitch.

The publication is falsifiable at several levels. A counterexample to a formal statement under its assumptions requires a mathematical correction. A matched implementation tying or beating a benchmark requires revising its scope or cost claim. If equally well taught beginners show no benefit, a cognitive or curricular hypothesis must be narrowed or rejected. Existing musicians need not change their cognition for the proposal to be useful. A common landscape is an architectural option for teaching future learners, not a compulsory replacement of all musical language.

See the [claim-level evidence index](EVIDENCE_INDEX_v0_91.md), [adversarial review](ADVERSARIAL_REVIEW_v0_91.md) and [educational research guide](EDUCATIONAL_RESEARCH_GUIDE_v0_91.md). The complete source tree, formal declarations and exact benchmark data remain available at the baseline commit. Read the [v0.84 mathematical synthesis](CONSOLIDATED_THESIS_v0_84.md) for additional derivations and earlier lineage; [v0.85](REPRESENTATIONAL_INVARIANCE_v0_85.md), [v0.86](KNOWLEDGE_ACQUISITION_v0_86.md), [v0.87](CURRICULUM_ECONOMICS_v0_87.md), [v0.88](INTERDISCIPLINARY_OVERLAP_v0_88.md), [v0.89](LEARNING_LAB_v0_89.md) and [v0.90](PILOT_PROTOCOL_v0_90.md) give the detailed contracts.

## Selected external references and reproducibility

These selected sources were checked against accessible abstracts or publisher pages for this edition; the broader bibliographies in the archived supplements are not newly validated here.

- Dmitri Tymoczko (2006), [The geometry of musical chords](https://pubmed.ncbi.nlm.nih.gov/16825563/), Science 313, 72–74. DOI 10.1126/science.1126287. Prior geometric models of chord relationships, distinct from our pitch-lattice contract.
- Trevor de Clercq (2021), [The logic of six-based minor for harmonic analyses of popular music](https://mtosmt.org/issues/mto.21.27.4/mto.21.27.4.de_clercq.html), Music Theory Online 27(4). A strong relative-notation precedent and comparator.
- National Research Council (2000), [How People Learn, chapter 3: Learning and Transfer](https://www.nationalacademies.org/read/9853/chapter/6). Context and flexible transfer; not a trial of Musical Coordinates.
- National Academies of Sciences, Engineering, and Medicine (2018), [How People Learn II](https://www.nationalacademies.org/read/24783/chapter/5). Knowledge and reasoning across contexts; no direct effect estimate for our intervention.
- Eldridge et al. (2016), [CONSORT extension to randomized pilot and feasibility trials](https://www.bmj.com/content/355/bmj.i5239). Methodological guidance for feasibility reporting; not approval of this protocol.

Reproduce at the [baseline source checkpoint](https://github.com/Bsteele76/musical-coordinates/tree/23b8347). The pinned Lean toolchain and Mathlib dependency are defined in the repository. Run `lake build`, `python3 tests/check_proof_holes.py`, `python3 -m unittest discover -s tests -p 'test_*.py' -v`, and `node --test integration/model/*.test.js`. For hosted browser checks use the repository workflow instructions. See [GitHub Actions](https://github.com/Bsteele76/musical-coordinates/actions) for verification; this publication does not claim independent replication. The cumulative count of 720 inventoried/new declarations is a historical project tally, not 720 distinct proven educational claims.

Suggested citation: Steele, Robert (Bob Steele). 2026. *Musical Coordinates: an invariant geography for musical knowledge*. Research draft v0.91. https://bsteele76.github.io/musical-coordinates/research/v091/ . No DOI or peer-reviewed publication status is claimed.
