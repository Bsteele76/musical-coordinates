# Unified analogies and educational visualization — v0.97

Baseline: v0.96, commit `4c6ee1f` as shown by the author's successful workflow screenshot. This is a teaching supplement, not a new mathematical theory or validated curriculum.

## Representation contract

| View | Purpose | Preserved distinction |
|---|---|---|
| House | Familiarity and cumulative knowledge | No literal assignment of pitch to rooms; not a mnemonic palace. |
| Planet and stars | Independent frames | Seven foreground continents and five oceans; twelve fixed absolute stars; alignment changes inner ring, home changes marker; hide stars after orientation. |
| Registered line | Signed displacement | p + 12b, adjacent gap one semitone. |
| Equator | Cyclic class | p modulo 12; clockwise +1. |
| Fourth/fifth cycle | Second axis | Same twelve classes ordered by +5; reverse −5, equivalent to +7 modulo 12. |
| Lattice | Actual generative mathematical geography | p = x + 5y, registered offset p + 12b; duplicate classes/cells distinguished. |
| Instrument | Physical projection | MIDI 60 + a + p + 12b, exact registered matches. |

The formal object is the weighted lattice and its projections, not an imagined house or literal planet. The 12 × 12 tile contains 144 cells, twelve pitch classes; wrapping both axes yields a torus, not a sphere. The house explains expected familiarity, not measured cognitive benefits.

## Curriculum order

Introduce the house briefly as motivation, then teach permanent landmarks through sound and movement. Teach the line and equator, then the fourth/fifth axis and lattice. Introduce planet/star alignment when needed. Explore actual musical tasks and physical instruments using the same state. The planet is a preview of the architecture, not a requirement to teach the entire system on day one. The teacher can return to the house to explain retention and overlap.

## Implementation

Optional panel inside v0.95 workspace, `#visual-views`. It uses existing state, update functions, curriculum pitch definitions, original journey identity palette and instrument model. A view selection only changes the panel's presentation; it does not change musical state. Class selection chooses the occurrence in the same local 12-semitone band, not necessarily nearest. Signed movement changes the registered selection by the specified increment. The octave dial adds 12b; actual absolute realization additionally depends on a. Home is independent of chord root. All view controls use named native buttons; decorative SVG has descriptive labels. Existing absolute-overlay toggle also controls the star ring. Opening another page or refreshing still loses session state. The instrument panel previews guitar; Open Play exposes both actual instrument projections. No new audio implementation. No global legacy shape/color migration.

## Example

4:6, p=4, b=0: Mi, foreground 3, class 4, signed displacement −5 from La in that band, ascending cyclic distance 7, E4/MIDI 64. Change to collection 6: F♯4, same Mi. Change home to Do: both distances +4. Move +12: same pitch class, a different registered pitch. All seven views share these underlying coordinates, but the house is conceptual only.

## Verification scope

420 contexts × 12 planet landmarks; 241 signed positions × 12 class selections (including rejected bounds); 241 × 6 movement cases (including rejected bounds); 241 × 5 registered-line windows; both twelve-point rings. Browser tests check retained state, star visibility and controls, focus, mobile width, and exact signed movement. These checks concern software and math, not teaching outcomes. Independent review and full accessibility evaluation remain pending.
