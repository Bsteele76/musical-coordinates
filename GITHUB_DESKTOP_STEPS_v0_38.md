# Install v0.38 — Rule Complexity and Information Cost

Requires the verified v0.37 repository (commit ba250cf or a descendant retaining its modules and Python benchmark). This is an additive research update, not a website redesign.

1. Download and extract the ZIP.
2. GitHub Desktop: Repository → Show in Explorer.
3. Copy the contents into the repository root, preserving folders. Replace only the root `MusicalCoordinates.lean` aggregator when prompted. All previous imports are retained. Leave `.git` untouched.
4. Commit summary: `Add v0.38 rule complexity and information cost research`
5. Commit to main, then Push origin.
6. Check https://github.com/Bsteele76/musical-coordinates/actions — Lean and Python verification must pass.

Optional local command from the merged repository: `python -m unittest discover -s tests -p test_rule_complexity_v0_38.py -v`. Regenerate benchmark with `python benchmark/rule_complexity_v0_38.py`.
