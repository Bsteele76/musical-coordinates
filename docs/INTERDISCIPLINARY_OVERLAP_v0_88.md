# Musical Coordinates v0.88 — Music as a foundational educational discipline

Robert Steele (Bob Steele) · December 14, 2026 · Preliminary research, not peer reviewed. Built on author-reported verified v0.87 commit `683702c`. This supplement preserves the earlier pitch-geometry, invariance, acquisition and curriculum work.

## 1. Vertical and horizontal integration

A beginner's education is the objective, not compulsory migration of established musicians. Vertical integration reuses a permanent musical geography across melody, harmony, ear training, voice leading and instrument mapping. Horizontal integration asks whether a mathematical principle taught in music can also support another school subject, and vice versa. Keep seven continents and five oceans as twelve permanent relative identities; the star plane supplies absolute alignment, modal home is a separate choice, and register is preserved when needed. A construction root is a local choice, not a new global identity. A child can learn these ideas through selective, audible and manipulable views instead of memorizing a full lattice at once.

This work does not claim that music is identical to mathematics or that ordinary music courses never teach common principles. An optimized conventional course explicitly teaching the same mathematical kernels, stable identities and independent frames is an equal control. Conventional literacy remains useful for communication and is included in the modeled music-local units. We do not require existing musicians to transition or assume AI will eliminate the compatibility cost.

## 2. Shared mathematical kernels, not mere metaphor

The audit uses nine deliberately scoped concept bundles. A shared key represents an identified common mathematical operation, not measured psychological equivalence or an independent bit of information.

| Kernel | Musical instance | Nonmusical instance |
|---|---|---|
| Identity | Mi remains Mi when modal home moves | An address remains an address when a route starts elsewhere |
| Displacement | Registered pitch q minus p | Signed number-line movement |
| Translation | Transpose both endpoints by a | Shift both locations by a |
| Frame | Absolute realization s = a+r (mod 12) | Convert between offset coordinate frames; the cyclic example uses a 12-slot dial |
| Cycle | Semitone wraparound | Clock or circular-buffer arithmetic |
| Grid | Registered pitch x+5y | Weighted integer-grid movement with the same projection |
| Register | Quotient and residue of pitch index | Distinguish a clock reading from elapsed full cycles |
| Composition | Successive transpositions | Add successive displacements |
| Octave ratio | Ideal octave multiplier 2^k | Repeated doubling or halving of frequency |

The Lean module provides eight declarations covering address recovery, displacement invariance, frame inversion, cyclic composition, weighted grid differences, quotient/remainder registration, shared prerequisite inclusion and conditional bridge economics. The Python audit adds exact rational octave checks and bounded iterative reference checks. The kernels are mathematical commonalities only within their stated domain. The existence of a shared abstract operation does not imply automatic transfer to a new application.

### Worked examples

- A child knows two registered addresses 4 and 9. Their signed displacement is +5. Shift both by 3: 7 and 12 still differ by +5. In the pitch lattice, the same registered transposition preserves the interval. In a number-line activity, it preserves displacement. Do not replace an endpoint's identity with the displacement itself.
- On a 12-slot dial, start at index 10 and move +5: the residue is 3. In music this is a pitch-class shift; in computing it is a circular-buffer index. The registered endpoint is 15, not 3; quotient 1 and residue 3 together recover 15.
- A grid step of (+2,+1) has weighted displacement 7 with weights (1,5). This is not the Euclidean distance between the two grid cells. Distinct grid addresses (5,0) and (0,1) have the same pitch projection. The lattice encodes pitch relations, not all properties of physical space.
- In the ideal octave model, two octave steps multiply a frequency by 4; an octave down divides by 2. Equal-tempered fourth and fifth multipliers are approximately, not exactly, 4/3 and 3/2. Timbre, amplitude, perception, wave propagation and real instrument behavior require other knowledge. Neither pitch class nor an abstract grid supplies those facts.

## 3. Matched scope and acquisition ledger

Six subject exercise families are selected, rather than claiming coverage of entire school subjects. Each receives the same core requirements and local units under both strategies. The nine core bundles occur 35 times across subjects; the 17 local bundles occur once each. See the exact result JSON for all names, pairwise intersections and all local bundles.

| Exercise family | Shared kernels used | Local bundles | Shared with music |
|---|---:|---:|---:|
| Music | 9 | 5 | 9 |
| Arithmetic | 6 | 2 | 6 |
| Geometry | 6 | 2 | 6 |
| Geography | 5 | 3 | 5 |
| Computing | 6 | 2 | 6 |
| Physics | 3 | 3 | 3 |
| Total occurrences | 35 | 17 | — |

The music family is deliberately broad and contains all nine selected common kernels; the union of the five nonmusic families also contains all nine. That is a selection decision, not evidence music is uniquely privileged. In the no-reuse baseline the core occurrences are charged separately; in the full semantic reuse control they are charged once. The identical local bundles are always charged. A conventional shared-core course can tie the full reuse control. We do not compare these units with a real conventional school curriculum or count the internal difficulty of each bundle.

| Ledger | Core | Local | Total |
|---|---:|---:|---:|
| Separate subject acquisition | 35 | 17 | 52 |
| Full shared-core reuse | 9 | 17 | 26 |

This yields 26 avoided repeated core acquisitions, or 50% of total modeled units, **only under full reuse and zero additional bridge burden**. It is not a 50% time saving for students. In the music-first order, the 14 initial units contain nine core and five music-local units. Subsequent subject families add their own local bundles even when all their selected common kernels are already present. The reverse direction is equally legitimate: after all five other families, the music learner already has the nine core keys, not the five music-local bundles.

## 4. Ordering and bidirectional readiness

All 720 permutations of the six families are enumerated. The final full-reuse union and separate-subject total are invariant to order. The number of core keys available before entering music varies:

| Previously available music-core keys | Orders |
|---:|---:|
| 0 | 120 |
| 3 | 24 |
| 5 | 24 |
| 6 | 84 |
| 7 | 24 |
| 8 | 168 |
| 9 | 276 |

These are counts of curriculum orders, not probabilities of student competence. All nine are available in 276 orders under perfect abstract retention and reuse. Nothing follows about actual mastery from this counting model. There is no claim that music must come first: first-principles learning can be coordinated across subjects, and selective views can be interleaved with enjoyable practical music-making.

## 5. Partial reuse and the price of the bridge

Let r be the modeled fraction of repeated acquisition burden avoided (0 to 1), and b be an additional contextual bridge charge per subsequent subject that shares a key with an earlier subject. Every family includes identity or displacement, and all pairs overlap, so this audit incurs five bridge charges in any full order. Equal unit weights and identical local burden are assumed. Separate acquisition costs 52; shared acquisition costs 52−26r+5b. Shared acquisition is cheaper exactly when 26r > 5b. With no realized transfer and a positive bridge cost, shared instruction is more expensive. With zero bridge cost and full transfer, the full model saves 26 units. For r=1/2 and b=1, the model saves 8 units, not 26. The 30 constructed parameter scenarios contain 16 shared-lower, 1 tie and 13 separate-lower cases. These counts are not forecasts or probabilities. An optimized conventional shared-core approach with the same r and b ties. Actual transfer and cost parameters must be measured.

This is an incremental educational opportunity-cost ledger: saved instructional effort could support another topic, practice or play, but no monetary return or time saved is assigned. Local conventions can have substantial value, including communication; do not treat them as worthless merely because their reuse scope is narrower.

## 6. Connections to school instruction

The following are limited alignment examples, not a standards compliance audit, mandated age sequence or claim that a child must learn symbolic modular arithmetic in primary school.

| Source | Connection | Proposed activity |
|---|---|---|
| Common Core 5.G.A.1–2 | Coordinate axes, origin and ordered pairs | Move on an abstract pitch grid and a separate map grid |
| California mathematics 6.NS.C.6 | Signed positions on number lines and coordinate axes | Compare fixed addresses and directed moves |
| NGSS 4-PS4-1 / NSTA display | Wave patterns and their properties | Observe waves with teacher support; distinguish pitch/frequency from amplitude and other wave properties |

Proposed progression: use floor tiles, named landmarks, sound and directed movement; introduce the cyclic strip and its repetitions; introduce a second axis and independent alignment; later attach symbolic arithmetic, frequency ratios and optional conventional readouts. Make the invariant relationship explicit in both domains and practice applying it in a genuinely new setting. The formal model is a teacher's organizing framework, not a requirement to teach all its notation to children.

General learning research supports investigating prior knowledge and underlying principles, but also cautions that transfer depends on learning conditions and context. National Academies reports (2000, 2018) discuss learning across contexts, including difficulty transferring and the importance of understanding rather than just rote recall. These are background sources, not studies of Musical Coordinates. Discipline-specific vocabulary and practices remain important.

## 7. Prepare for an empirical learning lab

A subsequent release should separate near transfer (new pitches and contexts) from cross-subject transfer, and distinguish unaided performance from performance after a prompt or brief instruction. Suggested matched exercise pairs (not validated tests):

| Principle | Music example | Unfamiliar nonmusic target | Score |
|---|---|---|---|
| Translation | Transpose indices 2 and 7 by +3 | Shift two robot positions by −4 and report displacement | Correct endpoints and invariant difference |
| Cyclic identity | Pitch index 10 plus 5 | Buffer index 11 plus 4 on 12 slots | Correct residue; explain wrap |
| Registration | Distinguish indices 3 and 15 | Distinguish clock positions after 3 and 15 elapsed steps | Correct quotient/residue and explanation |
| Frame conversion | Align relative index 4 with offset 3 | Convert a location between two offset map grids | Correct direction of offset and inverse |
| Weighted grid | Compute pitch change for (+2,+1) | Compute output change of unfamiliar weighted grid | Correct weighted sum; distinguish from physical distance |

Use alternate numerical values across training and tests, include structurally different distractors and avoid teaching the target answers. Match instruction time, exercise count, feedback, notation literacy, age/readiness and baseline mathematical knowledge. Include a conventional first-principles group with the same explicit principles and a task-first comparison, and vary spatial presentation separately where practical. Test music-to-nonmusic and nonmusic-to-music; record immediate and delayed accuracy, response time, explanation quality and negative transfer. Account for prior training. For children, secure appropriate school/institutional review, consent/assent and privacy protection before collecting data. No participants, empirical observations or efficacy claims are included here.

## 8. Sources and reproducibility

- Common Core State Standards Initiative, Grade 5 Geometry: https://www.thecorestandards.org/Math/Content/5/G/
- California Department of Education, mathematics standards results (including Grade 6 signed coordinates): https://www2.cde.ca.gov/cacs/math?c0=26%2C11%2C29%2C28%2C18
- National Science Teaching Association, NGSS 4-PS4-1 display: https://my.nsta.org/ngss/DisplayStandard?id=35&view=dci
- National Research Council (2000), *How People Learn*, learning and transfer: https://www.nationalacademies.org/read/9853/chapter/6
- National Academies (2018), *How People Learn II*, overview and implications: https://www.nationalacademies.org/read/24783/chapter/3 and https://www.nationalacademies.org/read/24783/chapter/9

Run from the repository root:

```sh
python -m benchmark.interdisciplinary_overlap_v0_88
python -m unittest discover -s tests -p 'test_interdisciplinary_overlap_v0_88.py' -v
python tests/check_proof_holes.py
lake build
```

The exact JSON records 19,986 bounded reference comparisons across nine kernels, 15 pairwise intersections, 720 curriculum orders and 30 sensitivity scenarios. Eight Lean declarations are supplied, with compilation pending CI at packaging. The model deliberately separates mathematical equivalence, prerequisite overlap, assumed acquisition discount and empirical transfer. Earlier research remains intact.

## 9. Expanded comparative audit — music as a foundational educational discipline

The question is not whether conventional theory contains mathematics; it plainly does. The question is whether the learner encounters the common mathematical structure directly and consistently, or must first translate a representation intended for another purpose. A note spelling, a generic interval number, and a tonic-relative degree each have useful musical semantics. None should be mistaken for a uniform, permanent, registered chromatic coordinate. The proposed geography keeps those readouts as downstream compatibility information. A conventional course with a stable numeric foundation and independent frames is a legitimate convergent control.

### 9.1 Historical context and educational objective

The quadrivium of the medieval liberal arts curriculum, drawing on older mathematical traditions, included arithmetic, geometry, music and astronomy. The music component emphasized numerical proportions and consonance, rather than being identical to modern performance education. This is a historical precedent for considering mathematical music a general educational resource, not proof of the superiority of a modern twelve-tone system. Modern arts standards already encourage connections across disciplines. The reasons for curricular separation are multiple; this project does not establish that pitch nomenclature caused the institutional status of music. It investigates a narrower and actionable barrier: the cost of exposing common mathematical structures.

### 9.2 A common dataset across the core subjects

| Subject | Shared instructional operation | Context-limited conventional barrier | Correction and scope |
|---|---|---|---|
| Mathematics | Signed displacement on an integer number line; residues and cycles | Adjacent natural letters span either one or two semitones; inclusive generic interval numbers are not semitone distances | Use registered chromatic positions and zero-based signed displacement; diatonic degree is a separate index. Equal semitone steps refer to 12-EDO logarithmic pitch, not equal Hz differences. |
| Geography | Fixed landmarks with a changing origin; flat coordinate grids | A degree relative to a moving tonic does not uniquely identify a permanent collection landmark | Keep permanent points and measure from a selected home; retain actual map scale and geodesy as geography-specific knowledge. |
| History | Signed timeline and difference across an epoch | Conventional BC/AD years lack a year zero; inclusive interval numbering likewise does not directly equal displacement | Normalize historical labels to astronomical year coordinates; musical register is a separate signed integer line. Historical time is not periodic simply because pitch classes are. |
| English / language | Encoding versus referent; translation and ambiguity | Labels depend on convention or context; enharmonic spelling can encode information beyond pitch | Translate when communicating, keeping spelling and other metadata when needed. Natural-language meaning is not generally a reversible numeric codec. |
| Science / astronomy | Two coordinate frames, rotation, periodicity | Absolute pitch alone lacks the information necessary to identify a relative point under unknown alignment | Two independent reference frames and explicit alignment; actual astronomical motion is more complex than an ideal cyclic shift. |
| Science / physics | Frequency ratios, logarithmic coordinates, octave doubling | Natural-letter spacing is not a uniform chromatic measure; separate acoustics formulas need a mapping to operational notation | In ideal 12-EDO use f(n)=f0·2^(n/12); real tuning, timbre, amplitude and wave propagation remain additional knowledge. |
| Computing | Arrays, loops, modular arithmetic, transformations, graphs and encodings | Symbolic conventions may need parsing, normalization and context before numeric operations | Use integer coordinates or equivalent conventional integer pitch-class methods. Registered pitch and lattice indices must be supplied when required. |

This is a proposed curriculum resource, not a claim that every school lacks interdisciplinary instruction or that the selected dataset is universally best. Music provides audible feedback and rich transformations over a compact domain. Other mathematical datasets can also serve these functions. Rhythm, meter, dynamics and expression are important parts of music not exhausted by the pitch model.

### 9.3 One line, one cycle, two repeating grids

Use an integer registered coordinate n; its residue r=n mod 12 and cycle count k=floor(n/12) satisfy n=12k+r, including negative n. The seven natural diatonic offsets within a collection are 0,2,4,5,7,9,11; all twelve chromatic locations have permanent relative identities. Both clockwise and counterclockwise steps use signed displacements; a pitch class alone does not uniquely specify an octave or a directed registered motion. Changing modal home does not rename a point. On the grid, n=x+5y (before absolute alignment), and a common shift a gives the absolute realization n+a. A relative-only difference cancels a. Each 12×12 tile contains 144 positions but only 12 distinct pitch classes, each occurring 12 times. Neither the pitch class nor the weighted registered projection necessarily identifies a unique grid cell; retain explicit (x,y) if the exercise asks for that cell. The grid is a generating navigation structure, not a Euclidean pitch metric. Its doubly periodic quotient is a torus; the planet/stars imagery is a teaching analogy, not a physical model of pitch or a literal torus-shaped planet.

In a history example, year 1 BC maps to 0, 2 BC to −1, AD 1 to +1. Thus the starts of 2 BC and AD 2 are three nominal year intervals apart. This is year numbering, not a claim about Jesus' exact birth date or actual elapsed days across calendars. The conventional label retains its historical communication role. This illustrates the principle of mathematical normalization plus downstream compatibility, not an argument that historical date labels are inherently lossy.

### 9.4 Exact finite representation contracts

The supplementary Python audit uses eight explicitly scoped input/target pairs. For any encoded key, its fiber is the set of distinct target answers for that key over the enumerated domain. A deterministic decoder exists on this finite domain exactly when every fiber is a singleton. We compare a context-limited raw key, an enriched key and a coordinate key for the same target. Decodability is weaker than direct arithmetic accessibility; a singleton fiber may still require a lookup or formula. Counts are not cognitive costs, bits, independent facts or a survey of actual teaching. A context-limited raw key is not an entire conventional system. In particular a complete spelled interval with quality and direction determines semitone distance; the first probe isolates the generic step count alone. The enriched and coordinate keys may carry different quantities of information; no minimum encoding length or universal storage saving is inferred.

| Target | States | Largest raw fiber | Largest enriched fiber | Largest coordinate fiber |
|---|---:|---:|---:|---:|
| Signed chromatic displacement from generic diatonic step count | 105 | 2 | 1 | 1 |
| Permanent relative identity from modal degree | 49 | 7 | 1 | 1 |
| Permanent relative identity from absolute pitch class | 144 | 12 | 1 | 1 |
| Directed cyclic distance from absolute endpoint classes | 1,728 | 1 | 1 | 1 |
| Registered displacement from pitch-class endpoints | 625 | 5 | 1 | 1 |
| Grid cell from a pitch class | 144 | 12 | 1 | 1 |
| Signed year displacement from full BC/AD labels | 441 | 1 | 1 | 1 |
| Original spelling from pitch class (reverse control) | 21 | 1 | 1 | 2 |
| Total state occurrences (not unique facts) | 3,257 | — | — | — |

The first three raw contracts exhibit the two architectural issues: a generic ordinal step count does not supply a metric displacement, a movable degree cannot uniquely determine a permanent point, and an absolute label cannot uniquely determine relative identity across unknown alignments. The registered displacement and grid-cell probes are **shared** limitations of pitch-class-only representations, including our own if register or grid indices are omitted. They are not exclusive deficiencies of conventional music. Absolute endpoint classes already determine directed cyclic distance without alignment; this is a positive conventional control. Full BC/AD year labels are also decodable, but naïvely treating BC labels as negative years and AD labels as positive produces incorrect differences on all 220 cross-epoch ordered pairs among 441 tested pairs. Normalization corrects all 441. Conversely, pitch class alone cannot reconstruct original spelling for nine of the twelve tested pitch-class keys. Conventional spelling can be valuable metadata that the numeric foundation should preserve when relevant. All enriched keys are decodable within their declared scopes.

### 9.5 Progressive shared-data exercises

1. Use a strip of twelve labeled tiles and a drone to count equal chromatic steps, forward and backward. Compare with a natural-note-only strip to demonstrate unequal steps. Distinguish a signed displacement from a point name.
2. Use a floor map with permanent landmarks and a movable home. Repeat with a different home without changing the labels; compare with tonic-relative numbering as a readout.
3. Put a rotating twelve-point ring under a fixed star ring. Align once, predict relative movements with the absolute labels hidden, then reveal the absolute readout. Compare an offset-map exercise; distinguish physical rotation from the pitch-class abstraction.
4. Unroll a ring into an integer line, mark a reference and count both directions. Contrast a nonperiodic historical timeline with the pitch-class projection; practice conversion between BC/AD labels and signed years, and recover octave via quotient and remainder.
5. Write a simple program that renders a 12×12 pitch-class grid, applies a transposition and checks invariant directed distances. Compare a conventional integer pitch-class implementation that uses identical operations. Extend the program to preserve lattice indices and register.
6. Compare a frequency ratio of 2:1 at multiple registers; relate doubling to a twelve-semitone shift. Teach the ideal equal-tempered formula alongside limitations of the model.
7. Translate a chord between permanent relative labels, pitch integers, absolute pitch names and a chord symbol with context supplied. Ask what information each expression preserves, and demonstrate why enharmonic spelling may need separate metadata. Compare with a contextual natural-language paraphrase without asserting the translations are identical kinds of operation.

These examples extend, rather than replace, the six-subject acquisition ledger in sections 3–6. History and language are qualitative extension examples and finite representation probes; they are not silently included in the previous 52-versus-26 numerical claim. In the next empirical stage, give matched conventional and coordinate groups identical mathematical objectives and compare explicit bridging, retained understanding, delayed transfer and compatibility proficiency; include an optimized conventional numeric shared-core control. Separate age/readiness, time, practice, teacher and representation effects.

### 9.6 Additional references and reproducibility

- Laura Cleaver (2021), *Arithmetic and Geometry in the Classroom and Beyond*, Cambridge University Press: https://www.cambridge.org/core/books/abs/education-in-twelfthcentury-art-and-architecture/arithmetic-and-geometry-in-the-classroom-and-beyond/B9AA65C4ECB83428CB46D3CDFC43125D
- University of Pennsylvania Libraries, *The Quadrivium: Arithmetic, Geometry, Astronomy, and Music*: https://makingrenmanuscripts.exhibits.library.upenn.edu/collections/show/11
- NASA, *Year Dating Conventions*: https://eclipse.gsfc.nasa.gov/help/dates.html
- Open Music Theory 2e, *Intervals in Integer Notation*: https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_%28Gotham_et_al.%29/08%3A_20th-_and_21st-Century_Techniques/8.03%3A_Intervals_in_Integer_Notation
- National Core Arts Standards, Music PK–8, Connecting (e.g., MU:Cn11.1.5.a): https://www.nationalartsstandards.org/customize-handbook?discipline=Music%2CMusic+%28PK-8%29&process=Connecting

Run `python -m benchmark.educational_barriers_v0_88` and `python -m unittest discover -s tests -p 'test_educational_barriers_v0_88.py' -v`. The exact supplementary JSON preserves collision witnesses, all eight input contracts and calendar normalization results. Three additional Lean declarations formalize elementary unequal-step, registration alias and cross-epoch arithmetic witnesses; compilation remains pending CI. The original eight declarations, original audit and all earlier modules remain intact. No learner data were collected.
