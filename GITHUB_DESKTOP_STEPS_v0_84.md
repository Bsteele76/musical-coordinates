# Install v0.84

1. Extract the update ZIP to a temporary folder. It contains paths relative to the repository root, not a replacement repository.
2. In GitHub Desktop, open the existing Musical Coordinates repository and choose Repository → Show in Explorer.
3. Copy the extracted files and folders into the root, merging folders and replacing only matching files. No deletions are required.
4. Review the changes; commit `Add v0.84 universal pitch geography and consolidated research` and push main.
5. Check Lean/Python, browser integration, and Pages deployment in Actions. If any fails, save the logs. The new Lean source has not been compiled locally.
6. Open the homepage, research hub and `research/v084/`. Older research/PDF remain available, with the prior paper labeled as earlier research.

To reproduce: `python benchmark/universal_geometry_v0_84.py`, `python -m unittest discover -s tests -p 'test_universal_geometry_v0_84.py' -v`, `lake build`.
