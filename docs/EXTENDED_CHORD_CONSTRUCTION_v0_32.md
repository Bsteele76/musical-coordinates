# Research v0.32 — Extended chords, oceans, and registered voicings

## 1. What this version changes

The established collection determines the map; it is declared once per passage section. The starting point and number of *regular +2 continental jumps* determine a point sequence. A point-only symbol implies the default **two-jump triad**. A bounded modal-range symbol specifies the same sequence by its **endpoint** instead. These are three separately retained *declared construction methods* that may have identical pitches.

Research v0.32 extends the model to:

- full, unomitted seventh / ninth / eleventh / thirteenth stacks (3/4/5/6 jumps);
- signed alterations applied to an explicitly numbered **chord tone**, not to the collection as a whole;
- a **separate** sounding pitch-class result and an **ordered exact MIDI register** result;
- close-position inversion according to a selected chord-tone index;
- arbitrary per-tone octave offsets in stacked register;
- an independent modal home, and active transposition with octave carry across clock wrap;
- passive reframing that recomputes all twelve relative addresses without pretending every view is a regular chord.

The verified v0.31 `ModalRangeAndDefaults.lean` module remains unchanged. The new module imports it.

## 2. Seven permanent mode abbreviations

| Point | Continent | Fixed abbreviation |
|---:|---|---|
| 1 | Do/Ionian | `i` |
| 2 | Re/Dorian | `d` |
| 3 | Mi/Phrygian | `p` |
| 4 | Fa/Lydian | `y` |
| 5 | Sol/Mixolydian | `x` |
| 6 | La/Aeolian | `a` |
| 7 | Ti/Locrian | `n` |

`v` is NOT a mode abbreviation. The original ambiguous `034`, `y034`, `i/y034`, and slash codes are not interpreted by this version.

## 3. Experimental syntax examples (not original historical code)

A passage header of `4:1;` means the C collection (clock 4) with Do selected as modal home 1; the home does NOT alter the chord's root or construction.

| Example | Meaning | C-collection sounding pitches |
|---|---|---|
| `4:1;a` | Default La triad, two regular jumps | A–C–E |
| `4:1;a2` | Explicit La plus two jumps | A–C–E |
| `4:1;a>p` | Modal range La through Mi | A–C–E |
| `4:1;a3` | La + three regular jumps (unomitted seventh) | A–C–E–G |
| `4:1;a4` | La + four jumps (unomitted ninth) | A–C–E–G–B |
| `4:1;a5` | La + five jumps (unomitted eleventh) | A–C–E–G–B–D |
| `4:1;a6` | La + six jumps (unomitted thirteenth) | A–C–E–G–B–D–F |
| `4:1;a2{1:+1}` | Raise chord member index 1 (Do→De) | A–C♯–E |
| `4:1;a2@4c1[0,0,0]` | First closed inversion, bass C4 | MIDI 60,64,69 |
| `4:1;a2@4s0[0,0,1]` | Stack register with last voice raised one octave | MIDI 69,72,88 |

The tone indexes are 0-based; the alteration applies to a specified selected chord tone. This rule does **not** imply all +1 alterations produce an ocean: Mi (E) +1 reaches Fa (F), another continent.

The demonstration `@4s0[0,0,1]` is an *experimental machine-readable registered-voicing suffix*: base octave 4, `s` stacked-register presentation, bass index 0, and one signed octave shift per tone. The `c` variant asks for close-position rising voices with a selected bass tone, and it cannot be mixed with custom per-tone octave shifts in this experiment. This explicit restriction prevents one field from silently overriding another.

**Important:** In an extended five-, six- or seven-tone chord, the closed voicing need not preserve the original compound-third register (e.g. an upper ninth can be octave-repositioned). The source construction is retained separately from exact MIDI notes.

## 4. Derivation from known map

For zero-based point `r ∈ {0,...,6}` and `j` regular stacking jumps, select the point indices:

```
point(k) = (r + 2 k) mod 7, for k = 0,...,j.
```

If `S = [0,2,4,5,7,9,11]` is the continental offset map, the sounding pitch class of tone `k` in collection origin `K` with signed semitone alteration `a_k` is:

```
PC(k) = (K + S[point(k)] + a_k) mod 12.
```

For exact stacked registered pitch, carry completed seven-point cycles into the octave:

```
MIDI(k) = (12*(baseOctave+1) + K)
        + S[(r+2*k) mod 7]
        + 12*floor((r+2*k)/7)
        + a_k + 12*registerShift_k.
```

The exact MIDI base octave is intentionally explicit. Unlike the pitch-class result, registered MIDI is sensitive to octave shifts and voicing. Reframing the collection while preserving absolute notes can require ocean labels and different construction instructions; the source instruction is maintained as provenance, **not reinterpreted as a stack in the new frame**.

## 5. Modal range boundaries

Since 2 is invertible modulo 7, the starting point and endpoint identify exactly one jump count among 0–6. For 7 or more regular jumps, endpoints cycle, and the endpoint alone is insufficient to recover the intended span or repeated tones. The core deliberately restricts modal-range jump counts to 0–6 until a supplementary span field is defined.

## 6. A fair reading of the benchmark

The finite cohort has 4,284 authored cases across all twelve collection rotations and all seven roots with five stack sizes, alterations, inversion choices and register shifts. It checks 38,556 encoded single-chord cases across three experimental formats and three information tiers. It also verifies 756 eight-chord passage encodings, each with exactly one shared collection/home header across all eight events.

The **letter-based coordinate grammar and equally optimized fixed numeric grammar tie**. The third control uses *absolute pitch lists*, NOT optimized conventional chord-quality symbols. Thus its longer totals cannot establish that Musical Coordinates outperforms conventional music theory. Class-only comparison is not equal *construction* information unless the baseline includes the declared source; the report therefore separates `sound`, `source`, and `registered` requirements.

The results are synthetic tests of the supplied programs. None are observed chord frequencies, human-learning studies, or the unique best encodings. Python validates the finite dataset; only a successful GitHub Lean build would certify the new general theorem statements.
