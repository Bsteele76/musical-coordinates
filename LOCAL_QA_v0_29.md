# Local research v0.29 verification

## Code / benchmark

- Python implementation: `benchmark/dual_transformations_v0_29.py`.
- New unit tests: 75 passed, 0 failures.
- Historical regression suite assembled from the previously saved tests and results for v0.16–v0.28, plus new v0.29 tests: **429 passed, 1 intentionally skipped, 0 failures** (430 total tests).
- Synthetic benchmark: **864 verified passage encodings**. For two operations × twelve clocks × three lengths (1, 4, 16) × three task tiers (C/V/S) × four systems.
- Additional modal-home coverage: **2,016** checks (two operations × twelve clocks × seven homes × three tiers × four encodings), all passed.
- Exhaustive passive-reframing check: 1,728 old/new clock and original-pitch combinations (12³), all passed.
- Explicit 12-frame list: `results/dual_transformations_frames_v0_29.csv`.
- `fixed_stars` maintains sounding E–G–B under every collection; regular triad shorthand exists in frames 4/C, 6/D and 11/G. Other nine use a marked chromatic origin/offset construction.
- `fixed_construction` maintains the exact `p2` instruction for all twelve collections and moves the stars accordingly.

## Limitations

- Lean theorem source is **uncompiled locally**; do not claim a kernel pass until GitHub Actions reports one.
- `~37`, `@r~37`, and the benchmark punctuation are newly defined in this research, not translations of the historical `034` code.
- Context is charged once per passage, even for absolute chord names, conventional-inspired Roman symbols, and numeric controls.
- The task compares two deliberately chosen minor-triad demonstrations, not representative music, global compression optima, or learner data.
- Root spelling is pitch-class oriented (fixed sharps) and does not retain alternative enharmonic choices, octave, voicing, tempo, or duration.
- Chosen measurement viewpoint is metadata; sound alone does not prove composer's intention.

## Reproduce locally

```bash
python benchmark/dual_transformations_v0_29.py
python -m unittest discover -s tests -v
```

The benchmark regenerates its three result files. Both scripts work from the repository root. Files are compatible with the established repo's Python `unittest` discovery workflow.
