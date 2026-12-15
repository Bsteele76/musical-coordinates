# v1.05 — Real-time voice geography

Baseline: verified v1.04 commit `847324f` (user-provided Actions screenshot). New standalone course companion at `docs/research/v105/` with eight activities, local microphone permission and pitch detection, shared identity registry, separate class/register/cents feedback, and session-only snapshots. No new Lean declarations; existing research, course and assessment engines are not modified. Source-based synthetic tests are not evidence of performance on actual singers. No simultaneous reference-and-microphone scoring; playback pauses pitch estimation, followed by a 500 ms cooldown. The nominal range is 65–1200 Hz, not validated at its boundaries. The threshold and four-frame hold rule are provisional. The full teacher guide states the mathematical mapping and limitations.

## Reproduce

- `node --test integration/model/voice-geography.test.js`
- `python -m unittest discover -s tests -p 'test_voice_geography_v1_05.py' -v`
- Serve `docs` on localhost port 8765, install the repository's Playwright dependencies, then run `python -m unittest discover -s integration/browser -p 'test_voice_geography.py' -v`.
- GitHub Actions runs the existing full regression and Lean checks. Browser tests simulate microphone samples and permission behavior; hardware and actual vocal recordings are not tested.
