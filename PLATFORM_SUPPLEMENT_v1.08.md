# v1.08 — Generative harmony and voice leading

This supplement preserves the v1.00 platform snapshot and v1.07 melodic studio. It adds a standalone harmony companion at `docs/research/v108/` and links it from the home page, research index and README.

## Design

The studio reuses the shared identity registry, curriculum coordinate functions and MIDI tracker. A bounded JavaScript port of `benchmark/canonical_chord_grammar_v0_34.py` preserves written token, directed continental distance, occurrence order and octave adjustments. One token at a time is supported; the browser imposes a 256-character input limit. The original Python and Lean modules are unchanged. Chromatic per-occurrence edits are separate from the compact grammar; a manually edited or MIDI-captured voicing does not become a new inferred token. The root is declared, not inferred. Conventional translation is a limited exact pitch-class-quality readout, not complete spelling or chord analysis.

The progression uses a shared musical context and equal-cardinality comparison. Ordered matching uses occurrence order. Minimum matching uses sorted pairs: uncrossing two assignments cannot increase the sum of absolute one-dimensional displacements. The bounded nearby search enumerates octave offsets −1, 0, +1 for each destination occurrence (up to seven), omitting coordinates outside ±256. It reports the best candidate without altering the saved progression. No musical style or counterpoint objective is implied. In the worked case, [0,4,7] to [5,9,12] costs 15 semitones; [5,9,0] with minimum pairing costs 3. The latter is a different registered voicing.

The single selected MIDI input uses the existing tracker, including sustain and channel-distinct unisons. Captures are snapshots of sounding registered occurrences, not time sequences or inferred voices. The manual studio needs no hardware. All audio processing is local; synthesized playback uses fixed chord durations and requires valid MIDI range.

## Evidence boundaries

The Python fixture independently generates 3,648 tokens (2,187 accepted, 1,461 rejected). The browser model agrees on all cases. This is finite conformance, not a proof of the entire parser. No new Lean declarations were added. The selected minimum movement comparisons are computational checks and the uncrossing argument is explanatory, not a new Lean theorem. Physical MIDI hardware, actual audio audibility, latency, human learning and accessibility certification remain untested. Historical 034 spellings, ocean-root grammar, register-qualified extended selectors, pitch bend and voice births/deaths are not implemented here.
