# Local QA
- Recovered the root import file from the actual revised v0.48 update. The v0.49 consolidation and featured-public-resource updates contain no Lean root replacement; only one import is appended.
- Prior v0.36–v0.48 benchmark and test source files recovered into a scratch directory. `python -m unittest discover -s tests -p 'test*.py'`: 168 tests passed (156 historical + 12 new). Older suites before v0.36 not rerun.
- Executed `python benchmark/compression_reconciliation_v0_50.py`: 504 task configurations, 256 profiles, 129,024 records; union accounting, overlaps and coverage saturation independently checked by Python tests.
- Lean module has 16 theorem declarations. Lean/Lake unavailable locally; compilation pending. No placeholders in new proofs.
- Inventory has 20 candidate mechanisms; eight simplified masks tested. This is a coverage experiment, not actual implementations of all eight musical remedies. No historical adoption costs enter the ledger.
- The actual live repository and CI workflow were not freshly checked out. No website, prior proof modules, or previous benchmark results are overwritten.
