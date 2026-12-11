# Research v0.29 — Dual transformations of Musical Coordinates

## The core distinction

**Passive reframe:** keep the absolute notes fixed; change which collection map describes them.

**Active transpose:** keep the collection-relative chord construction fixed; rotate the collection and therefore change the absolute notes.

The standard chromatic representation can support both operations as well. This study tests the explicit separation and the information each representation must retain; it does not claim that conventional theory cannot transpose or reanalyze a chord.

| Operation | Fixed component | Varying component | C → D example |
|---|---|---|---|
| Reframe | Absolute notes E–G–B | Collection and relative addresses | `4;p2` → `6;d2`, still E–G–B |
| Transpose | Relative construction `p2` | Collection and sounding notes | `4;p2` E–G–B → `6;p2` F♯–A–C♯ |

Here `p2` follows the **known** user rule: the letter `p` specifies Mi/Phrygian as the continental origin, and `2` requests two regular +2-continent stacking jumps. It **does not** use or interpret the unresolved historical suffix `034`.

## The exact mathematics

Let the twelve-tone collection origin be `K` and the absolute sounding pitch be `P`, represented modulo 12. Then the collection-relative chromatic address is `a = P − K`, and the decoder is `P = K + a`.

For a passive change to a new collection `K'`, recalculate `a' = a + K − K'`. Consequently `K'+a' = K+a = P`.

For active transposition by `t`, set `K' = K+t` and **retain** the relative address `a`. The pitch becomes `P' = P+t`.

These operations also commute appropriately: simultaneously moving both observation frames by `t` does not change the reframe mapping, and reframing before transposing by `t` produces the original pitches plus `t`. Lean proves the general equalities for any pitch class, not just the displayed chord.

The independent modal home (one of seven ordinary homes in a selected collection) is metadata. Changing home alone changes neither operation's sounding pitches. The measured origin of a particular chord also need not coincide with the home.

## Fixed E–G–B viewed in all twelve collections

Only three chosen collections give an ordinary continental regular triad using the chord's first note as the measuring origin: C (`p2`), D (`d2`), and G (`a2`). Other frames are not falsely forced into seven-point steps. The benchmark uses a **new, explicitly typed chromatic fallback** such as `x~37`, meaning: start at Sol in the declared collection and measure +3 and +7 semitones from there. Ocean origins use a trailing dot, e.g. `a.~37` starting at the ocean after La. This `~37` syntax is provisional **benchmark notation**, not an interpretation of the original `034` notation.

| Clock | Collection star | Fixed E–G–B coordinates | Roman-like root/quality label | Absolute chord |
|---|---|---|---|---|
| 1 | A | `x~37` | `v` | Em |
| 2 | A♯ | `y.~37` | `#iv` | Em |
| 3 | B | `y~37` | `iv` | Em |
| 4 | C | `p2` | `iii` | Em |
| 5 | C♯ | `d.~37` | `#ii` | Em |
| 6 | D | `d2` | `ii` | Em |
| 7 | D♯ | `i.~37` | `#i` | Em |
| 8 | E | `i~37` | `i` | Em |
| 9 | F | `n~37` | `vii` | Em |
| 10 | F♯ | `a.~37` | `#vi` | Em |
| 11 | G | `a2` | `vi` | Em |
| 12 | G♯ | `x.~37` | `#v` | Em |

This Roman-like baseline is a limited lower-case minor-triad/degree comparator with `#` used for ocean starting roots. It should NOT be mistaken for comprehensive conventional Roman-numeral harmonic analysis; in particular, it does not encode harmonic function and treats the collection's Ionian reference as its degree reference.

## Relative `p2` held fixed through twelve transpositions

For all collection clocks, `p2` starts from the permanent Mi/Phrygian continent (relative chromatic address 4) and constructs Mi–Sol–Ti by two regular stacking jumps. Exact pitches come from rotating the collection.

| Clock | Origin of collection | Result |
|---|---|---|
| 1 | A | C♯–E–G♯ |
| 2 | A♯ | D–F–A |
| 3 | B | D♯–F♯–A♯ |
| 4 | C | E–G–B |
| 5 | C♯ | F–G♯–C |
| 6 | D | F♯–A–C♯ |
| 7 | D♯ | G–A♯–D |
| 8 | E | G♯–B–D♯ |
| 9 | F | A–C–E |
| 10 | F♯ | A♯–C♯–F |
| 11 | G | B–D–F♯ |
| 12 | G♯ | C–D♯–G |

The printed note spellings above use C-based pitch-class sharps, not music-theoretical enharmonic orthography. Exact chord note octaves and voicings are outside this test.

## What Lean proves, and what it doesn't

`MusicalCoordinates/DualTransformations.lean` contains candidate Lean proofs of:

1. **All-note reframe invariance** (`reframe_preserves_all_notes`).
2. **All-note active transposition** (`transposition_moves_all_notes`).
3. **Joint shift / passive-frame commutation** (`frame_change_commutes_with_joint_transposition`, `passive_then_active`).
4. **The documented p2 construction** and its C/D instances and general transposition (`p2_transposes_in_any_collection`).
5. **Every-frame reconstruction of fixed E–G–B**, including frames with ocean notes (`EGB_roundtrips_in_any_frame`).
6. **Independent source-construction provenance** retained in the typed observation record. Recording that metadata does not infer it from sound.
7. **Independence of modal home** from note production.
8. **Semantic noninjectivity:** multiple source constructions can yield C–E–G.

As with earlier Lean versions, successful GitHub compilation is required before these new theorems can be called kernel-verified. Python tests are only finite checks of an independent implementation.

## Main conclusion

The active/passive distinction is an exact mathematical property of a relative-coordinate model. It exposes what is held fixed and what may change. Conventional harmony, Roman notation, and absolute scores can perform analogous operations when supplied with suitable context and rules. The comparison must distinguish **notation design choices** from mathematically unique capabilities and must give all candidates shared contexts on equal terms.
