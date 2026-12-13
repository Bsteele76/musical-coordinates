# Local QA v0.63
- 18 new Python tests + 329 previous = 347 passing tests in recovered regression workspace. Earlier unavailable v0.32 dependency excluded as previously disclosed.
- Full census: 4914 root sequences; 1008 ordered home/anchor/partition rows (7056 root events); 337 requested function sequences, 809137 scanned candidates and 4802 matched outputs; 23520 profile-sessions / 188160 profile-events. All exact observations checked. Four contextual examples tested.
- Reusable index moved outside per-session execution, cold setup reported once per comparison; reran census and tests.
- 18 Lean theorem candidates, no proof placeholders. Source reviewed but Lean unavailable locally. No claim of compilation before CI.
- Root library copied from v0.62 with one additive import. No prior modules, website or benchmark files overwritten.
- Three/four-function default models only; other homes mechanically rotated. Fixed-width bit scheme not globally optimal; output contracts and independent cache/index resources explicit. No empirical learning estimates.
