# Musical Coordinates v1.01 — Master Curriculum Architecture

Research supplement to v1.00 (baseline `a349a93`, all three workflows green in the author's screenshot). The original v1.00 release metadata and fingerprints remain frozen; this supplement has its own version in the curriculum data. No new Lean declarations or human learning results.

## Contents
- `docs/research/v101/`: interactive curriculum explorer, canonical JSON, methodology and model.
- `benchmark/master_curriculum_v1_01.py`: independent Python schedule implementation.
- `results/master_curriculum_v1_01.json`: reproducible nine scenarios (three orders by three cost settings), each with 50 steps and 12 milestones; transitive descendant counts.
- Python, Node and browser tests discovered by existing CI.

The curriculum includes 50 candidate competencies, 95 directed prerequisite links, nine knowledge tracks and twelve milestones. It is a draft, not a complete age-specific course or a proof of optimal order. Early singing, rhythm and physical practice are parallel to pitch theory, not delayed until the whole map is learned. The exact palette and diatonic/pentatonic names remain in the existing workspace. The house is a metaphor; the planet explains frames; the line, rings and lattice carry the mathematics.

## Equal hypothetical cost illustration

| Policy | Total | First echo | Steady phrase | Mathematical map | Mean milestone readiness |
|---|---:|---:|---:|---:|---:|
| Task-first | 50 | 5 | 8 | 45 | 35.42 |
| Integrated | 50 | 16 | 26 | 12 | 31.67 |
| Foundation-first | 50 | 16 | 26 | 12 | 31.42 |

All policies share the same graph and costs. They are priority heuristics, not an empirical comparison of traditional and coordinate teaching. Earlier map availability is offset by later early performance milestones. Objective selection and prerequisite assumptions matter. The next optimization study should explore interleaving, alternative prerequisite pathways, Pareto tradeoffs and review intervals; a simple weighted mean is not the sole educational objective.

## Reproduce
```sh
python benchmark/master_curriculum_v1_01.py
python -m unittest discover -s tests -p 'test_master_curriculum_v1_01.py' -v
node --test integration/model/master-curriculum.test.js
```
For the browser test, serve `docs` at port 8765, install Playwright and Chromium, then run `python -m unittest discover -s integration/browser -p 'test_master_curriculum.py' -v`. Existing GitHub workflows run the new tests automatically.
