# Consolidated release and accessibility audit — v0.99

Baseline v0.98 commit `9251795`: all three workflows passed according to the author's screenshot. Reconstructed local repository; all 20 v0.98 ZIP entries match the baseline. No independent remote comparison.

## Changes

- Four audience entry routes on homepage and research hub: Learn, Explore and practice, Understand the research, Evaluate and challenge. Earlier featured links retained in disclosures. Historical homepage laboratories and their embedded resources retained.
- Release supplement at `docs/research/v099/`: reconciles later developments with the v0.91 thesis, explains the complementary five-note foreground, distinguishes the historical proof inventory and cumulative declaration tally, and identifies remaining limitations. Frozen v0.91 publication and evidence sources unchanged.
- Workspace accessibility: skip link, section jumps, labeled scroll regions, activity-control relationships, arrow-key focus movement between visible map cells with native Enter/Space selection, accessible foreground status and addresses, repeatable in-page disclosure links, restoration of phrase-note focus, preservation of open worked checks when same lesson/path is rerendered, reduced-motion preference, larger control targets.
- The exact v0.98 registry, all mathematical and assessment models, instrument mappings, generated exercises and audio event calculations are unchanged. No new persistence, analytics or participant recruitment.

## Reproducible audit

`python tests/test_release_audit_v0_99.py --report` checks static local a/link/script/iframe/img references and HTML fragments, and duplicate HTML IDs, in the reconstructed docs tree. Baseline: 56 pages, 730 local references, zero missing targets or bad fragments. Candidate: 57 pages, 798 local reference occurrences, 123 HTML fragment references, zero missing targets, invalid HTML fragments or duplicate IDs. External/nonlocal references (1,811 occurrences) are excluded. This is not a full runtime URL, network, accessibility or semantic audit. The saved report is `docs/research/v099/audit.json`.

## Release boundaries

The cumulative tally of 720 inventoried and new formal declarations is historical, not a fresh census or count of distinct discoveries. The v0.76 proof inventory (560 declarations in 36 recovered modules out of 68 imports) describes an earlier scope. No new Lean declarations. The notation editor's existing application version 1.0.0 is a different version series and remains unchanged.

Full global migration of older standalone palettes, a comprehensive WCAG/screen-reader audit, independent educational review, validated matched instruction, and authorized human experiments remain outstanding. The current workspace uses the exact master colors and Unicode symbol approximations; old standalone views are explicitly retained for backward compatibility. A successful software release is not evidence of educational effectiveness. The house is an explanatory metaphor, not an arbitrary note-to-room mnemonic; mathematical geometry and relative identities are the underlying content.
