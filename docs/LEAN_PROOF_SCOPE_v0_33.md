# v0.33 — Lean proof audit and limits

- Verified predecessor: v0.32 GitHub `405cf1c` passed Lean/Python, Chromium and Pages.
- New target: `MusicalCoordinates.FullInformationEquivalence` in Lean v4.36.0 (Mathlib imports consistent with the repository).
- This package carries only **one new Lean module** and appends one import to the existing root `MusicalCoordinates.lean`. All other formal files remain unchanged.
- `Voice`: source tone index plus registered MIDI note; `FullChord`: verified-v0.32 `ExtendedFrame`, deliberately omitted source-tone indexes, ordered emitted voice list.
- `pitchClasses` and `registeredNotes` are lossy projections. `withConstruction` changes provenance without silently changing the performed voices; two unequal provenance records can have identical voices.
- `CoordinateEnvelope` and `AnnotatedAbsoluteEnvelope` are *typed* wrappers that carry the **same full record**; the round-trip theorem certifies these wrappers, **not** the Python encoders or standard notation systems.
- Finite Python tests check validation, full source+voice round trips, malformed representations, whole passages and explicit counterexamples; the source-tone-to-MIDI conformity invariant is **not** a Lean theorem in this version.
- Do not state `Lean verified` until the GitHub Actions formal-module workflow passes. Python passing alone cannot establish that.
- Do not claim conventional names alone encode exact omission/doubling, unique author intent, register, time, dynamics, or guitar fingering. Metadata is needed for those requirements in any system.
- The Roman control fixes its degrees to the **collection**, not to an independently changing tonal home; it must not be presented as traditional home-relative functional Roman analysis.
- The v0.33 full-tier character benchmark is not a proof of optimal coding or of cognitive efficiency. The point and numeric controls tie by construction.
