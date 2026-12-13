# Install v0.53 (requires verified v0.52 including Repair 01)

1. Extract the ZIP.
2. GitHub Desktop > Repository > Show in Explorer.
3. Copy all extracted contents into the repository root. Replace MusicalCoordinates.lean; prior imports are preserved. Do not replace or remove any other Lean source.
4. Review changes. Commit summary: `Add v0.53 modal compression and knowledge reuse audit`
5. Commit to main, Push origin, check https://github.com/Bsteele76/musical-coordinates/actions .

No manual editing or updater script. Lean compilation pending CI. If it fails, capture the actual error lines for ModalKnowledgeReuse.lean.
