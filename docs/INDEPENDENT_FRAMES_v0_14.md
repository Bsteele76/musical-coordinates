# Musical Coordinates v0.14 — Independent Musical Frames

**Research candidate.** Version 0.13 was confirmed passing in GitHub Actions at commit `49f2eeb` in the supplied screenshot. Version 0.14 is a *new* update; its Lean module has NOT been compiled locally and awaits the next GitHub Actions run. Python tests have passed locally.

## 1. Research question

Does a musical passage need to repeat the collection whenever only the modal center changes? Does it need to repeat the modal center whenever only the collection changes?

Not if the notation defines a reliable inheritance rule. This version adds independently inherited components to v0.13's event-stream grammar. The point is to preserve the **same full musical information** while reducing repeated declarations. It is a targeted compression result, not a claim that ordinary conventional notation cannot be equally optimized.

## 2. The four transition types

Each event is a v0.12 compact chord packet preceded by the minimum canonical frame update. The first event must declare **both** components.

| Before `@` | Meaning | Example |
| --- | --- | --- |
| `4:6` | Declare collection clock 4 and modal center 6 | `4:6@0+24|6/12` |
| *(nothing)* | Inherit both unchanged components | `@24+24|6/12` |
| `:2` | Inherit collection; set modal center to 2 | `:2@48+24|6/12` |
| `5:` | Set collection clock to 5; inherit modal center | `5:@72+24|5./12` |
| `6:3` | Declare both changed coordinates | `6:3@96+24|5/12` |

The following five-line example is an **actually round-trippable passage** created with the Python program. It preserves the same absolute sounding pitches while explicitly changing the frames and therefore changing some *relative* chord-body tokens.

```text
4:6@0+24|6/12
@24+24|6/12
:2@48+24|6/12
5:@72+24|5./12
6:3@96+24|5/12
```

Within the complete packet, `@` marks onset and the following `+` duration (in arbitrary ticks); `|` separates timing from the compact chord body. The grammar permits `@` within *authored diatonic-step overrides* in the chord body, so the text decoder splits at the **first** `@`, not every `@`.

**Critical semantic rule:** Inheritance copies the previous event's declared *coordinates*; it does **not** imply that the musical chord or its root has stayed the same, and it does **not** infer a modulation from sound. The next event still declares its timing, root, construction source, and any authored-step/chromatic overrides. Pitch classes are recovered by the existing v0.12 decoder.

## 3. What is preserved

The Python serializer round-trips each v0.11 `Meaning` value, preserving:

- Collection origin (one of 12 chromatic pitch-class origins, displayed on the 1–12 clock).
- Independent modal center (1–7).
- Event onset tick and positive duration ticks.
- Chosen sounding root and selected source perspective (1–7).
- Ordered, author-selected diatonic step instructions, including step changes that produce identical sounding pitches.
- The ordered realized *pitch classes*.

It does **not** encode registered octaves or note voicing, instrument tracks, velocity, articulation, dynamics, full MIDI channel semantics, or all possible composer intentions.

## 4. Fair comparison against v0.13

All three representations already supported by v0.12 are given the **same** new inheritance rule:

1. `coordinate_sparse` — collection-relative coordinates and the source perspective.
2. `relative_sparse` — an equally optimized source-annotated relative representation.
3. `star_sparse` — a custom source-annotated absolute-pitch comparator, **not** a standard industry chord-symbol grammar.

For each passage and each scheme, we check `decode(encode(events)) == events`. Character counts are Python Unicode code-point lengths **including** event times, chord bodies, prefixes, and newline separators. The baseline is v0.13's already compressed passage stream, not fully repeated v0.12 packets.

The number of additional characters saved relative to v0.13 is exactly:

- Modal-only change: `len(new collection clock number)` (one or two characters).
- Collection-only change: `len(unchanged modal-center number)` (one character).
- Both changed, both unchanged, or first event: zero additional characters.

That identity was checked for every constructed passage and all three schemes. It is **not** a Lean theorem about characters; it is measured and checked in Python.

### Synthetic passage results

The entries below are **constructed test schedules, not transcribed songs**. Values are for `coordinate_sparse`; the other two schemes have the same absolute number of new characters saved, although total baseline lengths can differ.

| Designed passage | Events | v0.13 chars | v0.14 chars | Saved | Savings vs. v0.13 |
|---|---:|---:|---:|---:|---:|
| Steady frame | 16 | 269 | 269 | 0 | 0.00% |
| Occasional modal changes | 16 | 278 | 275 | 3 | 1.08% |
| Mixed frames (both change) | 24 | 431 | 431 | 0 | 0.00% |
| Every event changes both | 12 | 230 | 230 | 0 | 0.00% |
| Returning whole frames | 18 | 325 | 325 | 0 | 0.00% |
| Occasional collection changes | 16 | 276 | 273 | 3 | 1.09% |
| Alternating modal center | 18 | 353 | 336 | 17 | 4.82% |
| Alternating collection | 18 | 359 | 342 | 17 | 4.74% |
| Alternating both components | 18 | 359 | 359 | 0 | 0.00% |
| Interleaved transitions | 32 | 665 | 647 | 18 | 2.71% |
| Two-digit clock transitions | 8 | 156 | 149 | 7 | 4.49% |

Across all **196 events in these deliberately chosen examples**, the coordinate-sparse representation uses **3,627 characters instead of 3,692**, saving **65 characters (1.76%)** compared with v0.13. This is not an expected saving rate for real music: the test schedules were specifically chosen to include many different kinds of frame transition.

The equal-information custom absolute-star comparator saves the **same 65 characters** by using the identical component-inheritance rule; no exclusive advantage is demonstrated by this benchmark.

## 5. Verification scope

### Python — checked locally

- **37 Python tests passed** across the locally available v0.12, v0.13, and new v0.14 tests.
- Exhaustively tested all **84 × 84 = 7,056 ordered two-frame transitions** for each of the **three** encodings (21,168 two-event round trips for v0.14).
- Checked eleven designed passages, seeded randomized sequences, canonical input rejection, multi-digit collection clock values, authored step overrides, note construction, onset and duration preservation, and transposition round trips.
- Both initial partial declarations and redundant/illegal declarations are rejected.

### Lean — candidate pending GitHub Actions

`MusicalCoordinates/IndependentFrames.lean` defines a **typed** four-case packet transition and proposed theorems for:

- Correct reconstruction from any known or unknown preceding frame.
- Initial full declaration and rejection of partial initial packets.
- Correct compression of only collection, only modal center, or both unchanged.
- Full declaration when both components change.
- Round-trip correctness for any finite list of typed events.
- Injectivity of the typed passage encoder.

The Lean source imports the already-published `MusicalCoordinates.PassageFrames` module. It was written using the same basic proof tactics as v0.13 but **cannot be called Lean-verified until GitHub Actions compiles it successfully**. An automated Lean proof of typed messages is not a proof of the Python text format, its character counts, universal optimality, or cognitive performance.

## 6. How to apply the six-file update

This ZIP is an **incremental update**, not a standalone repository. Preserve all existing modules, Python code, and website files.

```text
MusicalCoordinates.lean                      (replace the root import list)
MusicalCoordinates/IndependentFrames.lean   (new formal module)
benchmark/independent_frames_v0_14.py      (new encoder, decoder, report)
tests/test_independent_frames_v0_14.py     (new Python tests)
docs/INDEPENDENT_FRAMES_v0_14.md           (this document)
results/independent_frames_v0_14.json      (reproducible benchmark output)
```

1. Download and **Extract All** from the ZIP.
2. In GitHub Desktop select the `musical-coordinates` public repository, choose **Repository → Show in Explorer**.
3. Copy the **contents** of the extracted folder into the existing repository, merging folders and replacing only the root `MusicalCoordinates.lean` when asked. Leave `.git` untouched.
4. GitHub Desktop should list six changes. Summary: **`Add independent frame inheritance proofs and tests`**. Leave Description blank.
5. Click **Commit 6 files to main** (the number may differ if files are already present), then **Push origin**.
6. Open [GitHub Actions](https://github.com/Bsteele76/musical-coordinates/actions) and check both Lean and Python jobs. If Lean fails, open the failing step, capture its exact first compiler error, and correct that—not the previous verified releases.

Once the CI run is green, this version is a verified *typed-frame inheritance result plus Python-tested text grammar*, not a blanket superiority proof.

## 7. Next research stage

Version 0.15 should move from hand-designed schedules to explicitly annotated real musical passages, measuring repeated context declarations, root-perspective transitions, and time/voice data. We must predeclare how passages are labeled and compare genuinely equal-information representations; otherwise the measured savings can reflect arbitrary editorial choices rather than notation design.
