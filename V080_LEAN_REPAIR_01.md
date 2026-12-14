# v0.80 Lean Proof Repair 01

Source: original v0.80 release and GitHub log archive logs_133163519564.zip.
The sole reported source error is SelectiveVisualization.lean line 100:52, chart_alignment.
Unfold left relativeAt before absoluteAt exposed another occurrence on the right. Explicitly change the target to the definitionally equal integer equation, then use the original ring tactic.
All 19 theorem statements and all definitions are unchanged. No Python, site or dependency files changed.
GitHub Python suite: 1240 tests run, 1239 passed, 1 skipped; separate 8 reference tests passed. Lean is not installed locally; rerun CI to verify this repair.

Extract and copy both files into the existing repository, merging directories and replacing only matching files. Do not delete existing files.
Commit: Fix v0.80 chart alignment proof target
Push origin; check GitHub Actions.
