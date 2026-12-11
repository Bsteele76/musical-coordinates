# Research v0.22 — Stable addresses, relative chromatic labels, and workload parity

**Status:** local Python model checks passed; new Lean theorems are **proof candidates until GitHub Actions compiles them**. This is a research update, not a new application release. The existing publicly released **application v1.0.0** is untouched.

## 1. Question

The author hypothesizes that fixed point names (Do through Ti, with named oceans) plus an independently movable modal center reduce the need to relabel musical geography. That is testable only after specifying what *an implementation is required to compute* and giving traditional or tonic-relative implementations equally efficient backing structures. We compare **well-defined primitive operations**, not learning speed, all possible encodings, note spelling, or musician cognitive burden.

## 2. Frames and twelve locations

- Collection clock: 1=A, 2=A#, 3=B, 4=C, 5=C#, 6=D, 7=D#, 8=E, 9=F, 10=F#, 11=G, 12=G#.
- Modal home (1–7): Ionian/Do, Dorian/Re, Phrygian/Mi, Lydian/Fa, Mixolydian/Sol, Aeolian/La, Locrian/Ti.
- Offsets in semitones within parent collection: `0 1 2 3 4 5 6 7 8 9 10 11`.
- Named fixed locations: `Do De Re Ri Mi Fa Fo Sol Sa La Li Ti`.
- Seven continent offsets: `0,2,4,5,7,9,11`; five ocean offsets: `1,3,6,8,10`.

For a collection origin `c` (0–11 as an absolute pitch class), home `h` (0–6), and a permanent 12-place address `a`:

```
parent pitch class   = (c + a) mod 12
home semitone offset = [0,2,4,5,7,9,11][h]
home-relative offset = (a - home_offset[h]) mod 12
recovered address    = (relative + home_offset[h]) mod 12
```

The relative **chromatic offset** is not a written diatonic degree, Roman numeral, enharmonic spelling, or full chord construction instruction. The fixed points and five ocean names encode local chromatic **locations**. The seven-point diatonic triad lookup is defined only for continent locations. All five oceans return `None` in that lookup; using a conventional chord name there would require additional context.

Changing **only the modal home** does not change `a` or sounding pitch. Changing the **collection** while keeping absolute pitch fixed *does* generally change `a`, and is a different operation from transposing the music.

## 3. What Lean proves (subject to GitHub compile)

The new module `MusicalCoordinates/AddressWorkloads.lean` defines a `Fin 12` address and a `Fin 7` modal home and states:

1. Recovering the fixed address from its home-relative label and the home succeeds for all `7 × 12` combinations; reversing the operation also succeeds.
2. Reframing relative labels through an intermediate home agrees with reframing directly; changing to another home and back is reversible.
3. The same collection-origin pitch class is recovered after re-expressing an address in any modal-home frame.
4. A stable continent triad-quality lookup can be exposed through a relative API with exactly the same result. The ocean entries remain undefined, rather than fabricated.
5. Under a deliberately **eager 12-slot materialization procedure**, every distinct modal home change requires twelve rewritten relative labels. The 42 ordered distinct home changes therefore imply **504 label writes**.
6. An optimized conventional implementation may use **the very same shared stable parent map**, so it ties the permanent-address implementation for a direct invariant-quality query.

The module does **not** prove source-score correctness, note transcription, register-specific MIDI preservation, human performance, communication efficiency or runtime superiority. Other pre-existing repository modules cover more registered-event properties.

## 4. A fairer operation-cost comparison

We compare three concrete algorithms, with equal access to the same frame metadata and fixed point table:

| Implemented task | Permanent-address native | Home-relative native | Optimized shared backing map |
|---|---|---|---|
| Display permanent address only | 0 modular conversions | 1 conversion | 0 when stable address is retained |
| Display home-relative offset only | 1 conversion | 0 conversions | 1 when parent address is retained |
| Display both kinds of labels | 1 conversion | 1 conversion | 1 conversion |
| Lookup parent-point triad quality (on a continent) | 1 shared map lookup | 1 shared map lookup after address reconstruction, unless shared address retained | 1 shared map lookup |

These counts are **interface-dependent**; they do not measure the cost of initial parsing, memory access, extracting the point from raw MIDI, or rendering an interface. No implementer is forced to use a naive degree table. The display's preferred representation predicts which label is cheaper to show; that is a conditional benefit rather than a universally better notation.

A fourth **eager relative-label table** precomputes all twelve `(address - home)` values on each new modal home. This replaces repeated modular conversions with table reads at the expense of twelve precomputations and writes per frame load. Such an implementation can use fewer modular conversions than an on-demand strategy if many degree lookups occur within one frame, though it still pays for memory writes and table reads. These counts **do not imply lower execution time**.

### Controlled 42-transition workload

A synthetic test makes each of the 42 ordered pairs of distinct homes into an independent transition, followed by `k` chromatic-offset queries. The initial old-home setup is excluded for all implementations.

| Queries per changed home | Total queries / lazy modular conversions | Eager modular precomputations | Eager table writes |
|---:|---:|---:|---:|
| 1 | 42 | 504 | 504 |
| 4 | 168 | 504 | 504 |
| 12 | 504 | 504 | 504 |
| 24 | 1,008 | 504 | 504 |

The precomputation crossover for this **one primitive** occurs at 12 queries per changed home. That is not a runtime crossover, since the algorithms have different table-read and memory-write costs.

## 5. Score-informed queries, not new score evidence

The script reuses **exactly the same three modeled fixtures** from v0.21: Bach chorale BWV 269 (223 events, four voices), BWV 510 excerpt (15 events, two voices), and BWV 347 excerpt (16 events, four voices). All three were manually normalized and are **not independently note-for-note audited**. The 254 events contain **one chromatic ocean note** under their stated parent collections.

For original source fixtures, each work declares one constant modal home. There are 254 label queries across three separate score traces, so the eager algorithm needs **3 × 12 = 36 initial precomputations/writes**; the lazy algorithm would perform **254** modular conversions for home-relative labels. This compares counts of different primitive costs, not total speed.

For **researcher-invented modal-home stress patterns** on the same 254 event records (not historical compositions), there are **66 home changes across the three work traces**, 69 frame loads including first frames, and therefore **828 eager slot writes/precomputations**, versus **254 on-demand modular conversions**. The ten original registered-event fields remain unchanged except for the analytically imposed modal-home values.

An optimized conventional implementation using the shared stable mapping produces identical semantic outputs for all 254 events. Transposing both pitch and collection together by tested shifts retains the same within-collection locations and chord-quality information, provided the MIDI range remains valid. Reframing changes the relative offset but not absolute pitch or the parent-local address.

## 6. Local tests and limitations

Run from the repository root:

```
python -m unittest tests/test_frame_workloads_v0_22.py -v
python -m benchmark.frame_workloads_v0_22
```

Expected JSON is committed as `results/frame_workloads_v0_22.json`; tests regenerate and compare it exactly. With the historical locally available v0.16–v0.21 Python modules, **112 tests passed, 1 skipped**. That is a local subset and not a claim to have tested every file in the full GitHub repository; GitHub Actions should run its full suite.

Limitations: counts are chosen model operations, not wall-clock speed, storage byte count, full Roman-numeral systems, MusicXML transcription, audio, educational outcome, or all music genres. The cross-method semantic equivalence assumes the same declared collection and home. Real tonal inference, accidentals, functional ambiguity, enharmonic spelling, octave placement and full chord-construction grammar require further work.

**Conclusion:** fixed labels demonstrably avoid eager home-change relabeling; they do **not** establish a unique advantage against optimized shared-map relative systems. Different display workloads favor different native labels. This gives v0.23 a concrete basis for investigating **full typed chord grammar, real score audit, and controlled human tasks** without assuming an answer beforehand.
