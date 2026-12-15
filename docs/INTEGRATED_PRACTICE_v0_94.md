# v0.94 — Integrated practice and geographical fluency

Baseline v0.93 `e8b0a52` (author-reported successful Actions). Additive practice companion to v0.92 and v0.93. No changes to the mathematical modules, learning laboratory, assessment bank, pilot or publication evidence.

## Design

Six activities: landmark recognition, signed registered movement, seven-modal-pattern recognition, collection rotation, diatonic triad construction and free exploration. See `research/v094/guide.html` for the progression. The map uses the existing curriculum and studio cores: `p=x+5y`, `r=p mod 12`, MIDI `60+a+p+12b`, collection clock `1+(a+3) mod 12`, and permanent foreground IDs distinct from chromatic coordinates. Stars are optional. The map is a reference during practice, with registered answer positions marked only after feedback. The mode-pattern quiz uses a common reference pitch; it is not a blind test of a song's tonal center. Same-collection mode demonstrations and a fixed Mi–Sol–Mi melody over selectable home are also available. The actual sounding collection of parallel patterns is reported; the map continues to depict the chosen collection. No claim about cognitive superiority or educational outcomes.

Free phrases use up to eight registered relative coordinates, with optional drone, playback, undo and clear. The 36-key piano strip is chromatically ordered and the 78-position guitar projection uses existing standard tuning; for spatially accurate piano geometry use v0.93. Alignment or band changes preserve the relative phrase and shift its realization. Home selection changes the drone, not the phrase. All sound is synthesized locally from equal-tempered frequencies, optional, limited to MIDI 24–108 and 4.1 seconds per example, stopped on request or page hide. Extreme registered positions may require changing band or using a silent exercise; no automatic octave shift that could misrepresent a requested registered example. No microphone, singing evaluation, automatic accompaniment or performance assessment.

## Assessment boundaries

Deterministic question generation per seed and index, randomized multiple-choice order, seven-item modal blocks, optional all-twelve landmark pool. Scores in memory count answered questions once, by task and listening/silent category (rotation/harmony symbolic). Replay and reference assistance allowed; no timing or mastery claims. No participant records exported, stored or uploaded. No recruitment. The exercises are not an independently validated instrument; use existing experimental pages for protocol design, subject to review.

## Verification

New model tests exercise generated answers, modal patterns, signed intervals, rotation invariance, exact registered triads, phrase and projection behavior, and bounded audio events. Browser integration tests exercise settings, answers, session score isolation, map visibility and free phrases, audio controls and responsive layout. No new Lean declarations. Local verification scope and limitations in `LOCAL_QA_v0_94.md`.
