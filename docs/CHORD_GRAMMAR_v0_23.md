# Research v0.23 — Explicit Chord Grammar and Lossless Legacy Bridge

**Status:** Python parser/benchmark tested locally. New Lean module is **uncompiled proof candidates until GitHub Actions passes**. This continues the research sequence after verified v0.22. No website or published application v1.0.0 files are modified.

## 1. Research question

Can a chord be expressed unambiguously while independently preserving (a) the selected 12-collection clock, (b) the seven-choice modal home, (c) root location, (d) authored chord-construction source and steps, (e) chromatic alterations, (f) an optional explicit bass address, (g) exact registered MIDI performance events, and (h) the user's original chord-construction label—even when the legacy code's meaning is not yet established?

**Yes, for the defined typed model and experimental canonical text grammar.** This is not yet a complete decoder for every legacy string in the author's spreadsheet, and it is not evidence of faster human reading.

This update EXTENDS the earlier v0.11/v0.12 work: it reuses the pre-existing `V11.Message` instructions and v0.12 default-or-override typed compression instead of replacing them with an incompatible chord theory. Previously verified v0.12 only scoped pitch-class chord construction and event frame; v0.16 separately modeled registered notes. v0.23 connects these *as separate authored layers*.

## 2. Keep four different meanings separate

| Layer | v0.23 meaning | Does a home-only reframe change it? |
|---|---|---|
| Parent collection | One of 12 absolute reference positions | No |
| Modal home | One of 7 permanent continent points | **Yes** |
| Authored construction | Root, 1–7 source template, ordered authored step+alteration instructions | No |
| Registered performance | Exact MIDI pitch, onset, duration, note identity, voice, channel, velocity and source point | No |

A **construction source** is **not** a modal home. The choice `source=1` states which parent seven-point construction template is used; it need not match `home=6` (Aeolian). Separately, a slash-bass token is an *authored annotation*, not something derived from the lowest registered note. A recorded performance can double/omit chord tones, and such differences must be reported, not silently rewritten.

## 3. Author-facing nomenclature

The canonical system's 12 positions, measured as semitone offsets from the selected parent collection, are:

| Internal offset | Permanent name | User-facing point address |
|---:|---|---|
| 0 | Do | 1 |
| 1 | De | 1.5 |
| 2 | Re | 2 |
| 3 | Ri | 2.5 |
| 4 | Mi | 3 |
| 5 | Fa | 4 |
| 6 | Fo | 4.5 |
| 7 | Sol | 5 |
| 8 | Sa | 5.5 |
| 9 | La | 6 |
| 10 | Li | 6.5 |
| 11 | Ti | 7 |

**Important:** Internal packet `r=9` means *offset nine semitones / La*, **not** point nine. The user interface may display `(6)`, `(La)` or the corresponding short code. The modal index `h=6` means Aeolian home, not the semitone offset nine. This type distinction avoids using a single unqualified integer for several different spaces.

Clock: `1=A, 2=A#, 3=B, 4=C, 5=C#, 6=D, 7=D#, 8=E, 9=F, 10=F#, 11=G, 12=G#`. Origin pitch class is `(9 + clock - 1) mod 12` using C=0. Home is separately 1=Ionian through 7=Locrian.

## 4. Canonical experimental packet grammar

For a fully **explicit**, versioned prototype packet:

```
MC23C|c=CLOCK|h=HOME|r=ROOT|s=SOURCE|t=STEP:ALTER,...|b=BASS|n=NOTES|l=LEGACY_HEX
```

Example: *Am* in C collection / Aeolian home, with Ionian **construction source** and authored minor third:

```
MC23C|c=4|h=6|r=9|s=1|t=2:-1,4:0|b=9|n=1.57.0.48.1.0.90.1;2.60.0.48.2.0.90.1;3.64.0.48.3.0.90.1|l=79303334
```

- `MC23C`: root and optional bass **collection-relative internal offsets** 0–11.
- `MC23A`: identical fields except that root and bass are **absolute pitch classes** 0–11. This controlled comparison retains the parent collection and every other piece of information.
- `c=4`: C parent collection; `h=6`: La/Aeolian modal center.
- `r=9`: La point / A pitch class under clock 4. An ocean root (e.g., De, offset 1) is permitted; no diatonic triad quality is automatically assumed.
- `s=1`: source template Ionian; **different field from modal home**.
- `t=2:-1,4:0`: ordered diatonic steps and canonical signed chromatic alterations in `[-6,5]`. Explicit altered and unaltered steps remain authored meaning. `t=-` means no extra chord tones beyond root.
- `b=9`: optional *explicit* bass pitch-class address, or `b=-` if unspecified; it is not a forced lowest-voicing guess.
- `n=ID.MIDI.ONSET.DURATION.VOICE.CHANNEL.VELOCITY.SOURCE;...`: each registered note is separately specified; `n=-` means no registered performance declared. The example has three independently identified notes.
- `l=79303334`: lower-case hexadecimal UTF-8 for the **literal** `y034`. `l=-` means no legacy label. Hex prevents punctuation or Unicode from colliding with the packet delimiters. `a#/y034` can be preserved exactly the same way without decipherment.

The Python parser accepts only the ordered canonical syntax; invalid ranges, duplicates of note IDs, malformed fields, and noncanonical spellings are rejected. This parser is a research prototype, not a MIDI interchange standard or a substitute for complete MusicXML notation.

### Construction semantics

For a root pitch class `R`, template source index `s` (zero-based in this formula), authored step `d` (signed), and chromatic alteration `a`:

```
constructed pitch class = (R + S7[(s + d) mod 7] - S7[s] + a) mod 12
S7 = [0, 2, 4, 5, 7, 9, 11]
```

This retains the author-specified construction instructions, including distinct instructions that happen to yield the same sounding pitch class. The optional full registered note list carries MIDI octaves and temporal/voice information separately. A chord label does *not* by itself select a guitar voicing.

### Reframe vs transpose vs reinterpret

- **Change home:** change only `h`; all chord pitch classes and registered events stay fixed.
- **Change collection without changing sound:** recompute internal root and bass addresses against the new origin; preserve actual note pitches and authored construction source/steps.
- **Transpose sound with collection:** shift registered MIDI pitches and rotate the collection clock by the same semitones; leave the local root, bass, source, and construction instructions unchanged. Reject changes outside MIDI 0–127.
- **Change legacy text:** preserve core construction/performance, modify the opaque annotation only.

If both a voiced performance and construction are included, the system can *report differences* between their pitch-class sets, but it does not silently identify the performance with the chord label. Basic `C`, `Am`, `C/E`, `dim`, and `aug` examples are emitted only where the exact **three distinct pitch classes** correspond to a supported triad. The spelling is a sharps-based convenience, not enharmonic or functional analysis.

## 5. Results: fair same-information encoding comparison

The benchmark constructs **7,056 synthetic chord contexts** (`12 collections × 7 modal homes × 12 possible roots × 7 source templates`). Each one uses a deliberately bounded mixture of three authored step/alteration patterns. It does **not** measure the distribution of chords in real music. Both variants retain *identical fields*, and the only change is whether root and bass tokens are parent-relative or absolute numeric pitch classes.

| Defined packet measure | MC23C | MC23A |
|---|---:|---:|
| Contexts | 7,056 | 7,056 |
| Successful decoder round-trips | 7,056 | 7,056 |
| Total characters | **313,404** | **313,404** |

Of those contexts, coordinate-root is shorter in **980**, absolute-root shorter in **980**, and the two tie in **5,096**. This balanced result is a consequence of the chosen numeric tokenization and constructed corpus; it should not be extrapolated to ordinary chord text, guitarist cognitive load, or speech length. The new verbose packet emphasizes **explicitness and reversibility**, not compression; v0.12 already contains a separate compact construction experiment.

## 6. New Lean proof targets and their boundaries

`MusicalCoordinates/ChordGrammar.lean` proves, *once built in GitHub Actions*:

1. Packing and unpacking the extended typed chord record reconstructs the original `V11.Message` construction and every added field.
2. The packet encoder is injective over those typed records.
3. Registered-note data, bass address, and uninterpreted legacy code survive the round-trip separately.
4. Changing an opaque legacy label cannot change the stored performance or authored construction.
5. Changing an optional bass instruction cannot change the stored registered-note list.

This proof builds on the v0.12 verified `expand_compact_message` theorem; it does not prove the Python text parser, its canonical punctuation, the character counts, enharmonic spelling, or that the author's historic `y034` family has been fully specified.

## 7. Outstanding work before a genuinely complete chord-code language

- Resolve the user-authored grammar of `y034`, `a#/y034`, `v034`, source modifiers, drops, alterations, and separator rules with **user-approved worked examples** before attaching semantic meanings to those strings.
- Define precedence and scope for nested operations and exact root/bass/voicing distinction, including slash-notation collisions.
- Validate representative real spreadsheet rows against actual sounded/MIDI chords.
- Link a parser to the existing application and compare with legitimate optimized conventional representations on an independently sourced chord corpus.
- Optionally formalize the concrete parser in Lean and prove that its text decoder implements the typed semantics.

No invented interpretation is silently attached to a legacy code. That is the distinction that makes the results auditable.

## 8. Reproduction

From the repository root, after installing the ZIP update:

```bash
python3 -m benchmark.chord_grammar_v0_23 > results/chord_grammar_v0_23.json
python3 -m unittest discover -s tests -p 'test_*.py' -v
lake build
```

The local Python tests are verified; the Lean source is a **proof candidate until the GitHub Lean job turns green**. This research update does not modify `docs/index.html`, the publication website, releases, or the application v1.0.0.
