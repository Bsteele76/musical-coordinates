# Musical Coordinates v0.15 — Real-Score Passage Pilot

**Status:** Python validation completed locally; the new Lean module is a proof candidate until the GitHub workflow passes. No universal superiority, human-learning outcome, or full-score reconstruction is claimed.

## 1. What changed

Versions 0.12–0.14 tested constructed pitch-class messages. Version 0.15 introduces **three source-attributed pieces of real music** as the input for a reproducible, limited-scope benchmark. The source is printed ABC note data and, when present, the chord tags from a particular published setting. There are **no generated random note combinations or claimed AI audio transcriptions** in this new corpus.

### Source settings and declared analyses

| Case | Source / material | Declared Musical Coordinates context | Representations used |
|---|---|---|---|
| Beethoven, *Ode to Joy*, 16-bar melody excerpt | [Edify Music interactive ABC example](https://smile-pi.github.io/smilepi_music/), `K:D`, `L:1/4`, `M:4/4` | `6:1` (D parent, Ionian mode) | Eight **two-bar melody pitch-class reductions**; no invented accompaniment |
| *Amazing Grace*, 16 bars with pickup | [Josh Larios, ABC tune X:16](https://github.com/rjl20/abc-tunebook/blob/master/Combined_Tunebook.abc#L2522-L2538), `K:C`, `L:1/4`, `M:3/4` | `4:1` (literal score key header; modal center an analytical declaration, not proven tonic) | Seven melody windows; fourteen source-annotated chord-tag spans |
| *Greensleeves*, eight-bar opening with pickup | [ABC setting with chord tags](https://abcnotation.com/tunePage?a=trillian.mit.edu%2F~jc%2Fmusic%2Fabc%2Fprogram%2FGreenSleeves%2F0002), `K:Am`, eighth-note length | `4:6` (C parent, Aeolian A) | Four melody windows; nine source-annotated chord-tag spans |

These sources contain traditional/public-domain underlying compositions, but a particular notation setting can still contain transcription or arrangement choices. The fragments are attributed to the settings used; do not present them as composer autographs or as a definitive universal harmonic interpretation. Excerpts are embedded as short, transparent benchmark fixtures, not as external network downloads or unlicensed MIDI files.

**Temporal interpretation.** Each source has explicit ABC note lengths and bar divisions. The parser uses 24 ticks per quarter note; for *Greensleeves* the ABC unit is one eighth note (12 ticks). Pickups and shortened final bars are kept as actually written, not forcibly rounded to a full measure. ABC features outside this documented subset are rejected instead of silently ignored.

## 2. Two different analytical event types — neither is a complete score

1. **Melody bar windows.** Join consecutive written bars until at least three distinct pitch classes exist; output root = first sounding pitch class in the window and a set of the others. Each new window carries its own onset and total window duration. **This is a pitch-class reduction, NOT a sounding chord and NOT a reversible representation of the source melody.** It loses order, octaves, rests within the window, rhythmic detail, repetitions, phrasing, articulation and dynamics.
2. **Published chord-label spans.** Read literal quoted ABC tags (e.g., `"Am"`, `"E7"`), map each known major/minor/7th label to its dictionary pitch classes, and maintain the label until the next literal tag. This is a reduction of a **published harmonic annotation**, not a claim that these notes sound in the melody-only source, not a transcription of performed voicings, and not an assertion of the historical composer's construction perspective.

All reduced events use a **declared analytical source point 1** for reproducibility, not inferred author intention. Each event preserves: parent collection, declared modal center, onset tick, duration tick, root, construction source, ordered analytical construction steps, and realized pitch-class members. The existing Version 0.14 encoders reconstruct that same **reduced Meaning**, not the full ABC original.

The score examples demonstrate why collection must not automatically change to accommodate a chromatic pitch: the *Greensleeves* melody includes G♯ (pitch class 8), outside the C-parent collection, while its `4:6` declaration remains stable. The *Amazing Grace* **chord annotation**, though not its melody, includes F♯ via the published D-major label in a score with `K:C`. These are observable properties of the selected score **settings**, not proof of harmonic modulation.

## 3. Finite benchmark results

Executed locally with the v0.12/v0.13/v0.14 encoder/decoder implementations and 16 new unittest methods; 53 tests passed in the local compatibility workspace including the 37 prior available tests.

| Metric over the 42 reduced events from the three sources | Result |
|---|---:|
| v0.12 repeated full-event headers, coordinate scheme | 909 characters |
| v0.13 passage frames, coordinate scheme | 798 characters |
| v0.14 independent inheritance, coordinate scheme | 798 characters |
| Savings vs repeating v0.12 headers | **111 / 909 = 12.21%** |
| Additional v0.14 savings vs v0.13 on these pieces | **0%** |
| v0.14 custom annotated absolute-star scheme | 801 characters |
| v0.14 optimized relative scheme | 798 characters |

*Interpretation:* These three source settings retain a constant collection/modal reference frame through each analyzed passage, so Version 0.14's independent-field inheritance offers **no extra savings over Version 0.13** on this sample. That null result is useful, and it should not be concealed by concatenating unrelated works to force extra frame changes. Both optimized coordinate and relative comparators tie on length for this pilot; the custom absolute-star representation is just three characters longer in this corpus. It would be invalid to present this as general victory over conventional staff notation, Roman numerals, or ABC itself, because those systems are not equal-information comparators for the same reduced Meaning object as currently constructed.

### A distinct, testable workflow result: transposition

For each of the 42 reduced events, transpose the **event and its parent collection together** by each of the eleven nonzero semitone distances, retaining its declared modal center and source instruction. This produces 462 comparisons in each scheme:

| Encoded EVENT BODY (not whole passage) | Unchanged after 462 transpositions |
|---|---:|
| `coordinate_sparse` | **462 / 462** |
| `relative_sparse` optimized comparator | **462 / 462** |
| `star_sparse` root-named comparator | **0 / 462** |

This is a **specific label-invariance comparison**; it is not evidence that relative notation cannot achieve the same property. In fact, the optimized relative comparator tied exactly. We are not quantifying mental labor, conversion speed, or retypes in an actual DAW/editor.

## 4. Lean theorem boundary

`MusicalCoordinates/RealPassageReductions.lean` extends the machine-readable theorem library with:

- Preservation of an arbitrary list of **already reduced** typed events under the verified v0.14 encode/decode grammar.
- A witness that different note orders can have identical pitch-class membership; full melody recoverability cannot be inferred from preserving only a pitch set.
- An explicit same-frame inheritance property for repeated event context.

These are **new proof candidates** until the Github Lean workflow completes. Lean does not certify that the score fragments were copied correctly from their sources, does not run the Python ABC subset parser, and does not mathematically establish the numerical benchmark totals. Tests and supplied source snippets enable an independent auditor to inspect those issues.

## 5. Reproduce

The new GitHub update is six files. Merge into the existing `musical-coordinates` repository, preserving its layout and `.git` directory. The previous v0.12, v0.13 and v0.14 modules must already be present (as verified in commit `0928399`). GitHub Actions runs the existing workflows after the update.

Local commands from the repository root:

```bash
python -m unittest discover -s tests -p 'test_real_passages_v0_15.py' -v
python -m benchmark.real_passages_v0_15 > /tmp/v0_15_recomputed.json
```

The JSON supplied in `results/real_passages_v0_15.json` records per-piece counts and underlying totals. The earlier workflow should compile the root `MusicalCoordinates.lean`, which imports this module. If GitHub Actions fails, inspect the first Lean error rather than infer that the musical claim has been disproven.

## 6. Open research problems — not yet proved

- How do we encode **true note-by-note registered music** (voices, pitch/register, onsets, durations, rests, velocity, overlaps, ties, timbre, expressive playing and timing) with unambiguous reconstruction, without hiding information in annotations?
- How does a coordinate stream compare with **equally informative standard MIDI/MusicXML**, and what exactly counts as a symbol, token, byte, operation or human task?
- Who determines the modal center when the evidence is ambiguous, and should the analyst store alternate hypotheses?
- How should one represent an independently claimed **composition perspective** when it cannot be recovered from pitches alone? Label analyst inference separately from author-provided instruction.
- Does any measured efficiency improvement persist across larger, independently selected, stylistically diverse corpora, not only three short score examples?

The next useful milestone is **v0.16: a registered multi-voice note-event grammar**, followed by comparisons with MIDI/MusicXML on exactly the same semantic content. That would make the broader efficiency hypothesis substantially more testable.
