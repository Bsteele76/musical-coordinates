# Local QA

- New Python unittest groups: 12 passed, zero failures, zero skips.
- All 127 nonempty point sets; 1,778 fixed-frame cases; 3,556 independent shortest-path comparisons across two profiles.
- Root imports compared with the public v0.34 root: previous import list retained, new import appended.
- Lean source inspected; Lean/lake not installed in this environment. New formal proofs are not compiled locally. Full historical Python regression suite is not available locally and was not run. GitHub Actions remains the integration gate.
- No website files changed. Only new research files and the root import list are included.

Test log:
```
test_all_collections_and_homes (test_minimum_chord_encoding_v0_36.TestMinimumChordEncoding.test_all_collections_and_homes) ... ok
test_all_masks_against_independent_shortest_paths (test_minimum_chord_encoding_v0_36.TestMinimumChordEncoding.test_all_masks_against_independent_shortest_paths) ... ok
test_all_masks_round_trip (test_minimum_chord_encoding_v0_36.TestMinimumChordEncoding.test_all_masks_round_trip) ... ok
test_cost_examples (test_minimum_chord_encoding_v0_36.TestMinimumChordEncoding.test_cost_examples) ... ok
test_default_and_implicit_omission (test_minimum_chord_encoding_v0_36.TestMinimumChordEncoding.test_default_and_implicit_omission) ... ok
test_difference_triangle_every_mask (test_minimum_chord_encoding_v0_36.TestMinimumChordEncoding.test_difference_triangle_every_mask) ... ok
test_every_seed_and_target (test_minimum_chord_encoding_v0_36.TestMinimumChordEncoding.test_every_seed_and_target) ... ok
test_extended_wrap_point_deletion (test_minimum_chord_encoding_v0_36.TestMinimumChordEncoding.test_extended_wrap_point_deletion) ... ok
test_free_root_census (test_minimum_chord_encoding_v0_36.TestMinimumChordEncoding.test_free_root_census) ... ok
test_rejects_out_of_scope (test_minimum_chord_encoding_v0_36.TestMinimumChordEncoding.test_rejects_out_of_scope) ... ok
test_stack_distinct_and_wrap (test_minimum_chord_encoding_v0_36.TestMinimumChordEncoding.test_stack_distinct_and_wrap) ... ok
test_tie_prefers_longer_stack (test_minimum_chord_encoding_v0_36.TestMinimumChordEncoding.test_tie_prefers_longer_stack) ... ok

----------------------------------------------------------------------
Ran 12 tests in 0.748s

OK

```
