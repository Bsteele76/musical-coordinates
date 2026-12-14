# v0.80 — Selective visualization, panning and zooming

## Research position

The two corrections make invariant local coordinates and independent reference frames directly accessible (v0.77–78). v0.79 gives an exact sufficiency test for a particular readout. Here we test the distinction between a retained source, a camera and a musical transformation. The pitch landscape can be familiar like a house; a task may only need the kitchen. This is a computational model of information retention, not a psychological model of attention or memory.

## Mathematical contract

The registered grid is L(x,y)=x+5y, with right +1 and down +5 semitones. Pitch class is L mod 12. A scene stores a registered anchor a and a diatonic home index h. In local coordinates the absolute pitch is a+L. The seven continental offsets are (0,2,4,5,7,9,11); the five complementary ocean offsets are (1,3,6,8,10). A full 12-by-12 tile has 144 spatial addresses but only 12 pitch classes. Adding 12 to x or y changes register by 12 or 60 respectively; adding 12 to both changes register by 72. Neither axis is a second independent dimension of sounding pitch.

A camera is a rectangular window with an origin, positive width/height, frame (planet, stars, both), register flag and foreground highlight (land, ocean, all). Zoom here means changing the visible window extent, not graphics magnification. Foreground is a highlight, not deletion; the diatonic home marker is suppressed in ocean view. Pentatonic home and arbitrary scale patterns are not modeled here. The both/planet chart is relative-local, stars chart is absolute. Changing chart basis while keeping sounding locations fixed shifts x by a (or -a in reverse). An absolute-only camera is independent of collection and home. An active rotation changes the scene anchor, not the relative identities, and a rehome changes only the home. Both commute. A camera change does not change the scene. With fixed context, the absolute anchor cancels from local differences. Across changing frames use the actual anchor difference (v0.79).

Views are generated from the source. Restoring hidden information is not an inverse of a lossy projection. If the original source is discarded, the pitch class cannot identify registered pitch; other collisions are documented in v0.79. A pan can expose an area of a generative lattice not previously materialized without adding independent musical facts, but producing the visible cells is still work. Hidden note-event values, voice assignments, rhythm and performance attributes must be retained or acquired separately. A local crop is not assumed to contain the endpoints needed by an arbitrary task.

## Formal statements

`MusicalCoordinates/SelectiveVisualization.lean` adds 19 theorem declarations. It formalizes generic retained-source camera changes and restoration, pan inverse/composition and translated membership, same-origin nested window inclusion, scene transformations, locality, chart alignment, pitch-class projection and periodicity, sufficiency of relative endpoints for same-frame registered distance and non-recoverability of register from pitch class. Several statements restate earlier geometry in camera notation, not independent discoveries. The generic sufficiency statement uses v0.79. Lean must compile in CI; no local Lean executable.

## Reproducible finite camera audit

`python -m benchmark.selective_visualization_v0_80` from the repository root writes the JSON in `results/`. The production encoder uses x+5y. The independently implemented reference uses repeated signed unit walking and a diatonic step sequence. The domain contains 12 anchors (0..11), seven homes, seven windows (equator, fourths column, complete tile, small negative/cross-boundary windows and a multi-octave span), three frames, two registration states and three foreground choices. 10,584 views; 331,128 cell outputs compared exactly. Each case is also panned, narrowed, toggled and restored. Results count overlapping checks, not independent experiments.

| Check | Count |
|---|---:|
| Camera round trips | 10,584 |
| Same-origin crop cell comparisons | 98,280 |
| Pan overlap cell comparisons | 278,208 |
| Register-to-class projection cells | 165,564 |
| Relative/both to fixed-star chart alignment cells | 110,376 |
| Active +2 anchor rotation cells | 110,376 |
| Home change cells (pitch and foreground unchanged) | 110,376 |
| Star-only invariance cells | 110,376 |

## Task-specific view audit

The 12 original v0.79 primary task domains (29,673 states total) are replayed. The selected view is the inclusion-minimal primitive field subset stored in the v0.79 results, and a decoder reads only these fields. Exact answers match the earlier full-state task contracts. 31 explicit field-removal collision witnesses are replayed. This is a test of semantic field selection, separate from rectangle/cell rendering; it does NOT prove that an arbitrary spatial crop is sufficient for each task. It does not claim minimum screen area, bit count or total processing time.

Across these equally counted finite domain rows, the full primitive fields occur 129,150 times and the selected view fields 89,922 times. 39,228 occurrences (30.37398%) can be suppressed for these particular readouts. These are unweighted field occurrences, not independent bits, human workload, elapsed time or a universal efficiency percentage. The states have differing domain sizes; do not treat them as a representative frequency distribution of musical activity. Alternative encodings (including direct stored answers and derived differences) may be smaller, as v0.79 demonstrates. A conventional shared-data architecture can use exactly the same camera and achieve exactly the same results; that is a matched semantic control, not a nomenclature-exclusive benefit.

## Next research steps

v0.81: define paired and longer task sequences on shared semantic states, separate genuine new information, derivation, retained fields, view changes and required outputs. v0.82: compare reconciliation, cached lookup, and retained geometry with matched optimizations and explicit cost accounting. Include cases where specialized cache wins. v0.83: evaluate spatial organization and retrieval-cue evidence, separating it from new empirical testing. The camera model makes no claim that real human memory restores all hidden knowledge perfectly or that mental navigation is always cheaper.
