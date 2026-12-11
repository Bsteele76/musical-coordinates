# v0.32 Local QA

- Python code compilation: passed.
- 4,284 authored extended construction cases exercised by the reproducible benchmark.
- 38,556 individual encodings (3 information tiers × 3 formats × 4,284 cases) checked.
- 756 eight-chord passage encodings verified (84 collection/home combinations × 9 tiers/formats) with one shared collection/home header.
- 574 Python tests passed, one pre-existing intentional skip, zero failures, in an accumulated v0.31+v0.32 regression fixture.
- Lean v4.36 module is **uncompiled locally**: must be verified by GitHub Actions.
- Files in the research patch leave all earlier Lean modules and application/website assets unchanged.
