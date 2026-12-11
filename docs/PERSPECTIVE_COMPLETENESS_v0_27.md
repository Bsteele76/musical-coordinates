# Musical Coordinates — Research v0.27
## Perspective completeness, preservation, and a proof audit

**Status:** Python finite conformance suite passed locally. Lean statements are **candidates until GitHub Actions compiles them**. The implementation is appended to the previously green v0.26 build graph; it does not edit the application or website.

### Problem statement, in the user's terms

The musical landscape is asymmetric and fixed. Once the collection frame and a starting address are known, continental displacements determine exact semitone outcomes from the map. The measurement viewpoint must be explicitly selectable. Sounding pitches and the chosen construction viewpoint are distinct data. No Ionian or Aeolian *measurement origin* is mathematically mandatory.

#### A. Six independent coordinates/choices to keep separate

1. **Star pitch class**: absolute member of Z/12Z (C=0,...,B=11).
2. **Collection rotation**: one of 12 reference frames, numbered 1=A, 2=A#, ..., 4=C, ..., 12=G#.
3. **Location in chosen collection**: one of 12 addresses including seven continents and five oceans.
4. **Chosen measurement origin**: any of the 12 addresses, not necessarily the perceived tonic or chord root.
5. **Measurement operation**: seven-continent steps, exact chromatic displacement, or explicitly named alternate five-ocean steps.
6. **Modal home and register**: modal home remains independent; exact octave/register and authored interpretation remain separate from pitch class.

Selecting a *collection* and choosing a *measurement origin* are different operations. Transposing music is not changing coordinate frame.

#### B. Permanent point data

| Point (1-based) | Greek mode | Confirmed original letter | C-collection semitones |
|---|---|---|---:|
| 1 Do | Ionian | `i` | 0 |
| 2 Re | Dorian | `d` | 2 |
| 3 Mi | Phrygian | `p` | 4 |
| 4 Fa | Lydian | `y` | 5 |
| 5 Sol | Mixolydian | `x` | 7 |
| 6 La | Aeolian | `a` | 9 |
| 7 Ti | Locrian | `n` | 11 |

These letters are **user-confirmed**. A mode letter identifies a permanent point; it does not mean that the point is necessarily the perceived home. There is no confirmed `v` mode identifier. Previous `v034` strings are preserved as historically recorded lexical text, but **must not be promoted** to defined chord constructions or described as a user-ratified `v` symbol.

Ocean positions (relative semitones): De=1, Ri=3, Fo=6, Sa=8, Li=10. Together the seven continents and five oceans are exactly the twelve distinct pitch classes.

#### C. Main theorems (Lean candidates)

Write `P` for a pitch class, `K` for the collection origin, and calculations modulo 12:

**Perspective completeness** — `address_K(P) = P-K`; `sound_K(a)=K+a`:

```
sound_K(address_K(P)) = P
address_K(sound_K(a)) = a
```

This holds for *every* `K` and *every* `P` or `a`, including the five oceans. It extends pointwise to an arbitrary pitch-class list (sequence).

**Passive reframe soundness** — for any two collection origins `K` and `L`:

```
reframe(K,L,a) := address_L(sound_K(a))
sound_L(reframe(K,L,a)) = sound_K(a)
reframe(L,K,reframe(K,L,a)) = a
```

Both pitch class and exact chromatic interval remain unchanged. This is a coordinate transformation, not a musical transposition.

**Active transposition** — leave relative address `a` unchanged while advancing the collection by `t`:

```
sound_(K+t)(a) = sound_K(a) + t
```

**Known-origin continental construction** — permanent offsets `[0,2,4,5,7,9,11]`. From starting continent `r` and integer continental step count `d`, the fixed map picks the destination. For finite nonnegative steps Lean proves:

```
sound_K(advanceContinent(r,d)) = sound_K(r) + continentInterval(r,d)
```

The theorem uses the actual seven-point mapping. The Python implementation also checks signed steps over positive and negative octaves; full Lean signed-register extension is a follow-up, not falsely claimed as proved in this version.

**One octave** — seven positive continental steps return to the same pitch class and raise the positive registered lift by 12 semitones.

**Lo/Sho construction lengths** — enumerating all 7 starting points for each `d=1..6` produces:

| Continental steps | Sho (semitones) | Lo (semitones) |
|---:|---:|---:|
| 1 | 1 | 2 |
| 2 | 3 | 4 |
| 3 | 5 | 6 |
| 4 | 6 | 7 |
| 5 | 8 | 9 |
| 6 | 10 | 11 |

Six semitones is both Lo 3 and Sho 4, and pitch alone does not decide the author's intended seven-point path. Lo/Sho is not asserted to be objectively easier or universally shorter than standard interval nomenclature.

**Ocean measurement origin** — the five ocean locations are legitimate starting addresses. Define `step 0 = ocean`, `step +1 = next encountered continent` (always 1 semitone upward), `step +2 = next continent after that`. This is *not* an eight-point solfa cycle, and seven continent steps from an ocean do **not** return to that ocean. The Python cross-check also supports signed negative steps; Lean currently proves nonnegative ocean counting and the first-step result.

**Construction provenance** — two distinct, declared continent-step constructions may decode to identical sounding pitch classes:

```
C collection, Do viewpoint: steps (0,2,4) → Do–Mi–Sol → C–E–G
C collection, Mi viewpoint: steps (5,0,2) → Do–Mi–Sol → C–E–G
```

Typed `AnnotatedSound` retains the supplied viewpoint and steps. **Pitches alone cannot reconstruct which construction was chosen.** This is a test of information-preserving representation, not a conclusion about the author's psychological intention.

#### D. Exact statement of the comparison with existing systems

The claims above show **this defined representation** is perspective-complete. They do **not** establish that conventional music theory is incapable of relative coordinates. Conventional interval vectors, modes, Roman/numeral methods, set classes, pitch-class arithmetic and transposition software may express overlapping information.

A meaningful comparison must fix a task and evaluate *equal-required-information* encodings:

- Task P: sound the pitch classes.
- Task C: sound pitches **and preserve a declared collection and measurement origin**.
- Task I: sound pitches, preserve all signed construction instructions, the source perspective, alterations and register if required.

A pitch-only chord label can be fully adequate for Task P and inadequate for Task I without annotations. A conventional method *with* the necessary annotations may be equally adequate. Character and operational costs must be measured for both before claiming efficiency.

#### E. Evidentiary boundary and history correction

The previous v0.23–v0.26 work proved properties of the **definitions those versions actually chose**, including text/record round-trips and five narrowly documented semantic examples. It did not prove the intended musical meaning of `034`, `/`, `#`, or `y034`; no such claim follows from a green CI status. This v0.27 version supplies the missing fundamental reference-frame and interval mathematics. It **does not silently reinterpret** earlier undefined codes.

Older source data may mention `v034`: preserve the literal record for audit, but do not infer a `v` mode or treat that source example as confirmed user notation. The user expressly ratified `i d p y x a n` and questioned `v`.

#### F. What v0.27 deliberately does NOT prove

- That the traditional major/minor theory is mathematically invalid or cannot use relative coordinates.
- That musical context **requires** a particular point as a listener-perceived tonic.
- The complete original construction grammar (`034`, slash, sharp, borrowing semantics).
- User learning speed, musical intuitiveness, musical intention, or general efficiency superiority.
- Exact signed-register **Lean** theorems for all negative continental steps; Python finite cases are cross-checks.
- MusicXML/MIDI transcription correctness or full registered-event semantics of a score.

#### G. Verification procedure

Copy the ZIP to the repository root preserving folders. Commit and push. GitHub Actions must compile `MusicalCoordinates/PerspectiveCompleteness.lean` as part of its Lean/Python job. Only after that compilation completes successfully should the new theorems be called Lean-verified. The local environment lacks a Lean executable; existing CI green for v0.26 does not verify new v0.27 code.
