# Install the platform v1.00 update

1. Confirm GitHub Desktop is on main with verified v0.99 (`6f0bcf6` or the equivalent current state).
2. Extract the update ZIP and merge its contents into the existing repository root. Replace matching files; do not delete unrelated files. Do not copy the ZIP itself into the repository.
3. Review changes. Commit `Add v1.00 Universal Generative Pitch Geography platform release` and push origin.
4. Confirm Lean/Python, browser integration and Pages deployment all succeed for the new commit.
5. Open https://bsteele76.github.io/musical-coordinates/research/v100/ and try the foreground switch, alignment, home and stars controls.
6. Optional: after verification, on GitHub Releases draft a new release pointing at the verified commit, with a new unused platform-specific tag such as `platform-v1.0.0`. Use `PLATFORM_RELEASE_v1.00.md` for release notes. Do not replace the older application tag. This ZIP does not create a GitHub release or tag.
