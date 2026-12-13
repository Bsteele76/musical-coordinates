# v0.56 — Instrument geometry, shared context and interval shortcuts

## Research position

Additive extension of v0.50–v0.55. The two fundamental problems remain (I) inclusive ordinal measurement and identities that move with modal home, and (II) unnecessary transformations between absolute and contextual frames. These are separable from physical instrument geometry, reusable construction patterns, and shared-context coding. The goal is to audit compensatory mechanisms rather than assume every traditional convention is a remedy for either problem. No adoption, retraining or human learning-time costs are included.

### Source and terminology

CAGED uses five familiar open major chord forms (C, A, G, E, D) as movable physical templates; the names of those templates do not themselves assert a sounding root. See [CAGED System for Guitar, Fretboard Tools](https://fretboard.tools/caged) and [Practical CAGED grips](https://book.fretboardfoundation.com/caged.html). For the shared-accidental purpose of key signatures see [Open Music Theory, Major Scales, Scale Degrees, and Key Signatures](https://human.libretexts.org/Bookshelves/Music/Music_Theory/Open_Music_Theory_2e_%28Gotham_et_al.%29/01%3A_Fundamentals/1.12%3A_Major_Scales_Scale_Degrees_and_Key_Signatures) and [Texas A&M, Major Scales and Keys](https://odp.library.tamu.edu/stepstomusictheory/chapter/major-scales-keys/). These references establish the conventions, not our efficiency conclusions. v0.46 already checked shape parity and ordinal shortcuts; these are expanded controls, not independently additive savings.

## A. Physical pattern reuse

Standard tuning, low to high, registered MIDI positions `(40,45,50,55,59,64)`. Coordinate string aliases B1, B2, B3, Tenor, Alto, Soprano are optional names only. The pitch of a cell `(s,f)` is `T[s]+f`. Translating every active fret by `d` adds `d` to every sounding pitch, so all pairwise signed intervals are unchanged. If the collection's registered anchor also moves by `d`, the contextual addresses are unchanged. If only the anchor changes, physical pitches remain fixed and their contextual addresses change by `-d`; this is a legitimate passive reframe. A change of modal home with fixed collection is not a change of anchor.

Five shape vectors, low to high (`-` muted):

| Form | Frets | Open registered pitches |
|---|---|---|
| C | -,3,2,0,1,0 | 48,52,55,60,64 |
| A | -,0,2,2,2,0 | 45,52,57,61,64 |
| G | 3,2,0,0,0,3 | 43,47,50,55,59,67 |
| E | 0,2,2,1,0,0 | 40,47,52,56,59,64 |
| D | -,-,0,2,3,2 | 50,57,62,66 |

All five shapes at shifts 0–11: 60 configurations, 312 active string events. All reconstructed registered pitches equal independently listed open voicings plus the shift. Every shape contains root, major-third and perfect-fifth pitch classes. The shared dictionary stores 26 active cells (52 abstract fields). Explicit cell lists store 624 fields; a dictionary plus 60 two-field shape/shift messages stores 172 fields (72.44% fewer), with 60 lookups and 312 fret additions to materialize the shapes. Both conventional CAGED and coordinate template profiles have exactly those costs. String and fret are two fields; muted strings are represented by absence; order is fixed. Dictionary size is counted once, not hidden; fields are not bytes. Sound generation after physical reconstruction is common and excluded equally. A formula producing a physical position still needs tuning and fret information; nothing here eliminates that necessary instrument orientation.

Standard guitar is not a uniform-fourths grid: adjacent upward pitch gaps are 5,5,5,4,5 semitones. Across strings, `pitch(t2,f2)-pitch(t1,f1)=(t2-t1)+(f2-f1)`. The G-to-B boundary must be respected. Retuning to drop D invalidates the open E major template as an exact registered voicing; this is a tested counterexample to unrestricted shape portability. Our model is geometric, not a guarantee of playable fingerings, ergonomic ease, fret availability or exhaustive CAGED pedagogy. Physical direction labels do not affect the pitch equation.

## B. Same guitar, different modal homes

Each map covers six strings and frets 0–12 inclusive (78 cells). For 12 orientations (registered anchors 60–71), enumerate all 42 ordered distinct pairs of seven modal homes. The 504 configurations contain 39,312 cell observations per profile. A native query asks for the local pitch class and whether it belongs to the collection. The registered local address `p=T[s]+f-a` is already established for every cell; the initial orientation, modulo and membership query are common and not counted as savings. Modal home is a separate shared header. All profiles recover the same requested observations.

| Profile | Frame/address conversions | Relabelled cells | Cache entries allocated (summed) | Cache lookups |
|---|---:|---:|---:|---:|
| Absolute local-to-star-to-local round trip | 78,624 | 0 | 0 | 0 |
| Cache rebuilt per case | 18,648 | 0 | 37,296 | 78,624 |
| Cache retained across all home changes per anchor | 444 | 0 | 888 | 78,624 |
| Materialized home-relative address | 78,624 | 39,312 | 0 | 0 |
| Permanent contextual | 0 | 0 | 0 | 0 |
| Conventional retained local map, lazy home-relative view | 0 | 0 | 0 | 0 |

The cache stores forward and inverse maps. One conversion produces each pair; dictionary insertion, indexing, memory and lookup are not treated as arithmetic conversions. A retained cache has 37 distinct registered pitches per orientation, or 444 pairs across the 12 anchors. A per-case cache is a deliberately weaker baseline. Home-relative addresses are signed chromatic distances from the selected modal home, not a complete conventional scale-degree notation; their materialized values all change when home changes. We count encoding the new home-relative view and decoding for local output, plus separately the rewritten cell records, not old-view encoding. A requested tonic-relative view is a legitimate output and its generation is required equally. The permanent map does not eliminate those requested outputs; neither does a conventional lazy map. CAGED itself does not impose any of these naming conventions. It is their combination with a chosen representation that incurs or avoids the costs. Zero here means zero additional targeted conversions, not zero overall work.

## C. Shared context: written key signature

Fifteen conventional signatures (seven flats through seven sharps), three passage lengths (14, 56, 224), three alteration patterns (diatonic, sparse and dense). 135 tasks, 13,230 events per profile. The exact written letter, octave, accidental and measure boundary are preserved. Natural-note default, signature default, and optional within-measure persistence keyed by letter and octave are tested. This is a scoped accidental-state codec: no ties across measures, courtesy accidentals, multiple voices, editorial rules or actual staff layout. The signature dictionary header costs two fields per altered letter. Each explicitly written alteration or cancellation counts one field because its event location is already supplied. No header is charged to the shared-context profile only because the exact signature spelling is supplied by its contract; the matching keyless control does not need that header, and both architectures could use the signature. This is not a character count or complete engraving cost.

| Profile | Alteration marks | Header fields | Total |
|---|---:|---:|---:|
| No signature, no carry (synthetic control) | 6,884 | 0 | 6,884 |
| Signature, no carry (synthetic control) | 2,580 | 1,008 | 3,588 |
| No signature, carry | 5,948 | 0 | 5,948 |
| Signature, carry | 4,980 | 1,008 | 5,988 |
| Already shared signature, carry | 4,980 | 0 | 4,980 |

Comparing the two standalone carry-aware profiles, signature wins 55, ties 10 and loses 70 cases. Diatonic passages total 336 fields with signature versus 1,176 keyless; densely altered passages total 4,746 versus 3,234. These are synthetic distributions, not representative repertoire. The advantage is default reuse, not an inherent advantage of letter names. Direct contextual coordinates can use the same shared-default mechanism; the exact written spelling must be retained as an additional field if requested. Dense chromatic passages can be a case where a signature is less compact, even with all sounding and spelling information preserved. Context shared already and context transmitted anew are distinct costs. Measure-state decoding costs and default selection are separate future audit dimensions, not zero cognitive cost.

## D. Interval shortcuts on a physical string

288 six-cell walks (6 strings × 12 shifts × 4 patterns: upward, downward, mixed, stationary). Five signed fret displacements per walk. The task is final displacement, not intermediate conventional interval labels. The mathematical output is checked against endpoint fret difference and exact registered pitch. The v0.39 inclusive signed ordinal codec is reused, not a complete traditional interval naming grammar. Four additions per walk suffice with native signed operands. Pairwise inclusive arithmetic takes four additions and four corrections. When direction is known from the contract, a batch shortcut sums the five inclusive labels and corrects once; mixed directions are excluded from this shortcut. Input/output conventions are matched as in v0.39 (native labels, final result interpreted); sign detection/dispatch, validation, physical tuning lookup and wall time are excluded equally.

| Matched workloads | Signed | Direct inclusive | Uniform batch inclusive |
|---|---:|---:|---:|
| All 288 | 1,152 | 2,304 | not applicable to all |
| 216 uniform-direction cases | 864 | 1,728 | 1,080 |

The batch shortcut eliminates 648 of the 864 original arithmetic overhead units on the eligible workloads, leaving 216. That is 75% of targeted overhead removed, not a new independent saving to add to v0.39. A conventional representation using normalized signed internal operands and no required inclusive output can tie the native procedure. If labels are requested, the required encoding cost must be charged to both.

## E. Formal scope and accounting

`MusicalCoordinates/InstrumentGeometryAudit.lean` contains 18 theorem candidates: fret translation, registered interval invariance, active transposition vs passive reframe, exact home recovery and changed home views, real string gaps, default/override roundtrip, natural cancellation, forward/backward pair and batch arithmetic, and a conditional uniform arithmetic bound. The Python finite census (987 configurations, 4,671 profile records) is independent of the Lean implementations; the complete Python algorithms, state machine and dictionary performance are not claimed formally certified. No human learning costs, no ergonomic experiment, no universal dominance, no summing across unlike metrics or earlier overlapping experiments. Both architectures receive all shared geometry and default shortcuts. Structural advantages concern only avoidable conversions and relabeling under a specified contract; selection and knowledge costs remain to be measured in v0.57.

Reproduce: `python benchmark/instrument_geometry_v0_56.py` and `python -m unittest discover -s tests -p 'test_instrument_geometry_v0_56.py'`. The benchmark imports the already-installed v0.39 distance module. Results are in `results/instrument_geometry_v0_56.csv` and `.json`. Lean verification requires the repository's normal `lake build` workflow.
