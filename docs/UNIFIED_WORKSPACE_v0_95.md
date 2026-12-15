# Unified educational workspace — v0.95

Baseline: v0.94, commit `c53d9f3` (author-reported successful Actions). This release is an additive teaching companion, not a replacement for the existing research pages or an empirical study. It reuses the v0.92 curriculum model and twelve lessons, v0.93 instrument and registered triad helpers, and v0.94 practice-question and audio-plan generators.

## One state, six views

`workspace-core.js` holds an immutable-update session state: collection alignment `a` (C=0 internally, displayed A=1 through G♯=12), home index `h` (0–6 internally), octave band `b`, selected local registered coordinate `p`, independent diatonic chord root, eight-note maximum phrase, view origin and row count, overlays, current lesson, teaching path, instrument and practice settings. The workspace initializes at collection 4, home 6 (Aeolian), band 0, selected Mi, Mi-rooted triad, and Mi–Sol–Mi phrase. The visible map coordinate is `p=x+5y`; relative class is `p mod 12`; registered relative coordinate is `p+12b`; MIDI realization is `60+a+p+12b`. The alignment representative is canonical 0–11: wrapping the alignment can change the registered absolute movement by an octave relative to a chosen signed transposition. This is not a signed transposition-distance control.

- **Learn:** twelve original lesson texts and three worked checks each; optional integrated conventional reading. The original examples may use different contexts; reading them does not silently reset the workspace.
- **Listen:** selected note, home, drone and target, full selected mode pattern and fixed Mi–Sol–Mi. A scale/drone does not establish perceived tonal center in arbitrary music.
- **Play:** 78 guitar string/fret positions and a 36-note linear piano key strip. Exact physical pitch is recovered with the current alignment and band, including standard tuning's G–B discontinuity. Selecting an instrument location changes selection only; root and phrase remain.
- **Build:** save the selected foreground point as root, retain the registered diatonic triad, optionally hear it, add its notes to the phrase. The modal home is independent. Ocean roots are disabled in this diatonic triad builder.
- **Practice:** reuse five v0.94 generated question types. Preserve the current question, answer choice, feedback and score on view switches. Changing alignment/home/band, task, format or pool invalidates the question. Symbolic harmony/rotation are scored separately from listening or silent practice. This is assisted practice, not a blind assessment.
- **Explore:** add registered map or instrument selections to a phrase; undo, clear, hear with optional home drone; preserve the phrase across changes of home, alignment and octave band.

## Invariance contract

Switching activity changes only the `tab` field. Panning/row changes preserve selected point, chord and phrase (an offscreen selection is explicitly reported). Changing home affects distance and drone but does not modify retained coordinates. Changing alignment affects absolute realization only. Changing band shifts registered readouts and sounding pitches by twelve per band, while local offsets remain unchanged. The practice item key contains only relevant question settings, not viewport or activity. Changing the selected note does not implicitly redefine the saved chord root. Audio stops when state changes, page is hidden, or Stop is pressed; playback is limited to MIDI 24–108 and 4.1 seconds. Out-of-range pitches remain valid mathematical selections but cannot be played by this studio.

## Scope and review

This is a common workspace, not a full merger of every legacy UI. Original standalone pages remain unchanged, and do not share session state. The experiment and synthetic pilot remain separate to prevent instruction from contaminating assessments. No browser persistence, microphone, telemetry, identity collection, participant recruitment, or research exports. No independently measured audio quality, learning efficiency, or human results. No new Lean declarations. A formal study would need reviewed and matched instructional materials, authorization and appropriate safeguards. State retention is a software demonstration of representational reuse, not proof of human transfer.

## Reproduction

`node --test integration/model/unified-workspace.test.js` verifies context, geometry, instrument mapping, chord/phrase independence, question invalidation and bounded sound plans. `python -m unittest discover -s integration/browser -p test_unified_workspace.py -v` exercises the hosted page (start a local server for `docs` on port 8765 or set `MC_SITE_URL`). Local fixture mode: `MC_SITE_FIXTURE_MODE=1 MC_CHROMIUM_EXECUTABLE=/usr/bin/chromium` uses the actual HTML, CSS and JavaScript without network delivery. Existing CI discovers both test files.
