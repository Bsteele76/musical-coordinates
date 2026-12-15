# v1.11 — Geographical fluency and knowledge retention

Build on verified v1.10 (commit f747871). New standalone trainer and optional seventh mansion room: `docs/research/v111/`. Five automatically scored competencies, four assistance levels, guided math-to-listening pairs, local review scheduling, item records and delayed-response summaries. Reuses the v0.98 identity registry and v0.34 grammar via the existing v1.08 browser parser. The historical six-room audit and session schema are unchanged.

## Measurement boundaries

Independent responses are separated by effective assistance, competency and item. Listening records distinguish foreground and home; alignment/register are logged but pooled for scheduling. Consulting a full map changes effective assistance to full. Guided paired tasks do not update independent scores. The scheduler uses due-first, then unseen, then earliest future review; correct streaks schedule 1/3/7/14/30 days; incorrect responses reset the streak and schedule 10 minutes. Delayed responses use a 24-hour same-item/assistance gap, not a controlled retention study. No new Lean declarations. This is a practice prototype, not an empirical learning comparison.

Local interface events are observed in the trainer: first responses, reveals, skips, map reveals, completed playbacks, context changes and elapsed prompt-to-outcome time. Initial assistance is not a consultation. Time includes audio and interruptions. No physical performance, actual cognition, cross-application click totals or construction churn is measured. Paired practice is explicitly cued, not an independent transfer test. The existing voice/MIDI rooms remain available for actual singing and instrumental feedback.

The new room retains practice records in the parent during room switches; explicit local save/restore and JSON export are separate from the musical session. No JSON practice import, microphone or external analytics. Only last 1,000 events are retained; cumulative independent item totals persist. Four stages map to v1.10's binary assistance preference, so intermediate stages are not restored on returning to the room. Musical material is unaffected. Audio uses successive reference and target tones rather than a continuous drone.

## Reproduce

- `node --test integration/model/fluency.test.js`
- `node --test integration/model/*.test.js`
- `python -m unittest discover -s tests -p 'test_fluency_v1_11.py' -v`
- `python -m unittest discover -s tests -p 'test_mansion_v1_10.py' -v`
- `python -m http.server 8765 --directory docs` then `python -m unittest discover -s integration/browser -p 'test_fluency.py' -v` (Playwright Chromium installed)
- Local embedded-asset fixture: `MC_SITE_FIXTURE_MODE=1 MC_CHROMIUM_EXECUTABLE=/usr/bin/chromium python -m unittest discover -s integration/browser -p 'test_fluency.py' -v`.

Full GitHub regression and Pages deployment are pending. Actual listening quality, hardware, and human retention/transfer remain untested.
