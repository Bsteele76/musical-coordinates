# Musical Coordinates v0.19 — Larger Multi-Voice Passage Benchmarks

**Research status:** Python implementation validated locally; new Lean file is a formal proof **candidate** until the repository's GitHub Actions Lean job passes. This work does not prove universal notation superiority or faster human learning.

## 1. Objective and fair comparison

Previous versions established a typed ten-field registered NoteEvent (v0.16), a per-voice signed-distance text stream (v0.18), and permanent parent-point lookups (v0.17). Version 0.19 asks whether those properties survive **longer passages with simultaneous voices**, changing source frames, and repeated material, and how the character counts scale.

Seven lossless text representations encode **the identical ten fields** per note: identity, onset tick, duration ticks, voice, channel, velocity, exact MIDI pitch (register included), parent-collection orientation, modal center, and a declared analytical/author source point.

1. Absolute MIDI-number text (`absolute_midi`): Version 0.16 inherited-frame grammar.
2. Permanent-collection registered coordinates (`coordinate`): same grammar with `octaveBucket.localChromaticOffset` as its pitch field.
3. Modal-relative registered coordinates (`modal_relative`): same grammar with modal-center-relative pitch field.
4. Voice-relative absolute MIDI text (`voice_delta_absolute`): Version 0.18's per-voice repeat/signed-distance optimization.
5. Voice-relative permanent coordinates (`voice_delta_coordinate`): identical optimization, coordinate seed/direct fallback.
6. Voice-relative modal-relative coordinates (`voice_delta_modal_relative`): identical optimization, relative seed/direct fallback.
7. Compact numeric JSON (`compact_json_absolute`): one ordered 10-number tuple per note; declared tuple-field schema preserves context and author tags, with no reliance on an outside note map.

The Python decoder verifies exact event-object reconstruction for all seven representations, with strict canonical serialization. String lengths are ASCII characters (equal to UTF-8 bytes for **these text encodings**, not equivalent to compressed or binary files). There is no unearned claim that a naive absolute-MIDI-number text stream is optimal MIDI or MusicXML.

## 2. Source basis — exactly what is and is not real music

The three historical/public-domain **melodic materials** and score-setting links are those already documented in `docs/REAL_PASSAGES_v0_15.md`. The new `benchmark/long_form_score_fixtures_v0_19.json` freezes the v0.15 ABC excerpts and its parsed **pitch classes plus written onset/duration ticks**. It does not contain all original ABC notation semantics. Version 0.19 deliberately supplies **new, constructed octave realizations** so they can become MIDI 0–127 notes; the original register is not recoverable from v0.15's pitch-class reduction.

| Score-informed constructed arrangement | Melody source | Score-derived evidence | Added/constructed information |
|---|---|---|---|
| *Ode to Joy*, 16 bars | Beethoven melody, [ABC setting](https://smile-pi.github.io/smilepi_music/) | 62 melody notes in the v0.15 excerpt (pitch class and note timing) | 16 authored D-key bar-by-bar chords, three accompaniment voices, octaves, velocities, author tags |
| *Amazing Grace*, 16 bars plus pickup | Traditional New Britain melody, [Josh Larios ABC setting](https://github.com/rjl20/abc-tunebook/blob/master/Combined_Tunebook.abc#L2522-L2538) | 34 melody notes; 14 **published chord labels** used as harmonic categories | Actual chord-note voicings, octaves, velocities, author tags |
| *Greensleeves*, eight bars plus pickup | Traditional melody, [ABC setting](https://abcnotation.com/tunePage?a=trillian.mit.edu%2F~jc%2Fmusic%2Fabc%2Fprogram%2FGreenSleeves%2F0002) | 39 melody notes; nine published chord labels, including E7/G♯ | Actual chord-note voicings, octaves, velocities, author tags |

These are **score-informed, constructed multi-voice arrangements**. **They are not transcriptions of original four-part scores, original accompaniment parts, audio performance, or composer-intended construction perspective.** For *Ode to Joy* the chord labels themselves are newly chosen; for the other two melodies the chord **names** come from the selected ABC settings but every sounding accompaniment realization is newly synthesized for the benchmark. The semantic losslessness claim is **about these constructed ten-field NoteEvents**, not about reversible transcription of the original score.

The score-informed corpus has **256** note-event instances: 110 Ode, 78 Amazing Grace, 68 Greensleeves.

### Controlled workload scaling — not real independent compositions

The distinct score-informed *Amazing Grace* arrangement is then repeated with deterministic transpositions and **analyst-declared modal-center pivots** to create five stress cases of **128, 256, 512, 1,024, and 2,048 events** (3,968 total test event instances). This is an engineering stress test of text encoders and knowledge-reuse semantics; it does not add five independent musical works, establish the original tune's intentional modal changes, or provide a representative random sample of recordings.

The combined test workload is **4,224 event instances across eight separately encoded cases**. Some note material is deliberately repeated, so 4,224 is *not* a count of distinct scored musical events or musical works.

## 3. Reproducible pilot results

All three score-informed arrangements together:

| Equal-information representation | ASCII characters |
|---|---:|
| Absolute MIDI-number text | 6,006 |
| Voice-relative absolute MIDI-number text | **5,967** |
| Permanent-coordinate registered text | 6,298 |
| Voice-relative permanent coordinates | **5,988** |
| Modal-relative registered text | 6,294 |
| Voice-relative modal-relative text | 5,988 |
| Compact JSON ten-field arrays | 7,283 |

- Coordinate voice-relative compression: **310 fewer of 6,298 = 4.922%** compared with its *own* baseline.
- Absolute MIDI voice-relative compression: **39 fewer of 6,006 = 0.649%** compared with its *own* baseline.
- The **equally optimized absolute-MIDI delta** text is **21 characters shorter** than the voice-relative coordinate text in the score-informed corpus. No unique universal superiority was demonstrated.

Across **all** score-informed and repeated/transposed test instances (repeated material counted again), the lengths are: 109,267 absolute MIDI, 114,447 permanent coordinates, 108,647 voice-relative absolute, 109,029 voice-relative coordinate, and 130,801 numeric JSON. This combined total is primarily an engineering workload total; the score-informed total above is a clearer limited test of musical source material.

| Stress workload | Voices | Absolute delta | Coordinate delta | Coordinate delta minus absolute delta |
|---|---:|---:|---:|---:|
| 128 events | 5 | 3,063 | 3,078 | +15 |
| 256 events | 5 | 6,315 | 6,339 | +24 |
| 512 events | 5 | 12,825 | 12,876 | +51 |
| 1,024 events | 5 | 26,211 | 26,302 | +91 |
| 2,048 events | 5 | 54,266 | 54,446 | +180 |

These counts include metadata and declared reference frames. We do not interpret the smallest character count as the least human cognitive work or best interface.

## 4. Permanent-address knowledge reuse

For events whose pitch classes fall in the seven-note parent collection, the implementation identifies a stable diatonic parent point, then checks equality of the regular parent-triad lookup across:

- Permanent-point dictionary.
- Seven materialized tonic-relative tables.
- Optimized conventional shared-point map.
- Major/minor template plus modal alterations.

Chromatic outsiders are **reported separately**. A sounded diatonic point is **not** equated with the `source_point` field, which is a separate author/analyst construction selection. In the coordinate-preserving workflow, the point and its parent collection remain stable when the declared modal home moves. An optimized conventional model using the same shared point map **ties** the direct lookup and is not forced to rewrite every degree label.

This benchmark does **not** measure actual human cognitive workload. A future user study must independently test mental retrieval speed, map switching, mistakes and learning time.

## 5. Lean proof boundary and implementation details

`MusicalCoordinates/LongFormBenchmarks.lean` imports the previously verified `VoiceRelativeReuse` theorems. It adds:

- **Streaming compositionality**: two contiguous chunks encoded with correctly inherited per-voice state produce the same tokens as encoding the concatenation once.
- **Chunk decoding**: the decoded whole stream preserves the original note-voice sequence, provided the second chunk keeps the first chunk's updated voice state.
- **Repeated modal pivot invariance**: the regular parent-point triad-quality result is the same along any list of modal centers.
- **Registered passage recovery**: reuses v0.16 typed event round-trip semantics.

**What Lean does not verify:** ABC source authenticity; source register/arrangement choices; Python text grammar/parser; character totals; the comparative performance of all possible alternative encodings; actual hearing or learning efficiency.

The new Lean file is a **candidate until GitHub Actions compiles it**. Do not describe the new mathematical claims as machine-checked based only on local Python success.

## 6. Local testing

Run from the repository root, which must contain Versions 0.11–0.18 and their dependencies:

```bash
python -m unittest discover -s tests -p 'test_long_form_v0_19.py' -v
python -m benchmark.long_form_v0_19 > /tmp/v0_19_recomputed.json
```

To run all existing tests:

```bash
python -m unittest discover -s tests -p 'test_*.py' -v
```

The local working bundle available to create this update contained Versions 0.15–0.18, plus the v0.17 and v0.18 Lean repairs. **69 available Python tests passed locally** (18 new and 51 from v0.16–v0.18). The full earlier historical Python suite and all Lean modules must be checked in the complete repository using GitHub Actions.

## 7. GitHub Desktop update — seven files

1. Download and **Extract All** from the new Version 0.19 ZIP. Do not upload the ZIP itself as Lean source.
2. Open GitHub Desktop and select the **`musical-coordinates`** repository.
3. Select **Repository → Show in Explorer**.
4. Copy the **contents** of the extracted package into the repository, preserving the `MusicalCoordinates`, `benchmark`, `tests`, `docs`, and `results` folders. Allow replacement of the root `MusicalCoordinates.lean`, which adds the new module import. Leave `.git` and `docs/index.html` unchanged.
5. Return to GitHub Desktop. You should see **seven changed/added files**.
6. In the **top Summary** field, type: `Add long-form multi-voice benchmark proofs and tests`.
7. Click **Commit 7 files to main**, then **Push origin**.
8. Open [GitHub Actions](https://github.com/Bsteele76/musical-coordinates/actions). Check both **Lean** and **Python** jobs. If Lean fails, inspect the first substantive error, not only the terminal `build failed` line.

## 8. Research next steps

1. Expand beyond constructed accompaniment to authentic multi-staff, polyphonic MusicXML/MIDI source editions with explicit provenance and license permissions.
2. Use a byte-level optimized equal-information comparator—e.g., full MIDI performance content **plus** a documented sidecar carrying the lost author/context fields; or a semantically exact MusicXML profile. Do not compare a lossy MIDI-only export as if it preserved all ten fields.
3. Separate character/byte efficiency from task-level steps (lookup/relabel operations) and controlled human learning tests.
4. Evaluate longer *independent* recordings and passages across genres, rather than overcounting repetitions of one source.
