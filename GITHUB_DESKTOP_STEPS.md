# Research v0.22 — Lean table-length proof repair

The prior v0.22 GitHub Actions run failed at `MusicalCoordinates/AddressWorkloads.lean:111:2` with `Expected type must not contain free variables`. The theorem uses `decide` even though it has a free parameter `home`.

The replacement proof is:

```lean
theorem materialized_label_table_size (home : Home) :
    (materializedRelativeLabels home).length = 12 := by
  simp [materializedRelativeLabels, allAddresses]
```

`List.map` preserves a list's length, so this proof is structural rather than attempting to compute a proposition with a free variable. The statement and all other code are unchanged. No `sorry`, `admit`, or theorem weakening has been introduced.

## Install via GitHub Desktop

1. Download and extract the ZIP.
2. In GitHub Desktop select the `musical-coordinates` repository, then **Repository → Show in Explorer**.
3. Copy **only** `MusicalCoordinates/AddressWorkloads.lean` from the extracted ZIP into the repository's `MusicalCoordinates` folder and choose **Replace**.
4. GitHub Desktop should show **one modified source file**. Commit message: `Fix v0.22 Lean proof of twelve-label table length`.
5. Click **Commit to main**, **Push origin**, and check **GitHub Actions**.

Only the Lean theorem's proof tactic is changed. No Python benchmark, website, application release, or other Lean theorem is changed.

**Verification boundary:** The local environment does not have `lean` or `lake` installed, so the final proof compilation has **not** been checked here. GitHub Actions remains the authoritative Lean compile check. Further compiler diagnostics, if any, must be addressed from the actual log.
