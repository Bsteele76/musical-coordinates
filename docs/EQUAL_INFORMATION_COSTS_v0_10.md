# Musical Coordinates v0.10 — Equal-information efficiency and construction semantics

**Proof status:** The Python experiments have been tested locally. `MusicalCoordinates/EqualInformationCosts.lean` is a **new Lean proof candidate**; do **not** describe this module as machine-verified until the GitHub Actions `lean` job passes on the uploaded commit.

## 1. The central comparability rule

A representation can count as an efficient encoding of a specified musical meaning only if a decoder reconstructs all **required** fields. A shorter message that drops information the task requires is **not** an admissible competitor for that information tier.

This release requires **six fields** of information in every example: parent collection origin, independently declared modal center, nonnegative onset tick, sounding root pitch class, selected source point of the borrowed shape, and the number of regular +2 solfa steps (2 for a triad or 3 for a seventh chord).

*What counts as sound here?* Root-ordered **pitch classes** of the borrowed chord, not pitches with octave/register, note durations, velocities or DAW-track metadata. The full event additionally records onset and chosen construction source. None of these notations alone is a full DAW project file.

## 2. Two independent, decodeable full-meaning grammars

The fixed star clock uses `1=A, 2=A#, 3=B, 4=C, ..., 12=G#`. Modal center `1..7` is independent of collection. The event is written `clock:modal@tick|chord`.

**Coordinate encoding** uses collection-relative S7 address `1,1.,2,2.,3,4,4.,5,5.,6,6.,7`, followed by `/` and the declared one-based source-point number and stack-jump count.

**Optimized annotated absolute-root encoding** instead uses the fixed absolute star name `C,C#,D,D#,E,F,F#,G,G#,A,A#,B`, followed by `~`, the source and stack-jump count. The `~` syntax is a **custom fair-comparison annotation**, not a standardized conventional chord suffix.

**An independently strong annotated relative baseline** uses the same solfa address and source+stack numbers as coordinates, but `~` instead of `/`. This explicitly acknowledges that conventional systems can also adopt relative addressing with metadata.

**Familiar quality-annotated baseline** includes a conventional chord-quality string (e.g., `Am`, `G7`, `Adim`) and the added `~source/jumps` information. It is a useful presentation comparison but **not an optimal code**: the quality is often redundant because the source point and jumps already determine the template.

### Example: C collection, La modal center, A-root, Ionian source, triad, tick 120

| Representation | Exact text | Retains all six fields? |
|---|---|---|
| Proposed coordinate | `4:6@120&#124;6/12` | Yes |
| Optimized absolute annotated | `4:6@120&#124;A~12` | Yes |
| Optimized relative annotated | `4:6@120&#124;6~12` | Yes |
| Ordinary bare `A` | `A` | **No**: parent, mode, selected construction source, onset and explicit stack intent are missing |

A second instruction `4:6@120|6/42` differs in construction source (Lydian instead of Ionian) but has the **same** sounding A–C#–E triad. This is a concrete collision for any source-free projection. Whether listeners would *hear* the difference is irrelevant; it is author-declared construction information.

For arbitrary collection origins and seven source shapes, the code rejects invalid, unknown and noncanonical tokens. Tests perform a full semantic round trip for **every case**. Different meaning fields remain different on decoding.

## 3. Bounded, exhaustive census: 14,112 full meanings

Exactly `12 collection origins × 7 modal centers × 12 sounding roots × 7 source points × 2 stack sizes = 14,112` events, with a common fixed onset tick of 120. Modes and collections are **context labels**, so these are not 14,112 distinct audible chord qualities.

All three optimized encodings pass **14,112/14,112** meaning round trips and sound projections, independently per encoding. The fourth conventional-quality-plus-source presentation also round-trips all cases.

### Unicode code-point count across all encoded full event messages

| Encoding | Total characters | Difference vs proposed coordinate |
|---|---:|---:|
| Proposed coordinate | **178,752** | — |
| Optimized annotated absolute-root | **178,752** | Tie |
| Optimized annotated relative-root | **178,752** | Tie |
| Familiar quality + explicit source annotation | **203,952** | 25,200 more characters (12.36% of its own length) |

**Why the optimized global tie?** In the chosen twelve-character-vocabulary, five absolute star names take two characters (sharp names) and five relative S7 addresses take two characters (the dotted ocean positions). The experiment balances all twelve roots across all collection origins. Common headers, source identifiers and event times add exactly the same amount for the first three full encodings.

The head-to-head **per-event** comparisons are more varied: coordinate is shorter on **3,430** events, absolute annotated is shorter on **3,430**, and they tie on **7,252**. Consequently there is **no universal character-count victory** for one encoding on this full balanced family. Omitting the collection, mode or construction-source field from one side would give a smaller number by deleting relevant information, not by a proven encoding improvement.

**Compare fairly:** An ordinary bare symbol like `Am`, `A` or `vi` without a declared source annotation is deliberately excluded from the full-construction tier; it can still be appropriate at a lower information tier. Staff notation and MIDI can represent arbitrary sounding pitches and timing, while annotations or other structured metadata can supply selected construction semantics.

## 4. The transposition question is separate from code length

When the parent collection and sounding root **both transpose** by the same chromatic offset, the relative root address and construction instruction remain unchanged. The fixed absolute star root name changes for every nonzero offset within Z/12. This is a structural frame property, not a statement about increased mental workload.

Under a specific **materialized-rewrite workflow**, 24 chord events manually respelled for 11 additional keys require `24 × 11 = 264` absolute-root token rewrites; an invariant collection-relative chord token requires **zero** rewrites (while **the collection header still changes**). Compilers and conventional relative systems can also defer or avoid repeated absolute source rewrites; the number is **not** a lower bound for all conventional transposition algorithms.

## 5. Lean theorem candidates versus Python measurements

The new Lean module proves (if accepted by the kernel on GitHub):

1. Fully annotated absolute-root and coordinate-root **typed packets round-trip** and are interconvertible.
2. Their encodings preserve source intent and triad/seventh selection, not merely sounding pitch classes.
3. A construction-source-free contextual pitch projection is **not injective**: two distinct instructions coincide acoustically.
4. Common metadata-header length cancels when comparing root-token lengths.

The **14,112-event corpus, parser tests and character census** are implemented and verified by **Python tests**, not embedded as Lean proofs over concrete strings. Therefore “Lean proved 178,752 is optimal” would be false: no such theorem is asserted.

## 6. Open research questions (not silently assumed solved)

- Does the full emerging grammar describe **all 3–7-note combinations** and more general authored construction procedures, beyond its already verified arbitrary pitch-class fallback in v0.8?
- What is the best *optimized, independently designed* conventional or mixed-frame code, with human-readable annotations, for various workflows?
- Under what distribution of keys, roots, chord templates and selected sources are proposed coordinates shorter, equal, or longer?
- What are the costs with **registered voicings, simultaneous duplicated pitches, timing, voice-leading, and DAW events**?
- Can operations be measured with declared algorithms and optimized conventional baselines, distinct from symbol lengths?
- Does the system aid actual learners? This requires empirical data, not a Lean theorem.

**Proposed next version v0.11:** extend the explicit *construction grammar* to general root-selected note sets and chromatic/ocean steps. Create reciprocal parsers and only then benchmark the larger domain from v0.8. Avoid treating an unrestricted 12-bit pitch mask as an explanation of the authored method.

## How to reproduce

```sh
python3 -m benchmark.equal_information_cost_v0_10
python3 -m unittest discover -s tests -p 'test_*.py' -v
lake build
```

`lake build` requires the pinned Lean 4/Mathlib toolchain and a network/cache; in this environment it was not run. GitHub Actions is the authoritative kernel check once pushed. The numbers above were generated locally with Python, no personal music datasets.
