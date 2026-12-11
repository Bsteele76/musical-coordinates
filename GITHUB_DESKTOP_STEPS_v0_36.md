# Install v0.36 (research only)

Prerequisite: commit 7efb062 or later with v0.33 and v0.34 modules intact. No v0.35 website files required.

1. Extract the ZIP. Open GitHub Desktop > Repository > Show in Explorer.
2. Copy the extracted files and folders into the repository root, merging folders. Replace the root `MusicalCoordinates.lean` with the supplied version if your root is the v0.34 version: the supplied root retains every earlier import and adds the v0.36 module. If you have independently changed the root since v0.34, instead append `import MusicalCoordinates.MinimumChordEncoding` to your current root. Do not delete .git or existing modules.
3. Confirm there is one modified root file and ten new research files (the ZIP contains eleven files total). No website page or script should be modified.
4. Summary: `Add v0.36 exact minimum-cost chord encoding proofs and exhaustive census`
5. Commit to main > Push origin.
6. Check https://github.com/Bsteele76/musical-coordinates/actions . Lean must actually compile before calling v0.36 formally verified. The new Python suite is compatible with unittest discovery. To run just it locally from the repo root: `python -m unittest discover -s tests -p test_minimum_chord_encoding_v0_36.py -v` . To regenerate data: `python benchmark/minimum_chord_encoding_v0_36.py`.

If Lean fails, capture the first actual `error:` in the expanded Verify every formal module log. Keep all previous files.
