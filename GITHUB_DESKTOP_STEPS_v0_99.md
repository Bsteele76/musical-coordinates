# Install v0.99 release candidate

1. Begin with verified v0.98 on main (`9251795` in the author's screenshot).
2. Extract the update ZIP into the existing repository root. Merge folders and replace matching files. Do not replace the repository itself.
3. Verify no unrelated files are deleted. Expected updates: homepage, research hub, workspace interface/guide, README; additions: release supplement and audit JSON, tests and notes.
4. Commit: `Add v0.99 consolidated release and accessibility audit`.
5. Push origin, then inspect all three workflows at https://github.com/Bsteele76/musical-coordinates/actions .
6. After deployment, open https://bsteele76.github.io/musical-coordinates/research/v099/ and verify the homepage's four audience routes. Try Tab, map arrow keys, Enter, and section jumps in the workspace.
