# Local verification

- 12 new Python unittest methods passed.
- 36 historical Python unittest methods from v0.36, v0.37 and v0.38 passed together with the new tests (48 total, zero failures).
- 5,329 exhaustive signed pairs and 15,625 signed triples checked.
- 135 sequence workloads; 440 profile rows; 6,005 input moves.
- Benchmark regenerated from the new standard-library Python script.
- Previous root imports recovered directly from the supplied v0.38 ZIP and preserved; new import appended.
- No local Lean executable available. Remote clone unavailable due to DNS/network failure. Lean theorem candidates have been manually reviewed but not compiled. GitHub Actions verification is required. No earlier Python suites before v0.36 were rerun.
- Explicit arithmetic action counts only. No universal runtime, learning or cognitive-load claim. The uniform-direction shortcut is explicitly included as a competing control.

Run: `python -m unittest discover -s tests -p 'test_single_plane_distance_v0_39.py' -v`
Regenerate: `python benchmark/single_plane_distance_v0_39.py`
