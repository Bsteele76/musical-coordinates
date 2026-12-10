# Musical Coordinates v0.18 — Voice-relative Compression and Permanent-Address Reuse

**Status at package preparation:** new Python tests pass locally; Lean module is **UNCOMPILED** in this environment and must be checked by GitHub Actions. Do not describe the new theorems as formally verified until CI succeeds.

## Research questions

1. Given exact multi-voice note events, can each voice retain its prior note and communicate a signed pitch displacement rather than repeating an absolute or registered pitch?
2. Once the parent collection is known, can a note's permanent diatonic point be reused when the modal home changes, and what is the price of converting that point to an ordinal scale degree?
3. Is there a unique compression advantage over an **equally optimized conventional representation** that also uses per-voice signed differences and one shared underlying pitch-class/point map?

The notation is an experimental *textual note-event wire format*. MIDI binary and MusicXML are **not** equal-information comparators in this version. This version extends v0.16 registered-note semantics and v0.17 point-reuse semantics; it does not assume a score-to-audio transcription or prove how humans memorize musical information.

## 1. Source event and grammar

Every note preserves these ten fields from v0.16: note ID, onset tick, duration tick, voice number, MIDI channel, velocity, exact MIDI pitch in `[0,127]`, collection pitch-class orientation, modal center, and authored construction source. The source tag is **not** automatically the current sounding point.

The original full event format (`v0.16`) remains authoritative. The v0.18 streams substitute **only** the last pitch token; all the frame headers, time stamps, note identities and other information are unchanged.

An event for the first note in each voice uses a *seed*: an absolute MIDI number such as `60`, or a registered collection-relative token such as `5.0`. Subsequent pitches of the **same voice**, ordered by `(onset_tick,note_id)`, may use:

- `=` — repeat preceding pitch;
- `+2` — ascend two semitones;
- `-3` — descend three semitones;
- a complete pitch token if that is shorter.

The encoder always picks the shorter token and breaks ties in favor of the signed displacement. For a given codec this yields a unique canonical ASCII stream. A delta's reference point is the last onset-ordered note event in the **same voice**, even when earlier notes overlap. A voice that hasn't appeared before cannot begin with `+2` or `=`. Noncanonical redundant forms, impossible pitch ranges and incorrect frame declarations are rejected. Decoding round trips every defined event field.

The six tested text codecs are:

- `absolute_midi`, `coordinate`, and `modal_relative`: original v0.16 full-pitch codecs;
- `voice_delta_absolute`, `voice_delta_coordinate`, and `voice_delta_modal_relative`: identical contextual metadata and identical per-voice signed-difference compression, differing only in the required full-pitch seed/fallback format.

**Fairness:** giving the optimized absolute-MIDI baseline exactly the same pitch-delta algorithm prevents a false advantage due to handicapping a conventional system. These are equal-information ASCII texts, *not* traditional staff notation nor a serialized MIDI file.

## 2. Corpus and verified Python measurements

The pilot contains **166 events in 7 passages**. Five passages were already included in v0.16: a four-bar score-derived *Ode to Joy* melody (15 events) and four deliberately authored polyphonic, repeated-pitch, boundary and constant-frame examples (63 events). This version adds two explicitly **authored** examples (24 and 64 events) to exercise multiple voices, modal home changes and signed stepwise motion. No newly authored case is represented as an excerpt from a recorded song or from a historical composer.

| Equal-information text encoding | Total ASCII characters |
|---|---:|
| v0.16 absolute MIDI-number text | 3,939 |
| v0.18 absolute-MIDI **per-voice delta** | **3,892** |
| v0.16 permanent collection-coordinate text | 4,122 |
| v0.18 collection-coordinate **per-voice delta** | **3,908** |

In this deliberately small sample, the coordinate pitch format benefits from compression by **214 / 4,122 = 5.192%**. The absolute-MIDI text benefits by **47 / 3,939 = 1.193%**. Crucially, **the equally optimized absolute-MIDI text is still 16 characters shorter (3,892 vs. 3,908)**. A shorter coordinate message in some subsets does not establish general superiority or a human-learning benefit.

These counts are *ASCII character* lengths including context, timing, identity, voice, channel, velocity and source tags. They are not bits, bytes in a Standard MIDI File, execution wall-clock time, or cognitive workload. File-size savings from general compressors, dictionary compression or sophisticated binary codecs are not claimed.

## 3. Permanent-address and modal-home workload

For each event, compute the pitch class relative to the **declared** parent collection origin. If it equals one of the seven standard diatonic offsets `(0,2,4,5,7,9,11)`, map it to a permanent point `Do` through `Ti`. Otherwise report it as a **chromatic outsider**, not a forced diatonic point. Source-point author tags remain independent.

Across this pilot:

- **125 events** have a diatonic permanent address in their declared parent collection.
- **41 events** are chromatic outsiders under this restricted seven-point mapping.
- **43 events** revisit an identical registered pitch under the same collection but a **different** declared modal center, relative to a previously seen matching note in the finite sample. The permanent diatonic point remains unchanged for these comparisons.

An ordinal degree can be recovered by `d=(point-modal_center) mod 7`, and a point from a degree by `point=(modal_center+d) mod 7`, with zero-based arithmetic internally. A declared mode is necessary to recover a permanent point from the degree alone.

The point-addressed lookup benchmark performs 125 direct permanent-point chord-quality queries without an intermediate degree conversion. A specifically *materialized* seven-mode ordinal table incurs 125 point-to-degree conversions to answer those same point-addressed requests; an optimized conventional implementation with a **shared permanent map ties exactly**. If the workload arrives in degree-addressed form, the direct ordinal table can be cheaper. Neither architecture dominates every interface.

The `QUALITIES` table contains standard regular **diatonic parent-collection triads only**. We are not asserting all notes are harmonized with those triads, that these are a composer's intended chord constructions, or that modal center can be reliably inferred from unannotated audio.

## 4. Formal results and their limits

`MusicalCoordinates/VoiceRelativeReuse.lean` includes theorem candidates for:

- Exact one-step signed pitch reconstruction (seed, repeat, ascent, descent), with the prior pitch explicitly present;
- Any finite interleaving of voice-indexed pitches, with independent per-voice last-pitch state;
- Updating one voice without altering a different voice's state;
- Correct pitch transport of a v0.16 typed registered note;
- Invariance of regular diatonic point-local chord-quality lookup when only modal home changes, and equivalence with an optimized conventional shared-map lookup.

These assertions are mathematically scoped. **They do not constitute a machine proof of the Python text parser, its minimal-token selection, text character totals, MIDI export, audience comprehension, musical interpretation, or a universal lower bound.** The Lean environment is not present here, so GitHub must verify the new theorem candidates.

## 5. Tests and reproducibility

Local verification:

- `18/18` new v0.18 Python unit tests passed.
- `16/16` available v0.16 and `17/17` available v0.17 tests also passed: **51 available tests**.
- New tests include all **84 parent-collection/modal frames × 128 pitches = 10,752** one-note cases; all **128 × 128 = 16,384** adjacent two-note pitch pairs, three delta codecs; simultaneous and overlapping voices, metadata round-trip, and canonical/invalid encoding checks.
- Some earlier v0.12-v0.15 Python tests cannot be executed in this temporary workspace because v0.11's `benchmark.general_chord_construction_v0_11` module was not included in the uploaded package archives. **Your GitHub repository has the earlier files; its CI test is the whole-project verification.**

After uploading the six files into the actual repo root:

```bash
python -m unittest discover -s tests -p 'test_*.py'
python -m benchmark.voice_relative_reuse_v0_18 > results/voice_relative_reuse_v0_18.json
lake build
```

The Python `report()` emits all seven per-case lengths, signed/repeat token counts, stable-point reuse measurements, corpus provenance and limitations. These results are deterministic for the built-in corpus.

## 6. GitHub Desktop installation

1. Download `Musical_Coordinates_v0_18_Voice_Relative_Reuse_GitHub_Update.zip` and **Extract All**.
2. In GitHub Desktop select `musical-coordinates`; pull if available; choose **Repository → Show in Explorer**.
3. Copy the **contents** of the extracted folder into the repository preserving their paths. Replace the root `MusicalCoordinates.lean` and merge the `MusicalCoordinates`, `benchmark`, `tests`, `docs`, and `results` directories. Never touch `.git` or replace `docs/index.html`.
4. Confirm 6 changed files. Use the summary `Add voice-relative reuse proofs and benchmarks` and click **Commit to main**, then **Push origin**.
5. Open https://github.com/Bsteele76/musical-coordinates/actions and inspect **Lean** and **Python**. Only describe the new Lean work as verified once the new GitHub workflow is green. If a Lean theorem fails, examine the *first* compiler error and make a one-file repair, preserving the already passing older code.

## 7. Next research options

Test long real-world multi-voice passage data with independently verified collection/modulation annotations; benchmark binary equal-information encodings with explicit reconstruction of all ten fields; isolate grammar efficiency from search/inference costs; and design controlled human-learning experiments if cognitive claims are desired.
