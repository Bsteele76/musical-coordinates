# v0.52 — Relative representation audit

Verified predecessor: v0.51, commit `dbc65d4` (user-provided green CI screenshot). This additive release extends Stage III's remedy reconciliation, not adoption economics. It audits a restricted shared address layer, not complete notation systems.

## Research question and correction to the initial inventory

Roman numerals, Nashville numbers and movable solfège all permit relative pattern reuse. They are not all necessarily tonic-renumbered: de Clercq documents six-based minor as standard in Nashville practice, and La-based minor retains the relative-major collection's syllables. We must credit these partial structural corrections, not penalize them for a different convention. Do-based minor, conversely, maps the tonic to Do and uses changed syllables. The seven-mode collection-based extensions used here are explicit model choices, not claims about universal Nashville or solfège practice.

## Required information

Each event is a registered integer continental coordinate p, with Euclidean quotient and remainder (including negative registers). The diatonic offsets are 0,2,4,5,7,9,11 semitones. Each record has a declared registered semitone anchor a and modal home h in 0..6, plus the profile and event kind. Anchor 0 is an abstract pitch origin; a labels relative transpositions, not the project's one-based A-clock. A chord is a root-position diatonic triad constructed by p,p+2,p+4; a melody is a single registered note. The observations are ordered events, local registered point, declared anchor/home, absolute root and complete sounding triad/note. The model excludes arbitrary alterations, inversions, doublings, rhythm, phrase markings, and functional interpretations beyond declared home. It is not a complete musical-score comparison.

## Implementations

- Absolute baseline: registered root pitch plus quality for chords, registered pitch for melody. Context headers retained. This baseline can also be optimized by storing shared relative patterns; it is not a lower bound for absolute notation.
- Tonic-relative Roman: mode-relative 1–7 chord root with conventional case and diminished marker; this convention uses III in natural minor rather than the alternative major-referenced bIII convention. The latter is not benchmarked. Registered quotient and explicit quality retained.
- Collection-relative Nashville: 1–7 Arabic chord labels with minor dash and diminished marker; six-based natural minor. Seven-mode extension is modeled. Tonic-relative Nashville is a control, not asserted to be typical practice.
- Do-based movable solfège: tonic is Do, other syllables determined by diatonic degree and actual chromatic distance (e.g. Me, Le, Te in natural minor). La-based collection-relative solfège uses stable Do Re Mi Fa Sol La Ti; all-mode extension explicitly modeled.
- Coordinates: stable i d p y x a n for chord roots and Do Re Mi Fa Sol La Ti for note points, as collection-relative display. Quality and register preserved. Not the entire project chord grammar.

All relative payloads retain the register quotient relative to the selected label basis. Quality is redundant for a specified diatonic collection, but explicitly retained in the tested event records. Event slots count complete records as one, irrespective of their byte length; no claim of bit, character, instruction, or cognitive equivalence. Profile and event-type headers common to a scenario omitted in all profiles. Anchor and home counted in storage table equally; home change is one common header write, not included in event rewrite totals. Active transposition is +1 semitone (including 11→12); passive home changes leave registered pitch fixed. Decoders reconstruct from the actual token, register and quality, rather than an unobserved original point. The Python decoder enumerates seven candidates for clarity; its runtime is not benchmarked.

## Formal results

`MusicalCoordinates/RelativeRepresentationAudit.lean` builds on the verified v0.40 registered address algebra. The common cyclic projection is shared by Roman/Do-based and collection-relative Nashville/La-based/coordinates respectively. These are projection equalities, not full grammar equalities. Every materialized cyclic tonic-relative root degree changes for distinct valid homes; collection labels remain invariant. Registered roundtrips preserve information with the declared basis. A requested tonic output still changes even when derived from permanent storage. Relative coordinates survive active transposition with anchor movement. A root-only projection cannot encode arbitrary quality, and a stable collection payload alone cannot recover home. The storage lemma counts a combined orientation/header slot in each orientation, corresponding to the Python model's equal header costs (Python uses two explicit slots per orientation). Lean compilation pending CI.

## Results (executable finite workload)

Eight patterns: four chord sequences (Axis, minor Axis, all seven roots, repeated roots) and four melodies (ascent, descent, phrase, registered phrase). 12 anchors × 42 ordered distinct homes × 8 patterns = 4,032 task configurations. Five chord and four melody profiles yield 18,144 comparison records. Each profile's required observations checked before/after home change. Every relative pattern also checked across all 12 orientations.

| Profile | Materialized event records | Active-transposition writes | Passive-home writes | Ionian↔Aeolian writes |
|---|---:|---:|---:|---:|
| Absolute chord | 11,592 | 11,592 | 0 | 0 |
| Roman tonic | 11,592 | 0 | 11,592 | 552 |
| Nashville collection | 11,592 | 0 | 0 | 0 |
| Nashville tonic control | 11,592 | 0 | 11,592 | 552 |
| Coordinate chord | 11,592 | 0 | 0 | 0 |
| Absolute melody | 15,120 | 15,120 | 0 | 0 |
| Do-based solfege | 15,120 | 0 | 15,120 | 720 |
| La-based collection solfege | 15,120 | 0 | 0 | 0 |
| Coordinate melody | 15,120 | 0 | 0 | 0 |

For 12 orientations of each of eight patterns at a fixed home: explicit absolute storage = 828 slots (636 event + 192 headers), shared relative storage = 245 (53 event + 192 headers); 583 slots saved, 70.41%. All relative profiles receive identical shared-pattern credit. This is a materialized-representation model; an absolute system can store a normalized pattern and offsets and tie. A lazy view can avoid all event writes until requested. Required displayed Roman/Do-based outputs still change; both architectures pay for them if requested. No claim of absolute lower bound or human learning-time reduction.

## Reconciliation and scope

The shared relative layer repairs repeated absolute referencing in this model. The tonic-based view still incurs home-dependent relabeling when materialized; a collection-relative view removes it. These mechanisms overlap rather than provide additive credit for the same event. Example: a C collection chord progression C G Am F is I V vi IV under C Ionian and III VII i VI under A Aeolian (mode-relative convention). Nashville collection 1 5 6- 4 and coordinates i x a y remain stable. Stable payloads do not establish the tonic; keep its header. Absolute notes also remain stable under passive home changes. No superiority claim against Nashville or La-based relative addressing on these metrics; they tie. Their performance-chart details, singability, and functional semantics are independent benefits not evaluated here. Preserving a requested view costs both architectures; vocabulary learning and choice of representations are deferred to v0.56. The three vocabularies are not independent mathematical root maps; that fact does not show that all vocabulary-learning costs vanish or that learners need three systems. This release demonstrates a shared substrate and conditional savings, not historical causation.

## Independent references

- Trevor de Clercq (2021), *The Logic of Six-Based Minor for Harmonic Analyses of Popular Music*, Music Theory Online 27(4). https://mtosmt.org/issues/mto.21.27.4/mto.21.27.4.de_clercq.html — evidence for six-based Nashville convention and relative tonal-center tracking.
- Natalie Douglass Grana (2022), *A Singing Approach to Horn Playing*, introduction. https://doi.org/10.1093/oso/9780197603567.003.0001 — distinguishes Do-based and La-based minor.
- Sierra College, *Equipping the Musical Ear*, 11.5, Using Moveable Do Solfège for Modes. https://human.libretexts.org/Courses/Sierra_College/Equipping_the_Musical_Ear/11%3A_Modes/11.05%3A_Using_Moveable_Do_Solfege_for_Modes — tonic-based modal syllables.
- *Music Theory for the 21st-Century Classroom*, Roman Numeral Chord Symbols. https://musictheory.pugetsound.edu/mt21c/RomanNumeralChordSymbols.html — chord-quality case conventions.

## Reproduction

`python benchmark/relative_representation_v0_52.py` regenerates CSV and JSON. `python -m unittest discover -s tests` runs the new and available historical Python tests. `lake build` checks Lean in the repository's existing toolchain. This update does not modify the public website or prior papers; public consolidation remains a later milestone.
