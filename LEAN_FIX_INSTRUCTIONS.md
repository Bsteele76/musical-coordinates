# Musical Coordinates v0.15 — Lean proof repair

## Issue
The v0.15 Lean job failed in `MusicalCoordinates/RealPassageReductions.lean` on theorem `repeated_frame_reuses_header`. The original proof used:

```lean
exact V14.same_frame_inherits_both _
```

Lean cannot infer the intended concrete event from this placeholder in the provided proof context.

## Change
The replacement file supplies the exact typed event to the pre-existing v0.14 theorem:

```lean
exact V14.same_frame_inherits_both (⟨(c, m), payload⟩ : ReducedEvent)
```

The event's `frame` and `payload` projections definitionally reduce to `(c, m)` and `payload`, matching the goal.

## Upload with GitHub Desktop
1. Extract this ZIP (do not copy the ZIP file into your repository).
2. Open GitHub Desktop, select **musical-coordinates**, and choose **Repository → Show in Explorer**.
3. Copy the extracted file `MusicalCoordinates/RealPassageReductions.lean` to the *same relative path* in your repository, replacing the old file. Don't touch `.git`.
4. Return to GitHub Desktop. You should see **one changed source file**.
5. Enter the Summary **Fix v0.15 Lean event theorem application**. Click **Commit 1 file to main**, followed by **Push origin**.
6. Open https://github.com/Bsteele76/musical-coordinates/actions and check that both Lean and Python jobs pass.

## Verification status
- Original v0.15 Python project tests rerun locally: **53 passed**.
- The Lean proof fix is a carefully scoped source correction based on the GitHub error. A Lean compiler is not available in this environment; the replacement module **still needs GitHub compilation**. Do not claim verified success until the GitHub job turns green.
- This package changes no Python or benchmark data; no new numerical performance claim is made.
