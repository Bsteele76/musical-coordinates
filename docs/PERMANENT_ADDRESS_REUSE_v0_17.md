# Musical Coordinates v0.17 — Permanent-Address Knowledge Reuse

**Status:** Python finite tests passed locally. New Lean module is a proof candidate **until the GitHub Lean job compiles it**. This adds a new research branch to the previously verified v0.16; it does **not** replace the registered-event or voice-relative experiments proposed there.

## 1. Research question

Does giving the seven parent-collection points **stable addresses** and tracking the modal home **separately** avoid repeated label conversions, table duplication, or two-template alterations in specified workflows, compared with approaches built around tonic-relative degrees?

This asks about **representational operations** in particular implemented architectures, not whether someone can recognize a mode faster by ear or whether conventional theory is unable to express all seven modes.

The author's coordinate convention is retained: the twelve collection orientations are numbered `1=A`, `2=A♯`, `3=B`, `4=C`, …, `12=G♯`; within one collection permanent points `1=Do/Ionian`, `2=Re/Dorian`, `3=Mi/Phrygian`, `4=Fa/Lydian`, `5=Sol/Mixolydian`, `6=La/Aeolian`, `7=Ti/Locrian`. The Python and Lean code uses **zero-based 0..6 internally**; its `0` relative distance denotes *home*, corresponding to conventional ordinal degree 1. An absolute collection orientation is a **separate field**, not derivable from tonic-relative interval evidence alone.

## 2. Two research tasks, not one

### A. Discovering location from measurements

With a provisional tonic known, the test accepts observations `(functional diatonic degree from tonic, semitone distance)`. It filters the seven diatonic modal signatures. This is **not raw audio transcription**; knowing which heard event is the functional third or fifth is an explicit assumption.

The derived candidate groups are:

| Observation | Compatible modal centers |
|---|---|
| Long two-step / four-semitone third | Ionian, Lydian, Mixolydian (3) |
| Short two-step / three-semitone third | Dorian, Phrygian, Aeolian, **Locrian** (4) |
| Short third and seven-semitone perfect fifth | Dorian, Phrygian, Aeolian (3) |
| Short third and six-semitone diminished fifth | Locrian (1) |

Full seven-degree signatures distinguish all seven modes in this idealized major-parent model; incomplete observations may produce multiple candidates or none. Pitch sets, tonic salience, voice dynamics, chromaticism and audio uncertainty remain separate empirical problems. A relative signature does not reveal **which of the twelve transposed parent collections** is sounding without an absolute-pitch anchor.

### B. Retaining and reusing location after orientation

Let `p` be a permanent parent-point index, `m` the selected modal-center index, and `d` a zero-based tonic-relative degree:

```
d = (p - m) mod 7
p = (m + d) mod 7
```

This separates permanent location `p`, home marker `m`, and distance `d`. Given only `d`, one cannot identify `p` without `m`: for instance `d=0` can mean any of seven permanent points, depending on the selected home. The system is **not creating extra physical notes**; it tracks a stable reference to diatonic construction knowledge.

Example with collection `4=C`, home `5=Sol/G`, i.e. `4:5` (G Mixolydian): B is permanent `7=Ti` and conventional degree 3 of G; its regular diatonic triad is B–D–F, diminished. Moving home from Sol to Do leaves that parent-point B triad unchanged. Changing the *collection* itself would of course alter its parent-relative properties.

## 3. Equal-information lookup interface

All competitors implement exactly the same function, returning `(permanent_point, regular_diatonic_triad_quality)` for the same mode and a caller-supplied identifier. Two **distinct** input interfaces are tested:

1. **Point-addressed:** the caller supplies stable permanent point `p` and mode `m`.
2. **Degree-addressed:** the caller supplies degree `d` and mode `m`.

Both outputs contain the exact same point and chord quality. They do not attempt full chord voicings, inversion, timing, voice-leading, or analyst construction history; v0.16 continues to cover its own richer note-event transport model.

Four implementations:

| Architecture | What it stores / does |
|---|---|
| Permanent-address | One 7-record dictionary indexed directly by the stable point; convert degree to point when needed. |
| Materialized seven-mode table | A 7 × 7 = 49 record table indexed by `(mode, degree)`, each containing stable point and quality; convert a point to degree when needed. |
| Two-template + alterations | Ionian and Aeolian semitone-offset templates (14 entries), seven family selections, and six sparse scale-degree patch entries across the seven modes. It reconstructs the current chord from the template plus mode-specific alterations. It does **not** erase Locrian. |
| Optimized conventional shared map | A conventional system allowed to store the same single permanent underlying map internally; it can directly answer stable-point queries and therefore **tie** permanent-address lookup. |

These are *specific algorithmic alternatives*, not universal definitions of traditional pedagogy. The two-template counters below count abstract lookup/arithmetic steps, not measured instruction latency or psychological effort. Storage entry types also differ and **must not** be treated as interchangeable bytes or independent cognitive facts.

## 4. Finite controlled workload and results

There are 7 possible old modal homes, 6 distinct new homes per old home, and 7 permanent points inspected per change: `7 × 6 × 7 = 294` requests covering **42 directed mode changes**. The parent collection does not change. Root quality is always fetched from the same seven diatonic construction properties.

**If an implementation physically writes all tonic-relative labels at every mode change**, it rewrites all 294 labels (each old/new mode pair changes every degree name of each fixed parent point). A system retaining permanent labels performs 0 such rewrites. This does **not** mean an optimized tonic-relative implementation must rewrite them: it can switch a table pointer 42 times or calculate labels on demand.

Primitive operation counts in this specific program:

| Modeled operation (294 point-addressed requests) | Permanent | Seven-mode table | Two-template patch | Optimized shared conventional |
|---|---:|---:|---:|---:|
| Direct record lookups | 294 | 294 | 0 | 294 |
| Point↔degree conversions | **0** | 294 | 294 | **0** |
| Semitone-template accesses | 0 | 0 | 882 | 0 |
| Sparse patch checks | 0 | 0 | 882 | 0 |
| Third/fifth interval calculations | 0 | 0 | 588 | 0 |
| Triad quality classifications | 0 | 0 | 294 | 0 |

On **294 degree-addressed requests**, direct record lookups remain 294 for permanent, seven-map and optimized shared representations, while conversions are **294 for permanent**, **0 for seven-mode table**, **294 for the optimized shared map**. The two-template implementation still reconstructs chord quality by template, patches, and interval calculations. Thus no one architecture dominates when the input format changes.

The optimized conventional approach is explicitly permitted to choose and retain stable internal identities. **This is not a proof that the user's notation is universally superior to conventional representations.** It demonstrates that stable underlying identifiers can avoid particular redundant operations **when the tasks are already addressed by stable points**.

### The 49-versus-7 storage statement

In a naïve implementation materializing direct `(mode, degree) → point-and-quality` records, there are 49 records. A shared permanent-point quality dictionary has 7 records plus a modular conversion formula. That's `42/49 = 85.714…%` fewer **dictionary entries**, not necessarily less total memory. A well-designed conventional system can do precisely this compression too.

### The two-template shortcut

The chosen major Ionian and natural-minor Aeolian template representation uses `14` base offset entries, `6` sparse degree patches, and `7` family selectors. This is a **valid complete encoding** of the seven modal interval signatures under the assumptions. Under the deliberately un-cached chord reconstruction procedure, it performs more step categories per query than direct quality lookup. A different cached/hybrid conventional strategy can trade preprocessing and storage for fewer lookups.

## 5. Formal theorem boundaries

`MusicalCoordinates/PermanentAddressReuse.lean` establishes finite Lean propositions intended to be checked by the GitHub compiler:

- Relative-degree ↔ permanent-point round trips, provided the modal center is known.
- Degree-name changes under each distinct center change.
- A degree label alone does not uniquely determine a permanent point.
- Equal regular parent-diatonic triad-quality lookup after reframing.
- Exhaustive counts of `42` directed center transitions and `294` label differences for the explicitly materialized-label process.
- No permanent point-ID changes in the analogous process.
- Three major-third candidate modes; four minor-third modes, including Locrian; a perfect fifth reduces the latter to three.
- An optimized conventional implementation may share precisely the same permanent map and achieve identical direct lookup behavior.

`by decide` is used to machine-check statements quantified over the **finite 7-element** domain. These proofs are not proofs of cognitive ease, universal arithmetic minimality, arbitrary chromatic chord completeness, or the Python implementation's character/operation totals. No `sorry` or `axiom` is introduced.

## 6. Local verification and reproducibility

At package preparation, **17/17 v0.17 Python tests** and **16/16 v0.16 tests** passed locally. Other historical tests cannot run in the temporary package-only workspace because the earlier v0.11 dependency isn't included among the available uploaded ZIPs. Your actual GitHub repository already contains that earlier source, and its normal comprehensive workflow is the authoritative end-to-end check. **The v0.17 Lean module has not been compiled locally.**

From the repository root:

```bash
python -m unittest discover -s tests -p 'test_*.py'
python -m benchmark.modal_address_reuse_v0_17 > results/modal_address_reuse_v0_17.json
```

Results include all mode signatures, six sparse alteration entries, both request-direction workloads, and an explicit list of limitations. The prior v0.16 *Ode to Joy* four-bar event sample is used as an **unchanged-reference semantic control**, not as evidence of modal modulation in a recorded performance.

## 7. GitHub Desktop update

1. Download and **Extract All** from `Musical_Coordinates_v0_17_Permanent_Address_Reuse_GitHub_Update.zip`.
2. In GitHub Desktop, select `musical-coordinates` → **Repository → Show in Explorer**.
3. Copy the six extracted files into the existing repository **preserving folder structure**. Replace top-level `MusicalCoordinates.lean`; never modify `.git`.
4. Enter `Add permanent address reuse and modal inference proofs` in the **top Summary** field.
5. **Commit 6 files to main**, then **Push origin**.
6. Open <https://github.com/Bsteele76/musical-coordinates/actions> and check Lean and Python green. If Lean fails, inspect the first full compiler error and repair it as a separate small update, as with v0.15.

## 8. Next research, after this finite theorem branch

A combined **voice-relative plus permanent-address** experiment can now track note-by-note movements with exact v0.16 register, timing and voice identity while retaining stable labels. A fair comparator must permit optimized absolute and relative MIDI-style representations and report both task-relative operation counts and actual text or binary sizes for equivalent information. A human learning claim needs independent empirical evaluation, not Lean compilation.
