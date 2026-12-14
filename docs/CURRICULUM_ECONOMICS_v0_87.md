# Musical Coordinates v0.87 — First-principles education, compatibility and curriculum economics

Robert Steele (Bob Steele) · December 14, 2026 · Preliminary research, not peer reviewed. Built on the v0.86 update; v0.86 deployment/CI status has not been independently confirmed. The v0.87 package includes the v0.86 dependency files for installation from the reported verified v0.85 baseline (`32fbb2f`).

## 1. Optimize for the new learner

The primary design objective is lifetime knowledge acquisition and transfer for a learner with no prior investment in a musical representation, not the migration cost of an established musician. Continuing to use a familiar system can be individually rational for an experienced musician without establishing that it is the best foundation for a beginner. Compatibility with working musicians remains a legitimate educational outcome. Historical mastery and artistic achievements are not being disputed; a convention should be evaluated for learning, communication, and expressive value rather than rejected or retained solely because of its age. Not every conventional curriculum is a patchwork.

The first two architectural principles (permanent points and independent frames) permit the third (optimize for knowledge, not nostalgia) to be evaluated independently of migration. A beginner may learn the shared musical geography, then learn established encodings as readouts. The proposal does not require industry-wide adoption. Conventional first-principles instruction with an equivalent invariant core is a legitimate control and can tie on the modeled structure.

## 2. Teach the house through selective views

The foundational geometry is the pair of congruent registered lattices (absolute stars and relative planet), with fixed relative identities for all twelve points, seven continents and five oceans. Horizontal semitone and vertical fourth/fifth motion, collection alignment, modal home and registration are independent distinctions. A construction origin is local and need not change global modal home. See v0.84–v0.86 for the mathematical and representational results. The pitch geography is not a mnemonic association with an unrelated building: its coordinates encode the pitch relations themselves. Registration, rhythm, timbre, expression and motor skills must not be conflated with pitch-class readiness.

A proposed beginner progression uses the same retained structure throughout:

| Exposure | Activity | What stays invariant |
|---|---|---|
| One chromatic row, twelve landmarks | Walk, sing and recognize small distances; use fixed colors/names/shapes | Point identities, including the five oceans |
| Modal home and seven/five foreground | Change the drone, select home, sing familiar points from another home | The points are not renumbered |
| Fourth/fifth column | Wrap a column into a circle or pan back to the row | Same points and pitch relationships |
| Independent stars | Align Do with an absolute pitch and transpose; then hide stars for relative work | Internal relative distances |
| Registered repeating lattice | Compare octave-separated notes, follow melody, build chords and voice movements | Pitch-class identity and context |
| Physical interface and compatibility | Map to guitar, piano, voice or MIDI; expose staff or chord symbols when needed | Underlying geography |

This is a suggested instructional sequence, not a developmentally validated lesson plan or fixed age schedule. No child needs to visualize two infinite lattices simultaneously. A lesson may introduce a simple view and briefly preview the whole without demanding mastery of the whole. Early creative and auditory activity should accompany the mathematics; the model below is an audit of prerequisite order, not a prescription to postpone music-making.

## 3. Matched curriculum contract

The executable audit specifies 22 acquisition bundles: eight shared semantic core units, six conventional compatibility units, and eight application/practice units. A unit is a declared bundle, not an independent fact or measured duration. The same endpoint is required of every policy, including conventional literacy. The eight task views follow v0.85/v0.86 (two chord constructions, harmony, melody, chord chart, voice leading, ear training, instrument mapping). Practice markers are symbolic lesson completions; they do not measure actual perceptual/motor proficiency.

The core dependencies are points → distance; distance → fourths, home and register; points → alignment; home and distance → triad; alignment and register → device. A conventional shared-core course receives the same dependencies without penalty. This model intentionally isolates ordering; it does not assume that a conventional learner must acquire extra units. The earlier v0.85 and v0.86 audits address identity churn and materialization separately.

| Task view | Immediate mathematical prerequisites | Scoped compatibility unit |
|---|---|---|
| Chord A, chord B | Triad | Root-relative formula |
| Harmony | Fourths, triad | Roman numerals |
| Melody | Home, register | Relative melodic notation |
| Chord chart | Alignment, triad | Chord symbols |
| Voice leading | Register, triad | Staff pitch |
| Ear training | Home, distance | Relative melodic notation |
| Instrument mapping | Device | Tablature |

Transitive prerequisites are included. The graph and exact readiness sets are published in the JSON. The compatibility units are limited pitch-related lesson bundles, not a complete staff notation or instrument curriculum.

Three policies share that same graph: task-first (acquire needed core, compatibility and practice as each task is introduced), foundation-first (acquire the common core first, then compatibility and practice per task), and foundation-then-bridge (common core first, practice per task, compatibility at the end). Each block uses a declared stable topological order. Fixed order and exact optimized task order are both reported. No policy gains from discarding a required endpoint. The 256 subset states in the dynamic program cover all 8! task orders **within each policy's block constraints**; this is not an optimization over all possible individual lesson orders. The balanced optimum is independently checked by enumerating all 40,320 orders per policy.

## 4. Separate mathematical readiness from communication readiness

For a set of acquired units K and prerequisite set Q, readiness is Q ⊆ K. Retention is assumed monotone. Communication readiness additionally requires the relevant codec and practice marker. At every unit acquisition, the weighted objective accumulates the number of tasks still unready times the declared unit cost. Equivalently it sums the weighted first-ready times. This permits earlier broad readiness and earlier practical communication to be valued separately.

| Optimized balanced policy | Total cost | First math-ready | All math-ready | Sum math-ready times | First communication-ready | Sum communication-ready times | Combined objective |
|---|---:|---:|---:|---:|---:|---:|---:|
| Task-first | 22 | 3 | 16 | 63 | 6 | 114 | 177 |
| Foundation-first | 22 | 4 | 8 | 53 | 10 | 124 | 177 |
| Foundation then bridge | 22 | 4 | 8 | 53 | 17 | 153 | 206 |

Under these hypothetical equal unit weights, foundation-first attains the full mathematical prerequisite set in half the modeled elapsed acquisition cost (8 versus 16), but starts one task later and reaches the first communication milestone later (10 versus 6). Both first two policies tie in the balanced objective, and all three finish with the same 22-unit endpoint. Delaying every compatibility lesson can be inferior even if the geography is the preferred foundation. These results distinguish ordering from intrinsic architecture or human speed.

| Priority/weight sensitivity | Task-first objective | Foundation-first | Foundation then bridge |
|---|---:|---:|---:|
| Balanced | 177 | 177 | 206 |
| Mathematical readiness weighted 4× | 339 | 336 | 365 |
| Communication readiness weighted 4× | 496 | 549 | 665 |
| Core bundles cost 3× | 355 | 411 | 440 |
| Bridge bundles cost 3× | 241 | 225 | 256 |

These are constructed scenarios, not probabilities, estimated student hours, or proof that a particular curriculum is optimal. The lesson graph and order constraints are investigator choices. In particular, the foundation-first policy receives the same common core as the task-first control, not additional free knowledge. Other graphs, costs, mixed sequences and learning interactions may change the results. A useful practical policy may introduce communication when relevant rather than delay all compatibility.

## 5. Compatibility is a downstream readout, not necessarily a new foundation

The deterministic audit verifies 4,728 scoped round trips with known context: 1,008 relative chromatic labels; 1,008 absolute pitch classes; 588 Roman triads; 588 absolute triad symbols; and 1,536 registered MIDI mappings. Roman quality is computed from the three diatonic members; a sharp-only naming convention normalizes enharmonic spelling. This does not encode rhythm, full chord voicing, enharmonic function, articulations, tablature fingering or full staff notation. The model uses internal C-zero pitch classes; the project-facing collection clock is A=1, C=4. All twelve relative chromatic points are accessible, including ocean notes.

| Representation | Maximum candidate permanent identities for a raw label, without context |
|---|---:|
| Absolute pitch class | 12 |
| Tonic-relative chromatic label | 7 |
| Roman diatonic triad with quality | 3 |
| Absolute diatonic triad symbol with quality | 3 |

With the context supplied, the tested codecs are reversible within their declared domains. Therefore a pure mathematical encoding change need not be harder in one direction than the other. The relevant potential asymmetry arises when a learner has only context-dependent readouts and lacks the shared semantic architecture: recovering stable identities and learning how representations connect is an additional acquisition objective. The v0.85 impossibility results apply to raw labels as exclusive invariant identities, not to a conventional learner who retains the relevant context or an equivalent independent core. No human learning asymmetry has been measured here.

## 6. Persistent network effects and the economics of the bridge

Compare a beginner's lifetime cost with equal isolated-task work canceled. Let G and L be core acquisition costs, I be incremental legacy integration work (if any), B be additional geography-first compatibility work, and S_L, S_G be lifetime net switching costs. Geography-first costs less exactly when:

`G - L + B < I + S_L - S_G`.

The comparison remains valid even if conventional terminology is required throughout the learner's lifetime. B includes only the *additional* cost relative to the matched conventional outcome, not already shared communication training. I may be zero for a convergent curriculum. G may be higher initially. The inequality does not follow solely from a visual difference. The sensitivity grid varies the geography setup premium, integration cost, bridge burden, net switching savings and hypothetical bridge assistance. Of 162 equally enumerated (not probabilistic) parameter combinations, geography-first is lower in 102, tied in 10, and higher in 50. All inputs are invented cost weights. No AI benefit, adoption forecast, or probability of superiority is inferred. Translation tools could reduce B; deterministic codecs are sufficient for the scoped mappings above. AI-assisted explanations or wider translation require separate validation and should not substitute for essential direct ensemble communication.

Experienced musicians' voluntary migration costs are a separate objective, not charged to the beginner as if they had previously acquired the legacy system. Teachers and institutions may still bear real implementation costs, which should be accounted for separately in a deployment decision.

## 7. Integration with general education

Potential cross-subject curriculum links are a design register, not proof of transfer or alignment with a particular state's grade standards. The same structure can supply concrete exercises rather than isolated mnemonic tricks.

| General concept | Musical exercise | Transfer question |
|---|---|---|
| Counting, signed distance | Walk forward/backward along a row; compare endpoints | Can the student reuse signed distance outside music? |
| Coordinates and maps | Locate a fixed landmark, pan a map, change home | Can the student distinguish point identity from measurement origin on another map? |
| Repetition and modular arithmetic | Wrap a row or column; compare 12 steps with octave registration | Can the student explain a clock or repeating pattern? |
| Transformations and invariance | Translate the planet against the stars; compare distances before/after | Can the student identify invariant properties of translated shapes? |
| Ratios and acoustics | Compare octave and approximate fifth frequency ratios; distinguish equal temperament from just ratios | Can the student connect ratios to sound without confusing pitch classes with frequencies? |
| Algorithms and representation | Translate a relative melody given its alignment, then invert | Can the student describe input, context, mapping and output? |
| Language and art | Use persistent names/shapes and optional conventional labels; compose a short pattern | Can the student communicate the same idea in two systems? |

The hypothesis is bidirectional transfer between mathematics and music. Test it with novel nonmusical questions, not only with examples rehearsed in music lessons. Preserve artistic exploration and hearing practice. Age, accessibility, motor experience, spatial ability and prior exposure are variables for a later empirical study; use multiple sensory cues rather than requiring color perception or mental imagery alone.

## 8. Next empirical phase and limitations

The mathematical conclusions here are readiness monotonicity, reversible scoped encodings with known context, and conditional cost thresholds. The exact benchmark quantifies outcomes under one declared prerequisite DAG and block scheduler. The cognitive claims remain hypotheses. A subsequent experiment should compare beginner-first shared-map instruction, optimized conventional first-principles instruction, and specialized task-first instruction with matched exposure, communication requirements and practice. Measure learning to criterion, delayed retention, task switching, novel transfer and direct conventional communication. For minors, appropriate ethics review, parental consent/child assent and privacy safeguards must precede recruitment. The existing v0.83 protocol is a foundation, not evidence that the study has occurred.

Reproduce from repository root: `python -m benchmark.curriculum_economics_v0_87` and `python -m unittest discover -s tests -p 'test_curriculum_economics_v0_87.py' -v`. The Lean module provides general accounting and reversibility lemmas; CI must confirm compilation. Previous mathematical modules remain unchanged. Exact results are in `results/curriculum_economics_v0_87.json`.
