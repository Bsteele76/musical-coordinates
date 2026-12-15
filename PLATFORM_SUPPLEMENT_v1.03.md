# Musical Coordinates v1.03 — Foundational Music Course

Baseline: v1.02 commit `06bbf12` (author screenshot: Lean/Python #143, browser #82, Pages #140 passed). This supplement does not change the frozen v1.00 citation or historical mathematical results.

## Purpose and scope

Turn the proposed curriculum into a beginner-facing course and recording material. Fifteen modules introduce 43 of the 50 v1.01 competencies in a topological order of the original 95-link draft prerequisite graph. First echo is in module 1 and a steady performed phrase in module 2. Later modules progressively introduce pitch geometry, reference frames, instrument projection, harmonic structures, improvisation and conventional communication. The seven remaining competencies (extensions, voicing, voice leading, texture, modulation, composition, independent analysis) are deferred. Introductory exposure is not mastery.

The order was authored using v1.02's early-practice trade-off as guidance, not copied from a mathematically optimal schedule. The 333 suggested practice minutes are unvalidated pacing suggestions. The narration is a recording starting script, not the whole recorded course. Teachers should repeat or expand activities according to learner needs. No educational experiment is implemented here.

## Materials

- `docs/research/v103/index.html`: interactive course, progressive pitch pad, fixed-context synthesized examples, all seven and five scale patterns, shared exploration controls, local phrase pad, checked questions and self-reported practice.
- `docs/research/v103/guide.html`: complete printable instructor guide, scripts, worked examples, production prompts and answer keys.
- `docs/research/v103/recording-scripts.md`: editable teaching and recording scripts, all fifteen modules.
- `docs/research/v103/course.json` and `data.js`: same structured lesson bank (test checks equivalence).
- `docs/research/v103/course-core.js`: uses existing pitch and identity models, including exact Excel palette and Da display spelling; no new mathematics engine.

Audio examples are fixed and explicitly labeled, separate from retained exploration context. Playback is generated in the browser after user action; start at low volume, and stop or use the text alternative at any time. No microphone, hardware, account or external service required. All progress is session-local; the full workspace is linked as a separate session. Checks can be retried. Completing them and self-reporting practical work is not certification. No human data are collected.

## Verification

From the repo root:

```
node --test integration/model/foundational-course.test.js
python -m unittest discover -s tests -p 'test_foundational_course_v1_03.py' -v
node --test integration/model/*.test.js
python tests/test_release_audit_v0_99.py --report
python tests/check_proof_holes.py
```

For hosted browser verification, serve `docs` and use the existing GitHub browser workflow. The new test is discovered automatically. For local embedded fixtures, use `MC_SITE_FIXTURE_MODE=1` and optional `MC_CHROMIUM_EXECUTABLE` with `python -m unittest discover -s integration/browser -p 'test_foundational_course.py' -v`.

No new Lean declarations, proof claims, independent reviews or empirical learning outcomes. Full Lean and Python regression verification is delegated to the existing GitHub workflows. See LOCAL_QA_v1_03.md for actual local checks.
