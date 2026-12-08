# Verification provenance and limits

The private development repository (`musical-coordinates-lean`) was used to establish and test the Lean foundation and incremental cost theorems. Owner-provided GitHub Actions screenshots show:

| Checkpoint | Commit (short) | Evidence | Result |
| --- | --- | --- | --- |
| Formal core after import fix | `fe0c00e` | GitHub Actions workflow run `48042248652` | Lean + Python green |
| Efficiency v0.5.1 | `93fd76c` | GitHub Actions workflow screenshot and tag `v0.5.1` | Lean + Python green |
| Licensing/documentation update | `1bce34e` | GitHub Actions screenshot | Lean + Python green |
| Later private documentation update | `1dde6a2` | Owner's GitHub screenshot: 2/2 checks | Lean + Python green |

**These are records of user-shared screenshots, not a direct audit of private CI logs.** The GitHub release `v0.5.1` is a tagged development snapshot, not a peer-reviewed research publication. The clean public candidate is a new file tree, with deliberately repaired Python test discovery, and must earn a **fresh passing CI run in its own repository** before a public release tag is created.

Lean validates the particular theorem statements and definitions compiled by the kernel. Some statements concern finite enumerations or costs of named algorithms; no theorem here proves universal pedagogical superiority. The corresponding cost assumptions and the supplied dataset are in `docs/V0_5_PROOF_BOUNDARIES.md` and `docs/DATA_PROVENANCE.md`.
