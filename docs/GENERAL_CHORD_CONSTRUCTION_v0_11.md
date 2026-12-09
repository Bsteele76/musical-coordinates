# Musical Coordinates v0.11 — General chord construction with declared source perspective

**Status.** The Python implementation, parser and census have passed the local test suite. `MusicalCoordinates/GeneralChordConstruction.lean` is a **Lean proof candidate**, not a verified Lean module until the **new GitHub Actions `lean` job** passes after upload. The existing verified v0.10 library remains unchanged except for one new import. These claims are bounded and mathematical, not a human-learning study.

## 1. The new independent semantic domain

Instead of restricting the universe to familiar triads or sevenths, a construction is specified by:

1. Parent origin (`collection`) among 12 chromatic collection positions.
2. Independently chosen modal center among 7 permanent points.
3. Chosen *sounding* root pitch class.
4. Explicit source perspective among the 7 points of the parent seven-point landscape.
5. An **ordered list of authored diatonic steps**, one for each extra sounding tone.
6. An explicitly decoded chromatic alteration per tone (in the constructed representation).
7. Nonnegative chord-onset tick and positive duration tick count.

The C-based diatonic offsets are `S7 = (0, 2, 4, 5, 7, 9, 11)`. For source `s` (zero-based), an authored diatonic step `d` has template offset `S7[(s+d)%7] - S7[s]`, measured in semitones modulo twelve. A sounding tone is:

`(root + template_offset(source, step) + chromatic_alteration) mod 12`.

For every possible sounding pitch, every chosen root, every source point, and every authored diatonic step, there is a **unique** alteration in the stipulated twelve-value range `-6 ... +5` that realizes it. This is a *constructive coverage result*. It is not an assertion that a chromatic fallback always gives the shortest or most musically illuminating description.

### Why this is more than a pitch-mask tag

The step is semantically executed: change the source or the degree, and the unaltered reference pitch changes. The chromatic adjustment then explicitly reaches the intended sounding pitch. Both the chosen step and the selected source are kept through encoding and decoding. That makes two different author-declared constructions distinguishable even when they sound the same.

However, the choice of diatonic step *itself* is still an authorial input. No finite notation can infer a composer's entire private cognitive process from sound alone. We formalize **the finite instructions the author elects to declare**, not all conceivable construction philosophies.

## 2. Rooted chords of size 3–7, from every declared source perspective

Exactly `sum(n * choose(12,n) for n=3..7) = 17,688` different **(pitch-class set, chosen sounding root)** combinations exist. There are `7` distinct source-point perspectives for each rooted set, making **123,816** canonical `+2,+4,+6,...` construction descriptions per context. Twelve collection origins and seven independent modal centers multiply this count to **10,400,544** contextual root/source descriptions. These are *semantic descriptions*, not different audio waveforms.

The canonical encoder orders the extra sounding tones by ascending chromatic offset from the chosen root and gives them successive regular two-point steps `2,4,6,8,10,12`. It calculates the required chromatic alterations. This gives at least **one** valid instruction in every one of those 10,400,544 cases; different author-selected step assignments add further valid instructions beyond the count.

**Actual exhaustive Python work:** 123,816 root/set/source cases were each encoded, decoded, checked against an independently evaluated pitch construction, and compared with an annotated absolute-star encoding at one fixed collection/modal/timestamp setting. Additional tests checked the other 83 collection/modal settings on an example family. **Not** all 10,400,544 packets were individually parsed; that larger number is a multiplication of independently available parameters, consistent with the Lean theorem that quantifies over any context and list.

### Two different construction perspectives, one audible triad

For C parent, La modal center, onset 120, duration 48, root A:

- `4:6@120+48|6/1[2:+0,4:+0]` — Ionian template, A–C#–E.
- `4:6@120+48|6/4[2:+0,4:+0]` — Lydian template, also A–C#–E.
- `4:6@120+48|6/1[2:-1,4:+0]` — an altered Ionian template, A–C–E.

The notation syntax in this version is an **experimental explicit fallback**, not user-ratified replacement syntax for familiar short forms such as `62`, `6/12`, or `6/42`. The suffix list describes *extra* tones, and the root is the first sounding tone. Every `step:alteration` pair is a construction instruction, not a second sounding root. Plus/minus alterations are pitch-class shifts and do **not** convey registered octave direction.

### An unusual cluster is covered too

Under C parent, root C, Ionian source, `4:1@0+48|1/1[2:-3,4:-5]` generates the pitch-class set C–C#–D. The same framework handles any other set of 3–7 different pitch classes from any root they contain.

## 3. Exact formal claims proposed in Lean

`MusicalCoordinates/GeneralChordConstruction.lean` adds theorems for:

1. `realize_offsetFor`: any target pitch can be reached from any source/step with an alteration.
2. `offsetFor_realize`: decoding and re-encoding preserves the alteration.
3. `decode_encode_tones` and `encode_decode_tones`: reversible semantics for arbitrary lists of author-selected steps.
4. `decode_encode` and `encode_decode`: round trips for **all** full construction packets, including parent, modal center, sounding root, source, onset and duration.
5. `every_source_can_construct`: for **every** declared context and list of desired extras, the canonical `+2` skeleton plus adjustments reconstructs exactly the desired sounding root and extra tones. This general theorem includes all 3–7-note sets with valid chosen roots.
6. `sounding_not_injective`: different source instructions can have the same sounding notes.
7. `seven_source_contextual_case_count`: exactly 10,400,544 cases in the specified canonical family.

If the GitHub Lean job fails, the new theorems are **not yet certified**; inspect the compiler error and correct the code before making machine-verified claims.

## 4. Character-count result — an important counterexample, not a defeat

For the 123,816 canonical cases tested at C collection, La mode, onset 120, duration 48, **both encodings preserve exactly the same selected source and authored step assignments**:

- Coordinate: `clock:modal@tick+duration|relative_root/source[step:signed_alteration,...]`.
- Annotated absolute-star comparator: `clock:modal@tick+duration|star_root~source[step:star_pitch,...]`.
- Annotated relative comparator: identical to coordinate except using `~` rather than `/`.

| Encoding | Unicode code points in corpus |
|---|---:|
| Coordinate, explicit chromatic alterations | **4,968,194** |
| Annotated absolute-star, explicit note names | **4,624,851** |
| Optimized annotated relative, explicit alterations | **4,968,194** |

The absolute-star variant is **343,343 characters shorter** in this particular corpus (6.91% of coordinate total); the coordinate version is 7.42% longer relative to the star baseline. The absolute-star variant is shorter on 122,157 packets and ties on 1,659; coordinate does not win under this deliberately verbose root-relative fallback. This is an important honest benchmark, not a universal conclusion: star notation is a custom *source-annotated* encoding rather than ordinary chord symbols, the corpus is not a musical usage distribution, and other optimized grammars may be much more compact. In particular, we should investigate avoiding repetitive signed alterations for regular steps, compressing common chord patterns, and shared context headers.

**Representational completeness and notation economy are independent goals.** This release advances the former. It does not assert a length, storage, human speed or educational advantage over optimized alternatives.

## 5. Still outside scope

- Historical/conventional chord systems as actually implemented in published real-world scores, including staff notation and arbitrary annotations.
- Every imaginable compositional intention; only the **declared** source and tone-step choices are represented.
- Independent octave, register, note multiplicity, note-by-note time, velocity, voice-leading or full DAW message streams; v0.8 has a separate integer-register round-trip model, but this grammar is pitch-class based.
- Proving Python parser source text correct in Lean: the Lean theorem is over a parallel **typed model**, and Python tests check the concrete serialization.
- Inferring human cognitive efficiency from code length.

## 6. Reproduction

At the root of the full repository after merging this six-file update:

```bash
python3 -m benchmark.general_chord_construction_v0_11 > results/general_chord_construction_v0_11.json
python3 -m unittest discover -s tests -p 'test_*.py' -v
lake build
```

`lake build` requires Lean 4 and the pinned Mathlib cache. In the preparation environment, the local Lean toolchain was unavailable; **GitHub Actions is the first kernel check for the new file**. All 62 existing and new Python unit tests passed locally before packaging.
