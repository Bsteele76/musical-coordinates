# Musical Coordinates v0.21 — Independent Scores: Multi-Source Pilot

## Question
Do results from v0.20 generalize across several independently published scores, different numbers of concurrent parts, and different collection anchors?

## What this release **does** and **does not** test
This pilot contains **three distinct published Bach settings**, but only **254** modeled note events, of which just 31 come from the two newly sampled printed-score excerpts. The v0.20 BWV 269 extraction has 223 modeled events; the other two are intentionally short.

- Bach, **Aus meines Herzens Grunde, BWV 269**: v0.20 four-part normalized score, existing v0.20 provenance and explicit manual-source limitations.
- Bach, **Gib dich zufrieden und sei stille, BWV 510**, F-major: short opening excerpt, *two independent staves*, not four-voice SATB; public-domain printed score: https://www.mutopiaproject.org/ftp/BachJS/BWV510/BWV-510/BWV-510-a4.pdf
- Bach, **Ich dank dir, lieber Herre, BWV 347**, A-major: short four-line excerpt on a grand staff; public-domain printed score: https://www.mutopiaproject.org/ftp/BachJS/BWV347/bwv347/bwv347-a4.pdf

**Critical audit qualification:** The two new excerpts were manually sampled from score images and are **not independently note-by-note audited**. They are proof-of-pipeline samples, not authoritative musical editions. The same limitation remains for the earlier BWV 269 hand-normalization. All source files and precise excerpt descriptions are declared in `benchmark/polyphonic_corpus_v0_21.json`. No claim is made that these samples exhaust the source scores or preserve their complete engraving.

## Equal-information benchmark
Every ASCII codec preserves the ten fields of the Version 0.16 `NoteEvent` model, including timing, duration, voice, channel, velocity, exact MIDI number, collection, modal center, construction source tag, and event identity. The comparisons are *not* semantically equivalent to complete binary MIDI or MusicXML files, because those formats communicate other fields and may omit the model's analytical context.

| Pilot | Events | Voices | Absolute text | Abs+voice delta | Coordinates | Coordinates+voice delta |
|---|---:|---:|---:|---:|---:|---:|
| bwv269_four_part_full | 223 | 4 | 5,378 | 5,352 | 5,623 | 5,357 |
| bwv510_two_staff_excerpt | 15 | 2 | 332 | 331 | 348 | 333 |
| bwv347_four_part_excerpt | 16 | 4 | 344 | 339 | 361 | 343 |
| **Total** | **254** | — | **6,054** | **6,022** | **6,332** | **6,033** |

The coordinate voice-delta encoding saves **4.722%** against its own uncompressed coordinate baseline; optimized absolute-MIDI-number text remains **11 characters shorter** across the three encoded streams. This is a tiny, genre-concentrated pilot, not evidence of universal superiority.

The source models use only note-on-like events with duration, not full notation, lyrics, rests, staccato, ties (after merging), or tempo mapping. Analytical modal changes are tested separately and **must not be attributed to the composers**. Exact round-trips establish **software preservation of the extracted model**, not source-score fidelity.

## Formal proof scope
`MusicalCoordinates/IndependentScores.lean` proves list-of-work flattening, per-work typed round-trip, per-voice subsequence preservation under concatenation, and encoding injectivity over the modeled event list. It proves neither the manual transcriptions nor the Python character counts. These Lean statements are **candidates until GitHub Actions compiles them**.

## Local regression
Python: new suite checked on the current source workspace; also checked available v0.16–v0.20 test suites. Older dependencies that exist only in the public GitHub repository must be checked by GitHub Actions. No local Lean compiler was available.

## Reproduce after copying into the GitHub repository
```
python -m unittest discover -s tests -p 'test_polyphonic_corpus_v0_21.py' -v
python -m benchmark.polyphonic_corpus_v0_21
```

## Source licenses and publication
Both new excerpts were drawn from Mutopia editions described as Public Domain. Links above let reviewers audit the image-based normalization. The v0.20 source link and its provenance are preserved in the prior fixture. See also the Mutopia site: https://www.mutopiaproject.org/ .

## Next needed research
1. Independently audit each printed-score transcription note-by-note.
2. Import authoritative machine-readable symbolic scores where licensing permits, rather than manually normalized previews.
3. Select a stratified, preregistered sample across composers, genres, chromatic densities, and independent voice counts.
4. Compare against genuinely semantically equivalent MIDI/MusicXML *plus* declared analytical fields, including field overhead and lossless encoding costs.
5. Evaluate music-learning workload experimentally rather than asserting cognitive improvement from computational counts alone.
