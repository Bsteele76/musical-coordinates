# Local QA

- 12 new Python unittest methods passed; 48 historical methods from v0.36–v0.39 passed with them (60 total, zero failures).
- 96 workload cases / 384 profile rows; outputs compared with a directional-walk reference. Benchmark generated from source.
- All root imports copied directly from available v0.39 package, one new import appended. No prior modules or website files replaced.
- 26 Lean theorem candidates, manually reviewed; no local Lean executable. Lean compilation remains pending GitHub Actions. No prior Python suites before v0.36 rerun, and no fresh remote repository audit.
- Counts explicitly exclude machine-level arithmetic and cognitive time. Lazy ordinal view ties by design; eager controls can win on repeated relative-output requests.

Run: `python -m unittest discover -s tests -p 'test_permanent_point_identity_v0_40.py' -v`
Regenerate: `python benchmark/permanent_point_identity_v0_40.py`
