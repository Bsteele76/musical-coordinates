# Local QA

- Actual v0.50 source ZIP inspected; previous root imports preserved byte-for-byte as prefix.
- 13 new Python tests passed. Historical available v0.36–v0.50 test files from earlier ZIPs (v0.48 revised, repair packages in order) plus new tests: 181 total passed.
- 10,368 policy/workload rows generated from executable evaluation; all required output lists preserved; matched primitive costs checked componentwise.
- Policy union and idempotence exhaustively checked over generated expressions. Separate/fused traversal output equality checked.
- Lean source inspected, but no Lean/lake binary available locally; compilation not claimed. The prior v0.50 CI screenshot showed green at c0cf2bd. New module must pass project CI.
- No website changes, external implementation benchmark, user study or timing inference.
