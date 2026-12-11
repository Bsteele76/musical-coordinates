# v0.32 proof scope and research gates

## Sources / dependencies

The v0.32 Lean module **imports**, and does not replace, the v0.31 `ModalRangeAndDefaults` construction. The new module stores independent chromatic alterations, octave shifts and provenance tags. The only import added to the root `MusicalCoordinates.lean` is `MusicalCoordinates.ExtendedChordConstruction`.

## Lean proof candidates (not yet compiled locally)

1. `regular_agrees_v31`: unaltered extended tone projection agrees with v0.31 regular stacked pitch classes.
2. `alteration_changes_pitch`: an explicit chromatic adjustment changes the resulting pitch class by exactly that adjustment.
3. `octave_shift_preserves_class` and `octave_shifts_preserve_all_classes`: octave shifts do not affect pitch-class projections.
4. `home_independent`: modal home does not change sounding classes when the collection and tones are fixed.
5. `transpose_all_classes` / `transpose_frame_sound`: active collection transposition moves every sounding class by the declared delta.
6. `transpose_preserves_source` / `home_change_preserves_source`: frame operations preserve author-declared construction provenance.

## Python finite checks (fully executed locally)

- Validate seventh, ninth, eleventh, thirteenth, diminished Locrian triad and altered ocean cases against independent expected outputs.
- Verify `a`, `a2`, and `a>p` remain distinguishable author instructions despite identical sounding A–C–E.
- Check exact MIDI bass/inversion and octave shifts, including transpose across B→C and C→B collection-clock boundaries.
- Check all 12 collection perspectives; where a reframe needs oceans, preserve the original construction as provenance rather than forcing a diatonic triad in the new frame.
- Reject invalid letter `v`, unsupported distances, malformed alterations, impossible inversion indexes, and mixed registered-voicing conventions.
- Perform exact round-trip tests against source, register, and ordered MIDI fields.
- 84 eight-chord passage frames (12 collections × 7 modal homes), 9 representations each (3 information tiers × 3 experimental formats), and one header per passage.

## NOT proved (do not overstate)

- Formal verified status of new v0.32 Lean module: **pending GitHub compilation**. Local environment had no Lean executable.
- Numeric or cognitive superiority over all traditional notation variants; the absolute-note-list baseline is explicitly NOT an optimized conventional chord-notation system.
- Unique or correct semantic meanings of original Excel `034`, slash combinations or supposed `v` letters.
- Enharmonic spelling, omitted or doubled chord tones, chord function, voicing preferences, exact onset/duration/velocity, seven-point perception, or real human learning outcomes.
- Full equivalence of *registered* inversions and octave-displaced compound stacked voicings; only the selected sounding pitch classes are retained through close inversion, with register intentionally recomputed.

## Recommended next gates

1. GitHub compilation of the v0.32 Lean module, correcting the **first actual error** if required without modifying semantics.
2. Freeze a clear syntax/grammar for deliberate omissions, added/doubled notes, and exact register; ensure original `034` conventions are recovered from actual original definitions before interpreting them.
3. Build a true conventional-symbol baseline including altered ninth/eleventh/thirteenth chords and Roman/relative systems, enforcing equal required information; benchmark whole passages with a single frame declaration.
4. Add real annotated examples and learner tasks to test usefulness of point-distance vs modal-range descriptions.
