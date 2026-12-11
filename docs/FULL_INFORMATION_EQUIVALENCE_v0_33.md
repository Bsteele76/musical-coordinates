# Musical Coordinates Research v0.33 — Full Musical Information Equivalence

**Status:** Python finite tests passed; new Lean v0.33 module must pass GitHub Actions before the formal results are called verified.

## Why this version exists

A chord label such as `Em` specifies a useful root/quality, but **does not by itself record** whether the author built it from a particular collection location, omitted a seventh, doubled the root, or chose a particular exact registered voicing. A coordinate label is likewise incomplete if it does not encode those requirements. The task is **not** to declare one system a priori better; it is to require all compared encoders to recover the *same specified information*.

The musical frame is shared at a passage boundary: clock 1–12 (which collection) plus independent modal home 1–7. The seven permanent roots are `i d p y x a n` (Do Re Mi Fa Sol La Ti). There is no `v` root. A root plus the defined stack, point-only default or bounded modal-range instruction determines the base collection-relative chord. Chromatic modifications, omitted tone slots, doubled voices and MIDI register are independent metadata.

## Three distinct information tiers

| Tier | Fields recovered | What is deliberately lost |
|---|---|---|
| P: sounding pitch-class **multiset** | Clock, modal home, sounding pitch classes **including multiplicity** | Register, order, authored source instruction, omitted slots, voice-source associations |
| R: registered sounding voices | Clock, modal home, **ordered MIDI notes** | Author-declared source method, original source-tone indexes, explicit omission decisions |
| F: complete authored chord | All of the above plus root point, 0–6 jump count, explicit `default`/`stack`/`range` tag, alterations, base octave, omitted slots, voice-to-source-tone indexes, and exact octave offsets | Duration, onset, velocity, instrument, enharmonic spelling, musical function, fingering and interpretation are **outside this model** |

The Python encoder makes *tier P* and *tier R* genuine lossy projections, not a shortened format deceptively credited with retaining source provenance. Tier F is tested for complete round-trip preservation.

## The decisive concrete example: identical sounding MIDI, distinct authored intent

Within C collection, two author-declared instructions produce **exactly the same registered C–E–G notes**:

* **Complete triad:** Do + 2 jumps. Three source tones, all sounded.
* **Seventh with omission:** Do + 3 jumps (Do–Mi–Sol–Ti), with the final seventh **deliberately omitted**. Four source tones, three sounded.

Both registered MIDI sequences can be `60, 64, 67`, and their sounding multiset is identical. However, the **complete authored constructions differ**. No pure MIDI-pitch-only decoder can know which intention the author had. To guarantee recovery, a notation must also record the distinction.

Another collision: `a^2` and `a>p` produce the same A–C–E but declare two different operations: stack count versus modal-range endpoint. A third collision: an octave shift changes MIDI 69 to MIDI 81 without changing pitch class A.

## The experimental full-information serializations

The following are **research serialization examples** and are not claims about the historical `034` codes or the intended final user interface. The new `^` is an explicit **jump-count delimiter** in the experimental interop grammar; earlier confirmed `a2` remains a separate original construction convention.

* `4:1;a^2!b4!o-!v0@0,1@0,2@0` — point letters; full constructed A–C–E.
* `4:1;6^2!b4!o-!v0@0,1@0,2@0` — numeric relative point control.
* `4:1;vi^2!b4!o-!v0@0,1@0,2@0` — fixed-collection Roman-root control, **not** home-relative Roman analysis.
* `4:1;Am~a^2!b4!o-!v0@0,1@0,2@0` — conventional triad with **explicit provenance/voicing sidecar**.
* `4:1;M[69,72,76]~a^2!b4!o-!v0@0,1@0,2@0` — absolute registered-MIDI list with an explicit sidecar.

The full conventional control recognizes common triad and seventh chord qualities (major, minor, diminished, augmented, seventh, major seventh, minor seventh, half-diminished seventh, diminished seventh, minor-major seventh). For arbitrary alterations and longer constructions, it falls back to an unambiguous ordered list of **source pitch classes**, written `N[...]`, plus the required source and voicing annotations. It is **not** presented as an exhaustive optimized conventional chord-quality grammar.

`!b4` = base octave, `!o-` = no omissions, `!o3` = source tone index 3 is deliberately omitted, `!v1@-1` = emitted voice from source tone index 1, one octave down. Commas separate distinct **authored voice occurrences**, including duplicates. Physical bass is calculated from the smallest registered MIDI pitch, so it need not be confused with the declared starting point. The order of emitted voices is retained.

## New reproducible finite results

This balanced synthetic corpus contains 3,024 fully authored chord contracts covering 12 collections, 7 roots, bounded regular triads, sevenths, ninths and thirteenths, point defaults, jump and range methods, alterations, omissions, doublings, inversions and octave offsets. All 15,120 independent **full-tier string encodings** (3,024 chords × 5 systems) passed full-record reconstruction tests in Python.

### Full authored-information comparison: all isolated chords

| Defined encoding | Total characters |
|---|---:|
| Point-letter coordinates | 108,864 |
| Numerical relative coordinates | 108,864 |
| Fixed-collection Roman-degree adapter | 113,856 |
| Annotated conventional symbols / documented fallback | 138,424 |
| Annotated absolute MIDI-note list | 163,832 |

This comparison is for **these defined encoders** with exactly the same complete semantic contract. It does not prove that Musical Coordinates universally minimizes character counts. In particular, an equally optimized numeric relative alphabet ties the point letters exactly, and the conventional adapter is not claimed to be the shortest imaginable chord grammar.

### Shared-context passage comparison

The report also tests **84 six-chord passages** (12 collection rotations × 7 modal-home positions) across five controls = **420 independently verified passage encodings**. Each encoded passage has **exactly one** `collection:home;` declaration, not a declaration per chord.

| Defined encoding | Total passage characters |
|---|---:|
| Point-letter coordinates | 14,469 |
| Numerical relative coordinates | 14,469 |
| Fixed-collection Roman-degree adapter | 15,309 |
| Annotated conventional symbols / documented fallback | 18,557 |
| Annotated absolute MIDI-note list | 22,533 |

These are artificial matched-information passage tests, not corpus-weighted estimates of real-world performance. No conclusions about actual reading speed or musical understanding follow from a character count.

## The Lean formal boundary

`MusicalCoordinates/FullInformationEquivalence.lean` provides a typed `FullChord` whose frame, omission indexes, and indexed emitted voices remain separate. It proves (as Lean candidates awaiting Actions):

1. Changing construction metadata without changing voices preserves their pitch-class and registered-MIDI projections.
2. The emitted voices can be identical even when the full author-declared construction tags differ.
3. One octave can change MIDI register while preserving pitch class.
4. Reversible *typed annotated envelopes* preserve all fields including omission slots and indexed emitted voices.

These are statements about **abstract typed records**. They do not claim that Lean has verified the new Python string parsers or verified the semantic correctness of conventional chord labels. Those are finite independently decoded Python tests. We deliberately do not interpret the unresolved original spreadsheet `034` symbols.

## Recommended next gate

After GitHub Lean/Python compilation, test **real annotated musical excerpts** with explicit collection changes and human-authored construction reasons. Compare additional authentic conventional notations, allow equivalent sharing/defaults on all sides, and distinguish the recorded author's intent from an analyst's proposed interpretation. That will be more informative than expanding a synthetic benchmark indefinitely.
