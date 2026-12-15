# v0.92 — Learn the landscape: first-principles instructional curriculum

**Candidate teaching materials, not a validated age-specific curriculum or an authorized human experiment.** Baseline v0.91 commit `49ffb02` verified in the author's Actions screenshot. This additive teaching prototype leaves v0.89 assessment, v0.90 rehearsal and v0.91 thesis/evidence files untouched. No participant data, enrollment, telemetry, persistent progress or submissions. The site is a teaching demonstration, not a research collection tool.

## Purpose and boundaries

Teach the same mathematical pitch geography from the beginning: permanent relative names and independent absolute alignment; signed semitone measurements rather than confusing point identities with measured distances. Progressively expose dimensions instead of requiring a complete 144-cell picture on day one. Keep singing, listening, rhythm and musical play alongside the mathematical work; rhythm, expression, notation reading, instrumental technique, acoustics beyond equal temperament and hearing accuracy are not assessed by this prototype. No claim that children will learn faster. The registered line is mathematically unbounded; actual playable frequency and browser sound ranges are bounded.

The alternate conventional path uses a strong integrated approach: named absolute classes, chromatic arithmetic, a circle of fourths, an absolute-labeled grid, reusable rules, tonic-relative degrees, triads and conventional symbols. It is **not** a pure legacy patchwork or a locked v0.89 Group A intervention. It intentionally permits stable pitch-class identities, a common map, and explicit independent tonic/key relationships. This is an architectural-convergence control for teaching review; a future study needs locked scripts, equal exposure and independent review. The two paths use the same activities and 36 identical open-feedback practice items. There is no inference from their scores and no comparison of learning time. The optional conventional answer-language reference is available immediately in both paths so that quiz wording need not force learners to infer unfamiliar labels.

## Suggested teaching sequence

| Lesson | Learning objective | Transfer connection |
|---|---|---|
| 1. Meet the twelve landmarks | Seven foreground plus five other points; recognize sound and identity | Maps and landmarks |
| 2. Points are not distances | Signed semitone displacement, zero versus inclusive counting | Number lines |
| 3. Registered pitch line | Preserve octave/band, distinguish class and register | Timelines and signed numbers |
| 4. Wrap into a circle | Modulo twelve, both directions, loss of registration | Clock arithmetic |
| 5. Fourth and fifth axis | +5 and reverse +7 modulo twelve | Coprimality and ratios |
| 6. Repeating grid | x+5y, distinct locations versus equal class | Geometry and programming |
| 7. Stars and planet | Independent absolute alignment | Rotating reference frames |
| 8. Three dials | Collection, home and octave separately; root distinct from home | Independent variables |
| 9. Melody and modal home | Same melody against different homes | Navigation and context |
| 10. Build chords | Alternate collection points, shared tones, root-relative measurements | Generative patterns |
| 11. Voice leading | Registered correspondence and movement costs | Optimization |
| 12. Compatibility | Translate conventional terms with context; recognize omissions | Language and encoding |

### Teacher procedure (candidate, not measured dose)

For each lesson: 2 minutes connect to the previous idea; 4 minutes model the examples from the chosen path; 5 minutes learner exploration, singing, pointing or playing; 3 minutes common practice with feedback; 1 minute ask the learner to explain one relationship in their own words. Break or repeat as needed; the nominal 15 minutes per lesson is a planning choice and has not been timed. Four groups of three lessons make a nominal 180-minute course compatible in duration with the draft v0.90 schedule, but not equivalent to its locked intervention (none yet exists). Do not advance merely to meet the clock if a learner is confused. Offer keyboard/silent mode, equivalent verbal or tactile explanations, larger display, and teacher read-aloud where needed. Avoid using color or sound alone to identify answers. A child can sing and play immediately, without first mastering all the labels or formulas; simplify the visual exposure without changing identities. Do not use the practice scores as an assessment of musical talent.

### Common worked examples and fidelity

The complete paired scripts, activities and question feedback are in `docs/research/v092/lessons.js`. Both paths target identical mathematical relations: C collection, E–G interval, −2 to +3 line movement, +5 wrap, repeated fourths, (2,1) grid, C→D alignment, C/A home, E–G–E melody, Em and Am shared E, Em→Am/E voice leading, and C/D major triad compatibility. The absolute pitch-label path permits effective conventional strategies, including visuals; it is not designed to disadvantage established practice. Absolute names use common enharmonic class labels; actual staff spelling depends on key and function. Audio is optional synthesized sine tones, not a listening test, accompaniment or accurate instrument simulation. Clicking plays a brief registered pitch; the fourths circle is cyclic, not a continuously rising sequence. The lattice uses horizontal +1, downward +5. A repeated class is not a unique grid location. In the conventional path, absolute names change under alignment while relative mathematics is retained in the underlying model.

The teacher should verify correct examples, comparable practice, clear language, time, accessibility and equivalent mathematical information; record discrepancies in materials review only, not on learners. An independent conventional educator and an independent coordinate educator should review and revise these lessons. Separately develop the v0.89 C (corrected nonspatial) and B (integrated conventional map) intervention scripts, resolve overlap with this convergent control, calibrate assessment and establish ethics/data procedures before a pilot. No children should be recruited via this site. Existing pilot protocol and common assessment remain unchanged. See [v0.90](PILOT_PROTOCOL_v0_90.md) and [v0.91 education guide](EDUCATIONAL_RESEARCH_GUIDE_v0_91.md).

## Technical contract

C-based absolute pitch classes C=0; collection clock A=1, C=4; relative chromatic positions 0–11; foreground permanent IDs 1–7, never semitone counts. `r=(x+5y) mod 12`, `s=(a+r) mod 12`, MIDI `60+a+p+12b` for signed displayed coordinate p and octave band b. The chosen anchor register is illustrative, not a global octave-label convention. Home is an index into the foreground; degree is a derived ordinal; triad construction root is independently selected. No new Lean declarations. Model checks establish only implementation correctness; browser tests check navigation and practice mechanics.
