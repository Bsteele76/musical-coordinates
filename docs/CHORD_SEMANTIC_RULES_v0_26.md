# Musical Coordinates — Research v0.26: Evidence-Tagged Chord Semantics

**Status:** Python source and finite tests passed locally. `MusicalCoordinates/SemanticRuleBridge.lean` is a **new Lean proof candidate**, pending GitHub compilation. This is not an exhaustive interpretation of the author's historical chord codebook, nor a new application release.

## Why this version exists

v0.24 established one explicitly confirmed chord meaning (`62`). v0.25 ensured that legacy strings such as `y034`, `v034`, `a#/y034` were never guessed from their punctuation. This version identifies **a small set of additional source-documented construction examples** from the *Musical Coordinates — Lean Proof and Efficiency Benchmark Project* blueprint, section 3 (2026-12-07). It distinguishes direct example confirmation, written blueprint examples, and older experimental template claims. It **does not** imply recent ratification of the entire vocabulary.

## Finite admitted codebook (not a general parser)

| Exact code | Evidence | Construction instructions | C-collection sounding notes | Notes |
|---|---|---|---|---|
| `62` | Confirmed example | Root point La (6), regular +2 and +4 steps measured in its own seven-point landscape | A–C–E (La–Do–Mi) | The same example appears in the teaching presentation. |
| `63` | Documented blueprint | La, then three regular +2 jumps (+2,+4,+6) | A–C–E–G | Source labels the resulting sound Am7 in C. |
| `53` | Documented blueprint | Sol, then three regular +2 jumps | G–B–D–F | Source labels the resulting sound G7 in C. |
| `6/12` | Experimental blueprint | Root La, borrow the Ionian source-point (1) triad shape, +2,+4 | A–C♯–E | The slash is a source-template separator **only in this explicitly defined code**. |
| `6/42` | Experimental blueprint | Root La, borrow the Lydian source-point (4) triad shape, +2,+4 | A–C♯–E | Same sounded pitches, different declared source. |

The distinction between point-names and sounding-note names is **not optional**: the Ionian source-template points of `6/12` are Do–Mi–Sol, but when that shape is anchored to root La in the C collection, the resulting location names are La–De–Mi (A–C♯–E). The Lydian source-template points of `6/42` are Fa–La–Do and yield the same sounded locations. Comparing only pitch classes would discard which template source was authored.

**Evidence tiers are separate:** `62` is `confirmed_example`; `63` and `53` are `documented_blueprint`; `6/12` and `6/42` are `experimental_blueprint`. A typed decoding in this finite demonstration is not a claim that all historical slash expressions have a universal interpretation.

## Specifically *not* decoded

`y034`, `a#/y034`, `v034`, `i/v034`, `i/y034`, `4:4034`, `i034`, `621`, `622.`, `6-2`, and `6.035` remain uninterpreted in **this limited version**. Some of these have illustrative notes in the original blueprint, but their complete parsing rules, precise ocean-root convention, inversion/voicing or octave behavior, or the intended original spreadsheet semantics have not been frozen in a verified canonical parser. In particular, `i` / `y` / `v` / `a#` / `034` and arbitrary slash notation receive **no** meanings from this module.

`4:6` remains a strict collection/modal-center frame (C collection, Aeolian home); `4:4034` is not a valid frame and is not silently converted into one.

## Lean / Python boundary

### Lean proofs, pending GitHub

The new `V26` module defines exact finite constructors and a seven-point semitone realization. Its candidate theorems cover:

1. The documented regular-stack +2,+4 and +2,+4,+6 steps for three examples.
2. Pitch-class results for `62`, `63`, and `53` in the C collection.
3. A distinction between the authored parallel-source instructions `6/12` and `6/42` despite identical C-collection sounding notes.
4. Independence of sounding construction from a **pure modal-home** change.
5. Explicit non-decoding for the six original unresolved strings from v0.24.
6. Preservation of a preexisting v0.23 full chord event (including registered notes and authored bass) when attaching semantic-review metadata.

These statements use the **specific** `offset`, `shiftedPoint` and `pitchClasses` definitions in the Lean module. The implementation is independent of the Python code; successful Lean compilation does not automatically verify Python, uploaded spreadsheets, or the musical correctness of unsupported codes.

### Python implementation

`benchmark/semantic_rules_v0_26.py` defines an exact-rule whitelist; the bridge into v0.23's typed `Chord` preserves collection, home, root point, source perspective, ordered steps, and exact original spelling. It intentionally invents **no** bass, registered MIDI event, register, onset, duration, velocity, or string/fret realization. The `MC26R` packet wraps the exact v0.25 lexical packet plus collection/home, an evidence category and optional v0.23 typed packet. Canonical round-trip decoding rejects changed evidence labels, forged constructions, malformed lexical fields, and noncanonical JSON.

The new Python suite tests all 12 collections × 7 modal homes, transposition and reframing, preservation of the original distinct authored templates, malformed packets, unknown labels, and source-stable semantics. This is a defined finite comparison, not an empirical measure of the frequency of such chords in compositions.

## Results and scope

- **5** source-supported spellings in the new finite evidence registry: 1 directly confirmed, 2 documented blueprint, 2 documented experimental.
- **11** intentionally unresolved example spellings, including the user's original spreadsheet prefixes.
- **84** collection/home frame contexts.
- **1,344** code–frame tests (16 literal examples × 84 contexts).
- **420** v0.23 typed chord round-trips (5 admitted spellings × 84 contexts).
- **43 new Python tests passed locally**; the broader available suite has **232 passing and one intentional skip**.
- The new Lean theorems **have not yet been compiled locally**.

## What would allow a full historical-code decoder?

The exact original definitions for `y`, `v`, `i`, `a#`, `034`, `4034`, slash precedence and scope, chromatic adjustments, drops, ocean-origin offsets, and any registration rules. A useful rule should identify **what is specified** (construction, exact pitches, voiced notes, bass, timing) and **what is not**. The next candidate research task is an explicit, source-reviewed extension with one worked example per formerly opaque symbol. Don't infer composition intent from a matching chord sound.

## Run

```bash
python3 -m benchmark.semantic_rules_v0_26 > results/semantic_rules_v0_26.json
python3 -m unittest discover -s tests -p 'test_semantic_rules_v0_26.py' -v
python3 -m unittest discover -s tests -p 'test_*.py' -v
lake build
```

## Sources used for the five admitted examples

- `Musical_Coordinates_Five_Minute_Demonstration.pptx`, chord construction slide: `62` documented.
- `Musical_Coordinates_Lean_Project_Blueprint.md`, section 3, prepared December 7, 2026: `62`, `63`, `53`, `6/12`, `6/42`. **Experimental** language preserved for the slash-template forms.
- `docs/LEGACY_CHORD_DECODING_v0_24.md` and `docs/CHORD_SURFACE_GRAMMAR_v0_25.md`: prior evidence gate and lexical boundary.
