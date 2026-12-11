# v0.31 local QA

- Python complete historical+new suite: **538 tests, 537 pass, 1 previously intentional skip, 0 failures**.
- New v0.31 tests: **33 pass**.
- Complete passage representations: **1260** decoded and checked.
- Bounded modal ranges: **49** unique start/end pair combinations; transpositions checked over 12 clocks.
- ZIP integrity check: performed during packaging.
- **Lean executable not available locally**; do not claim formal compiler success before GitHub Actions.
- New Lean module imports the v0.30 passage module; its CI status remains an additional dependency.
- Nothing in this update changes the public application or GitHub Pages site.
