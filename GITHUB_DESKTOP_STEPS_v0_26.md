# Install Musical Coordinates research v0.26

1. Download `Musical_Coordinates_v0_26_Evidence_Tagged_Semantics_GitHub_Update.zip` and choose **Extract All**.
2. Open GitHub Desktop, select `musical-coordinates`, then choose **Repository → Show in Explorer**.
3. Copy the package contents into the **root** of the repository, preserving `MusicalCoordinates/`, `benchmark/`, `tests/`, `docs/` and `results/`.
4. Replace `MusicalCoordinates.lean` when prompted. **Do not touch `.git`** or the application `docs/index.html`.
5. Verify seven new or modified files appear as changes/additions. Commit summary: `Add v0.26 evidence-tagged chord semantics and parallel-source proofs`.
6. Click **Commit to main**, then **Push origin**.
7. Check GitHub Actions: **Lean 4 proofs and Python finite cross-checks** must be green to consider v0.26 formally verified.

This update leaves the official application release v1.0.0 unchanged. If the Lean job is red, open its log and share the first exact error.
