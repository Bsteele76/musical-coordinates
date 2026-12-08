# Musical Coordinates — Mathematical Specification v0.2

**Status:** technical research specification, 8 December 2026. **Not** an accepted notation standard, a Lean-certified proof package, or a human-learning experiment. This is an expansion of the v0.1 working paper, **not a replacement of its benchmark results**. The user's workbook terminology and formula references are documented separately in `SOURCE_AUDIT.md`.

## 1. Objective and design premises

**Premise P1 — Don't ordinalize; coordinatize.** Specify musical *points*, *signed distances*, and their associated measurement frames separately. Use arithmetic on signed displacements instead of treating inclusive ordinal interval names as numerical differences. Preserve traditional ordinal interval terms as human-readable names when helpful. A traditional system implemented with signed internal arithmetic can share the same algebra.

**Premise P2 — Once you know the landscape, don't triangulate.** Musical events belong to explicitly declared **reference frames**. An absolute pitch, a seven-point solfa position, and a five-point pentatonic position are different types. Perform relative musical operations in the chosen frame and convert deliberately at boundaries (such as a fretboard/MIDI output). Relative notation is not unique to this proposal: Roman, Nashville, fixed-solfa and other existing models can already exploit transposition invariance.

**Change from v0.1:** Rather than a star plane and only a seven-point planet plane, v0.2 models a family of *typed coordinate landscapes*. The seven-point frame has a five-position *ocean complement*; the independently indexed five-point pentatonic frame has seven *sand positions*. They refer to the same chromatic pitch universe but are not interchangeable merely because each represents all twelve pitch classes.

## 2. Underlying mathematical objects

**Pitch class:** `PC = Z/12Z`. Internally use integers 0–11 with `C=0, C#=1, D=2, ..., B=11`. This is an implementation choice, not the public clock numbering. Pitch classes forget register; arithmetic in `PC` alone cannot say whether a note is above or below another note.

**Registered chromatic pitch:** integer semitone coordinate `z∈Z` (or an agreed MIDI pitch integer). Signed chromatic distance between registered pitches is `delta(a,b)=b-a`. Its reverse negates; successive displacements add; simultaneous transposition leaves it unchanged.

**User's 12-position collection clock:** `1=A`, `2=A#`, `3=B`, `4=C`, `5=C#`, `6=D`, `7=D#`, `8=E`, `9=F`, `10=F#`, `11=G`, `12=G#`. The reference pitch class for clock position `n` is `k(n)=(n-4) mod 12`. Its inverse is `n(k)=1+((k+3) mod12)`.

**Clock pivot:** `pivot(n) = 1 + ((n-1+6) mod12)`, so `pivot(4)=10`, `pivot(10)=4`, and `pivot(pivot(n))=n`. This is the user's workbook formula, transcribed from `Example!CY4`: `=IF(CY1+6<13,CY1+6,CY1+6-12)`. A half-turn changes the *reference orientation*. It does **not** inherently transpose the sounding pentatonic notes.

**Mode center:** an independent selected point, not an instruction to rename coordinates. In S7, `m7∈{1,...,7}`; in P5, `m5∈{1,...,5}`. A parent seven-note C collection with Aeolian center uses S7 mode 6; the same A-minor-pentatonic tonic is P5 point 5. The point-to-pitch decoder does not depend on `m`, unless an expression explicitly requests a mode-relative operation. A five-point mode index and a seven-point mode index are separate types.

## 3. Frame A — twelve-position absolute star landscape

An absolute star coordinate names one pitch class directly, by numeric clock position or `PC` element. For arithmetic the clock is converted to `PC` once using `k(n)`. A signed semitone transposition `t` sends `p` to `p+t mod12`. If precise register matters, use an integer pitch `z` and retain the signed, nonmodular distance.

Traditional spelling can encode more than pitch class (e.g., C# vs D-flat has notation-dependent spelling semantics). A benchmark comparing bare numeric labels to traditionally spelled notes must hold the desired information constant.

## 4. Frame B — seven-point permanent solfa landscape (S7)

The **permanent points** are `1 Do`, `2 Re`, `3 Mi`, `4 Fa`, `5 Sol`, `6 La`, `7 Ti`; the Greek modal names may also identify these *points* without forcing the current tonic to be Ionian. Use the parent collection reference `k` independently from `m7`.

The seven semitone offsets from point 1 are:

`S7 = [0,2,4,5,7,9,11]`.

The five **ocean positions** are the complement in the twelve chromatic positions:

`O7 = [1,3,6,8,10] = PC \ S7`.

A seven-point address is a *structural pair*, not a decimal number:

- `Address7(point=i, inset=0)` for a permanent point, `i=1..7`.
- `Address7(point=i, inset=1)` only for `i∈{1,2,4,5,6}`. In ordinary notation these are `1.`, `2.`, `4.`, `5.`, `6.`—the **dot means one semitone after the named point**.

The decoder is `decode7(k,(i,h)) = k + S7[i-1] + h (mod12)`. These seven continents and five oceans address **all twelve** chromatic pitch classes exactly once for a fixed `k`.

The notation originally uses an ocean-root distance rule: a positive signed point step from an ocean reaches the **next encountered permanent continent**, and a negative step reaches the previous continent; step zero stays on the ocean. The exact implementation of the full chord stack on an ocean root is **not yet ratified** and is deliberately not built into the canonical decoder.

## 5. Frame C — five-point major-pentatonic landscape (P5)

At the C-relative origin, the **five primary pitch positions** are:

`P5 = [0,2,4,7,9] = [C,D,E,G,A]`.

The user's independent five-point numbering assigns `1=C` (major point), `2=D`, `3=E`, `4=G`, `5=A`; a minor pentatonic center A corresponds to P5 point 5. The five named shapes/solfa-sand syllables in the workbook are *optional graphical/vocal display systems*, not yet prescribed as canonical textual identifiers.

The seven **sand positions** are the complementary pitch offsets:

`Sand5 = [1,3,5,6,8,10,11]`.

A sand address is a **structured** `(primary point, sand index)`; dots do NOT mean floating-point decimals. Below is the complete canonical C-origin address map, grounded in workbook `Blank!FE18:FE29`:

| P5 address | Offset | C-origin pitch | Meaning |
|:---|---:|:---|:---|
| `1` | 0 | C | primary |
| `1.1` | 1 | C# | first sand after 1 |
| `2` | 2 | D | primary |
| `2.1` | 3 | D# | first sand after 2 |
| `3` | 4 | E | primary |
| `3.1` | 5 | F | first sand after 3 |
| `3.2` | 6 | F# | second sand after 3 |
| `4` | 7 | G | primary |
| `4.1` | 8 | G# | first sand after 4 |
| `5` | 9 | A | primary |
| `5.1` | 10 | A# | first sand after 5 |
| `5.2` | 11 | B | second sand after 5 |

The decoder is `decode5(k,(i,h)) = k + P5[i-1] + h (mod12)` with allowed auxiliary indices `{1:1,2:1,3:2,4:1,5:2}`. Thus **all twelve** chromatic notes have exactly one address in P5, even though the *primary* musical landscape has only five notes.

**Not yet settled:** The workbook has bidirectional arrows, but it does not by itself establish one fully unambiguous rule for *counting positive or negative P5-primary steps starting at a sand node*. A natural candidate is next-primary/previous-primary counting analogous to the S7 ocean rule. It is explicitly **provisional**, not part of this specification's proven operations. Similarly, display strings such as `1.1` must not be parsed as floating-point data or silently conflated with S7 ocean notation.

## 6. The six-tick pentatonic reference pivot

Starting with the C-referenced seven-note landscape at clock **4**, retain its primary points `1,2,3,5,6`; these are C D E G A. The *equivalent* five-note set appears as all five **oceans** of the seven-point landscape whose reference is shifted by six semitones, clock **10** (F# reference).

At the zero-origin level, let `S={0,2,4,5,7,9,11}`, `O=PC\S={1,3,6,8,10}`, and `P={0,2,4,7,9}`. Then:

**T1 (set identity):** `O+6 = P` modulo 12.

**T2 (all twelve contexts):** for every `k∈PC`, `(k+6)+O = k+P`.

**T3 (unique translation for this particular set comparison):** `O+t=P` holds for `t∈PC` **if and only if** `t=6`.

**T4 (involution):** `pivot(pivot(n))=n` for all twelve clock labels.

These are exact finite mathematical statements; `reference/exhaustive_report.py` verifies them over every position. The accompanying Lean file contains proof candidates, but compilation by Lean 4's kernel is **not yet completed**.

**Crucial distinction: equality of sets ≠ equality of ordered point lists.** The ocean offsets listed in ascending order transform to `[7,9,0,2,4]`; P5 is indexed `[0,2,4,7,9]`. Accordingly, canonical P5 points correspond to pivoted oceans as follows:

| Original P5 point | Note when k=C | Ocean address in pivoted k=F# |
|:---:|:---|:---:|
| 1 | C | `4.` |
| 2 | D | `5.` |
| 3 | E | `6.` |
| 4 | G | `1.` |
| 5 | A | `2.` |

This *reindexing* is essential. The pivot changes the declared reference, while switching to P5 also changes which five addresses have primary status. Any claim that the ocean points simply keep the same point labels after the pivot is false unless the correspondence is explicitly defined.

## 7. Signed primary-point distances and octave extension

There are three **distinct** numerical types:

1. **Chromatic displacement** in registered semitones (`Z`); for pitch classes its residue lies in `PC`.
2. **S7 primary-point steps** (`Z`); the lifted seven-note sequence wraps after 7 steps and spans 12 semitones.
3. **P5 primary-point steps** (`Z`); the lifted five-note sequence wraps after 5 steps and spans 12 semitones.

For a frame `F` with primary offsets `L_F` and `N` primary points, define a **registered primary step lift**:

`Lift_F(i) = 12*floor(i/N) + L_F[i mod N]` for every signed integer `i` (here `i=0` means primary point 1; `mod` returns 0..N-1).

The exact semitone displacement of `d` signed primary steps from primary point `r` is:

`StepSemitones_F(r,d) = Lift_F((r-1)+d) - Lift_F(r-1)`.

The fundamental registered property is `Lift_F(i+N)=Lift_F(i)+12`. Thus S7 `+7` is one octave, and P5 `+5` is one octave. These **cannot be collapsed into a single untyped `+5` movement**. A P5 step is sometimes 2 and sometimes 3 semitones; an S7 step is sometimes 1 and sometimes 2. The starting point and reference frame are required for a unique semitone result.

**Worked example, same physical movement:** C→G is `+7` chromatic semitones, `+4` S7 primary steps, and `+3` P5 primary steps. C4→D5 is `+14` chromatic semitones or `+6` P5 steps; P5's point-1→point-1 cycle is `+5` P5 steps =12 semitones. C4→G4 is C4 (MIDI 60) → G4 (67).

**Caveat:** Pitch-class circular distance alone never defines a unique registered direction; `+1`, `-11`, and `+13` semitones all land on the same pitch class. Declare register, orientation and count whenever a compound interval or a unique fretboard/MIDI realization is required. Clockwise vs counterclockwise arrows are visual conventions that require an explicit mapping to signed step and register directions; we do not assume every view shares orientation.

## 8. Chord construction is a separate typed instruction language

Maintain the v0.1 distinction: **the first sounded point is the root; subsequent fields are *construction instructions and distances*, not additional sounding root addresses**.

For S7, a regular `+2`-point stack rooted at La (`6`) with two jumps gives `62` → La, Do, Mi = A–C–E in the C-referenced landscape. Root plus three jumps is `63` → A–C–E–G; `53` is Sol–Ti–Re–Fa = G–B–D–F. In exact C4-base MIDI: `62` → `[69,72,76]` (A4,C5,E5). Octave-specific inversions, arbitrary placement, and timing need explicit added fields; a harmonic shorthand alone does not carry them.

A **pentatonic stack grammar** is **not** inferred from a two-point interval because P5 has nonuniform gaps and its own notes/centers. A canonical P5 chord grammar remains to be designed, rather than borrowing S7 syntax while hiding conversion. Ocean-root stack defaults and some optional v0.1 aliases also remain provisional.

## 9. Frame transformations: representation vs performance

The supported transformations are:

- `Star ↔ S7` and `Star ↔ P5` by typed address lookup and a declared collection origin; both maps are bijections on **all twelve pitch classes** when auxiliary nodes are admitted.
- `S7 ↔ P5` through the shared chromatic pitch class when needed. This preserves absolute sound, **not necessarily step counts, point names, or harmonic construction intent**.
- `S7-primary subset ↔ P5-primary ↔ pivoted S7-oceans` through the explicit correspondence in Section 6.
- Simultaneous transposition `(k,p)→(k+t,p+t)` leaves collection-relative addresses unchanged.
- A modal-center change alone leaves the pitches of fixed S7/P5 addresses unchanged; moving the collection origin does not.

**Typed task requirement:** every expression explicitly carries or inherits `{frame,origin,reference_mode,point_or_aux_address,register?}`. Bare `3` can denote `Mi`, pentatonic primary point 3, or a star clock label depending on frame—never infer the frame without a declaration.

## 10. Numeric labels, colors, shapes, and guitar

**Numeric star labels:** The user's twelve-label clock allows direct modular arithmetic after a fixed conversion to `PC`. Numbers can eliminate *alphabetic step counting* for a chosen arithmetic procedure, but ordinary note letters can preserve spelling distinctions. No universal notation-length or learner-speed theorem follows.

**Color encoding:** The original workbook `Fret Board!A1:E13` fixes pitch hues at 30-degree increments: A/red at 0°, A#/orange-red at 30°, B/yellow at 60°, C/yellow-green at 90°, ..., G#/rose at 330°. This may serve as a *star-plane absolute-pitch overlay*. Do **not** use the same fixed color to secretly mean a different relative point after rotation: a relative-point palette must be separately declared. Use labels/shapes alongside colors for accessibility and avoid claiming any measured educational advantage yet.

**Shapes and display syllables:** The workbook's `Fo,Sa,Li,De,Ri` display choices and solfa/sand symbols are representational encodings. Unless a distinct geometric/transformational operation is introduced, they do not add a new theorem. They may still be useful UI features.

**Guitar:** The same pitch-class sets recur under fret translation, but string-to-string fretboard transitions depend on tuning. In standard tuning, the G→B pair differs from adjacent fourth-tuned string pairs; pentatonic rotation does **not** automatically erase that physical exception. For the next benchmark, compare a single-string fixed translation, six-string standard tuning, and an all-fourths tuning, and distinguish *visual coordinate conversion* from *actual hand movement*. Faster learning is a human-learner hypothesis, not something Lean can prove.

## 11. Verification obligations and cost comparisons

### Pure mathematical obligations (ready for Lean proof candidates)

- `P1`: octave-cycle identity of each primary step lift.
- `P2`: pitch-class decoding is total and injective on the twelve **valid** S7/P5 addresses for each fixed context.
- `P3`: decoded addresses commute with simultaneous transposition of origins and absolute notes.
- `P4`: mode independence for fixed-point decoding.
- `P5`: six-tick ocean/pentatonic identity, uniqueness, and pivot involution.
- `P6`: reindexing between canonical P5 primary points and the pivoted S7 ocean addresses.
- `P7`: direct signed-distance reversal, composition, and translation.
- `P8`: explicit code parsing/serialization only *after* the unresolved grammars are frozen.

### Nonmathematical or algorithm-dependent obligations

For identical output requirements, compare **(A)** recomputing the pentatonic set as an S7 subset, **(B)** rotating the S7 reference by six and reading its oceans, **(C)** looking up a precompiled five-point pentatonic template, and **(D)** optimized conventional major/minor pentatonic shapes or pitch-class bitmasks. Report operation types separately: addition/modulo, membership/filter, table lookup, frame declaration, conversion, source-label changes, byte/code-point lengths, and setup/cache. A rotation is one modular addition, but it may move work into selection/reindexing; therefore **no unconditional runtime or teaching advantage is asserted**.

Keep the original v0.1 efficiency results at their exact original task scope. Do not mix them with new tests without a controlled common comparator. Proof of mathematical structure cannot demonstrate cognitive or performance gains; those would require a different study.

## 12. Outstanding author decisions (explicitly unresolved)

1. Adopt the proposed S7-ocean-like **next-primary/previous-primary rule** for positive/negative distances starting on P5 sand nodes, or specify another? How does a direct displacement from sand `3.2` interact with a multi-step sequence?
2. Is the five-point primary label `1` always the **major** anchor, even when the minor A is currently the modal center? In this draft the answer is **yes**, with modal center separate, consistent with your stated principle.
3. Are the workbook's `Fo,Sa,Li,De,Ri` syllables primarily display labels, and which variants should become normative, if any? In this version primary numbers 1–5 are canonical and syllables remain optional.
4. Which ocean-root **default-stack grammar** should be ratified? The user has ratified ocean-root direct-distance counting but not every inherited default shape.
5. What exact **serialization** distinguishes `1.1` as a P5 sand address, `1.` as an S7 ocean address, and decimal numbers elsewhere? This implementation uses a typed structural address; a flat text grammar will need a declared frame and parser rules.
6. Do clockwise/counterclockwise arrows mean positive/negative pitch ascent in each *specific* diagram? How should compounds, shortest-path choices, and register lifts be chosen?
7. What metadata is required for semantic chord equivalence versus mere pitch-class equivalence, and when do exact MIDI voicings become required?

### Version boundary

The accompanying Python reference implementation **does** implement exact decoding for S7 and P5, the clock pivot, full chromatic auxiliary addressing, registered primary distances, common S7 regular chord stacks, and exhaustively tested finite identities. It **does not** decide unsettled sand-root distances, chord semantics, human efficiency or physical guitar ergonomics. The Lean file is a **candidate**, not kernel-verified. The v0.1 paper, datasets and Python benchmarks remain separate and are not retroactively modified.
