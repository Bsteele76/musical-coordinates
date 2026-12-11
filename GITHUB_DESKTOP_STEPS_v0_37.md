# Install research v0.37 (no website changes)

Prerequisite: the verified v0.36 repair commit ed63615 or later with all research files intact. The new root aggregator is exactly the v0.36 root plus one import. The v0.35 browser lab is not required.

1. Download and extract this ZIP.
2. In GitHub Desktop select Repository > Show in Explorer.
3. Copy the extracted contents into the repository root, preserving folder structure. Merge folders. Replace MusicalCoordinates.lean when prompted. No other existing source file should be replaced; leave .git untouched.
4. Summary: Add v0.37 chromatic and registered construction mathematics
5. Commit to main > Push origin.
6. Check https://github.com/Bsteele76/musical-coordinates/actions . The new Lean module must compile before calling v0.37 formally verified.

If an error occurs, capture the first actual `error:` line in the expanded Verify every formal module log. Do not edit code manually or delete prior modules.

Optional developer checks (not required for installation): from repo root `python -m unittest discover -s tests -p test_chromatic_registered_v0_37.py -v` and `python benchmark/chromatic_registered_v0_37.py`.
