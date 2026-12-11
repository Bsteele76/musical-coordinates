# Musical Coordinates — Research v0.34
## Directed chord construction and compact spelling: proposed grammar, frozen test profile

**Status:** executable experimental grammar and finite conformance tests. Lean source contains mathematical proof candidates; GitHub compilation is required. This specification is a **new clarified language**, not a historical decoding of spreadsheet codes such as `y034`, `a#/y034`, or `v034`.

### 1. Mathematical frames and the important separation

- **Collection:** clock index 1–12, declared once per passage section. For example, `4` is the C-reference seven-note collection.
- **Home:** independently declared modal center 1–7. A chord can be `x` while a piece's home is Do or La; the chord starting point and home need not agree.
- **Fixed continental point letters:** `i=Do`, `d=Re`, `p=Mi`, `y=Fa`, `x=Sol`, `a=La`, `n=Ti`. There is **no `v`** in this declared list.
- **One relative continent step** moves one fixed solfa position, even where the physical motion is only one semitone. It is NOT a 12-tone half step.
- **One regular stacking jump** advances **two** continental steps. We call these two-location jumps the stack count. They are not necessarily four semitones.
- **Register** and **chromatic accidental/ocean alterations** are conceptually separate. This grammar freezes diatonic point/stack/modification operations only; v0.32 has existing experimental chromatic alteration and registered-MIDI facilities.

### 2. Proposed compact syntax

```text
PASSAGE      := CLOCK ":" HOME ";" CHORD ("|" CHORD)*
CHORD        := ["-"] POINT [JUMPS | ">" POINT] EDIT*
POINT        := "i" | "d" | "p" | "y" | "x" | "a" | "n"
JUMPS        := "0" | "1" | "2" | "3" | "4" | "5" | "6"
EDIT         := DIST                 # append a NEW off-stack location
              | "-" DIST            # remove uniquely present location
              | DIST "^" OCT        # move unique existing location in register;
                                     # if absent, add a new octave-shifted point
              | "+" DIST ["^" OCT] # duplicate an EXISTING location
DIST         := "0" | "1" | "2" | "3" | "4" | "5" | "6"
OCT          := ["+" | "-"] ("1" | "2" | "3" | "4")
```

In this bounded research profile, the initial regular stack has **0–6 jumps**, which yields 1–7 occurrences; relative modifier distances use 0–6. The single-digit restriction is deliberate. Longer register spans are expressed by octave changes where the targeted tone is already uniquely identified; **edits that address individual ninths/elevenths/thirteenths beyond the first seven relative steps are not fully specified**. A future grammar extension will need an explicit register-qualified tone-selector rule before claiming complete arbitrary extended-chord editing.

Important lexical rule: the **first digit immediately after the point letter is ALWAYS the stack count**. `x1` means one regular stacking jump. It cannot also mean a default `x` triad plus distance 1. To append relative offset 1 to a normal triad, use `x21` (two jumps followed by an added point). Default triads can be unadorned (`x`), or followed by a signed operation whose operator separates it from the point (`x-2`, `x+2`). The original user-created historical `034` codes remain unverified; any accidental string overlap with this newly proposed grammar must not be construed as an interpretation of those old entries.

### 3. Operator rules, established with the user

| Expression | Operation in the C collection | Note occurrences with baseline root octave 4 |
|---|---|---|
| `x` | Default Sol triad | G4–B4–D5 |
| `x3` | Three +2-point clockwise jumps | G4–B4–D5–F5 |
| `-x3` | Three −2-point counterclockwise jumps | G4–E4–C4–A3 |
| `x25` | Sol triad plus offset +5 measured from Sol | G4–B4–D5–E5 |
| `x3-4` | Sol seventh minus point +4 (Re, the fifth) | G4–B4–F5 |
| `x16` | Shorter stack plus +6 point | G4–B4–F5 |
| `-x3-4` | Reverse stack; remove point four steps **backward** | G4–E4–A3 |
| `x32^1` | Replace the existing offset-2 tone one octave higher | G4–B5–D5–F5 |
| `x3+2^1` | Retain offset 2 and add its octave-higher duplicate | G4–B4–D5–F5–B5 |
| `x3+2` | Add a second copy of the existing offset-2 tone | G4–B4–D5–F5–B4 |
| `a>p` | La to Mi modal-range chord | A4–C5–E5 |

The leading `-` flips **every continental distance** in the expression. The later `-4` is not a negative root, a semitone lowering, or an absolute D: it deletes the location reached after four relative continental steps in the chosen direction.

The bare additional digit adds an absent point; a bare additional digit referencing an already-present point is intentionally **rejected** rather than silently ignored or duplicated. `+` is reserved for explicitly keeping the existing point while adding another occurrence. `d^1` on an existing uniquely selected point means replace/move; if that relative point was absent it creates the new point in the shifted octave. An operation on a duplicated address that would ambiguously select one occurrence is rejected pending a future explicit voice-selector grammar.

Register shifts are relative to each note's regular stacked register. The chord token does **not** supply an absolute MIDI register. The executable MIDI demo therefore accepts a separate root register (default octave 4), in addition to collection rotation. The displayed note names in this document are EXAMPLES, not part of the chord language.

### 4. Two legitimate kinds of optimization

**Sound/voicing equivalence:** Keep the selected root, direction, and complete ordered list of relative registered voices, but allow a different shorthand procedure. In this sense `x3-4` and `x16` are equivalent; the optimizer chooses `x16` (3 characters instead of 4). Similarly, `x26` shortens to `x3`. The canonical search evaluates bounded regular base stacks and the specified normal-form edit plan; it does **not** claim to enumerate every arbitrarily long possible edit program.

**Author-intent/provenance equivalence:** Preserve the original procedure and any deliberate omitted-tone interpretation. Here, `x3-4` is *not* interchangeable with `x16`. The source-preserving setting returns the original authored instruction. Thus the type of information required controls which shortening is admissible.

For exact voices the optimizer defaults to preserving **ordered** relative registered voices. Optionally a researcher can switch to multiset-only equivalence when order does not matter. Pitch-class equivalence alone is weaker still and is not sufficient for full voicing tests.

### 5. Mathematical construction and reversibility

Let `S=[0,2,4,5,7,9,11]` be the octave-extended seven-point map, `r` the fixed root index (0–6), `d∈{+1,-1}` the direction, and `j` the number of regular jumps. The initial stack is:

`r, r+2d, r+4d, ..., r+2dj` (indices interpreted on an octave-extended seven-point axis).

Each modifier's distance is **relative to r with the same sign d**. Pitches are determined by the declared collection `K` plus `S` at the computed locations. This makes `-x3-4` mathematically consistent with `x3-4` under sign reversal, including its deletion target.

For the endpoint form, with given `r,d,e` and jumps bounded to 0–6, there is a unique `j` satisfying `(r + 2 d j) mod 7 = e`. The inverse exists because 2 and 7 are coprime. Beyond six jumps, an endpoint repeats and more span information is needed.

### 6. Limitations and next verification gates

1. New Lean module `CanonicalChordModifications.lean` verifies mathematical point transformations and typed voice-count/register invariants **only after GitHub compilation**. It is not a formal proof of the entire Python parser, the compact encoder, or its string grammar.
2. Python conformance tests exercise lexical round-trips, directed edits, octave replacement versus doubling, absence/presence and ambiguity checks, transposition, all clock/home passage frames, and a bounded normal-form minimization reference.
3. The encoded author instruction may differ from a shorter sounding-equivalent construction. No claim is made about a composer's unexpressed intention.
4. Full chromatic/ocean-targeted edits, extended registered-tone targeting, arbitrary reordered voices, MIDI onset/velocity/duration, instrumentation and historical Excel `034` semantics remain outside this frozen profile.
5. No universal superiority to conventional chord symbols, Roman numerals, Nashville numbers, or optimized relative notation follows from these results.

**Files:** `benchmark/canonical_chord_grammar_v0_34.py`, `tests/test_canonical_chord_grammar_v0_34.py`, `MusicalCoordinates/CanonicalChordModifications.lean`, `results/canonical_chord_grammar_v0_34.{json,csv}`.
