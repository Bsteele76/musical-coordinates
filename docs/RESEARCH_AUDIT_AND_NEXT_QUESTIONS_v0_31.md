# Research audit after v0.31

## Corrections, not retroactive victories

1. v0.28 and v0.30 character tables remain valid only for their **actual experimental encodings**; they are NOT an adequate general efficiency comparison of Musical Coordinates when its point-only default shorthand is omitted.
2. Modal-home-relative Roman labels are ONE conventional competitor. The fixed-collection Roman control and the numeric fixed-point control deliberately implement the same stable-address idea. In the latter, the compact system ties Musical Coordinates exactly in character cost.
3. The regular-triad default has been granted equally to every notation. This benchmark covers seven diatonic root-position triads, including diminished Ti. It doesn't cover chromatic chords or inversions; outside-collection chord roots require separate rules and possibly longer codes.
4. `a>p` is an explicitly **new** candidate way to write a La-to-Mi modal range; the user's original term "modal distance/range chord" is preserved, but the historical `034` semantics remain unknown. Don't re-label `v` as a mode.
5. Sound-level equivalence of jump and range construction does NOT imply identical declared intent. When provenance matters, preserve which instruction was written. Lean models these as different constructors.
6. Modal tonic, collection origin, chord measurement origin, and instrument absolute star pitch are separate fields. A Roman control can also choose a fixed collection reference, so differences are about specific grammatical design choices, not impossibility of conventional relative representation.

## Suggested v0.32 after formal compilation passes

- Freeze with the user the intended **canonical modal-range notation** (e.g. spoken La–Mi, letter form `a>p`, number form `6>3`) and exact rules for octave spanning/descending direction.
- Add explicit registered note events and compare forward-jump versus endpoint forms for chords extending beyond an octave.
- Re-run the passage benchmark with chromatic/ocean notes, inversions, seventh chords and partial ambiguities under exactly matched required information.
- Keep one passage-level frame declaration shared across all systems. Evaluate readability and learning efficiency separately with actual participants rather than projecting from character counts.
