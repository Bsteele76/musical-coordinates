# Musical Coordinates — Integration & Reliability Candidate 1

This is an **application reliability update**, **not** a new music-theory proof version. The research proof history remains v0.21 (latest published research according to the current project conversation). The existing Lean/Python formalization workflow remains untouched.

## What is included

1. **One score consistency check**, visible in both the standalone editor and homepage-embedded editor. It validates the current `musical-coordinates.notation-editor.v1` document, compares the canonical string/fret/duration events against the synchronized playback timeline, checks exact editable-JSON round-tripping, and warns about overlapping sustained notes assigned to the same physical guitar string. It never claims to audit the original score or prove human learning benefits.
2. **Three clear work-area jump links** near the editor top: Enter/Edit, Translate/Reframe, Play/Visualize. These are navigation shortcuts to the existing interfaces, not a redesign of all controls.
3. **Zero-dependency Node model tests**: preserve sound under reframe, enforce note/column/section precedence, check solfa/ocean labels, ensure one pitch change reaches playback, test import/capture/export, and reject invalid operations without partial mutations.
4. **Chromium Playwright browser user journeys**: load site, edit frets, undo/redo, copy/paste a chord, upload MIDI and MusicXML fixtures, reframe, save/reopen JSON, step enter notes, play/pause, and exercise the homepage iframe.
5. **Independent GitHub Actions workflow** `.github/workflows/browser-integration.yml`. Installs Playwright **only inside its own job**. No changes to the Lean/Python workflow and no Playwright import inside the ordinary repository `tests/` package. Runs only on app/integration changes or when manually dispatched.

## Model boundary—important

The current editor's canonical event is physical `string` + `fret`, with derived MIDI pitch, timing and local analytical frame. Guitar fingering is therefore not yet genuinely optional in the v1 document schema. The future **v2 data-model proposal** is to make *MIDI pitch, onset, duration, voice and provenance* authoritative, with *string/fret* optional as a playable realization. Such a migration should be separate and versioned. This update **does not** silently change the saved JSON schema.

The current audit can identify a contradiction between saved guitar notes and playback or a same-string sustain conflict. It cannot detect every wrong note in the original score, instrument articulation, complete MIDI controller playback, all MusicXML engraving, or the *perceptual* mode of a composition. Its green result means **internal modeled-event consistency**, not source-score fidelity or universal notation correctness.

## Local tests

```bash
node --test integration/model/*.test.js
python -m pip install playwright==1.57.0
python -m playwright install chromium
python -m http.server 8765 --bind 127.0.0.1 --directory docs &
MC_SITE_URL=http://127.0.0.1:8765 python -m unittest discover -s integration/browser -p 'test_*.py' -v
```

On a local/container environment that restricts HTTP navigation but has `/usr/bin/chromium`, use the supported test-only static-page fallback:

```bash
MC_SITE_FIXTURE_MODE=1 MC_CHROMIUM_EXECUTABLE=/usr/bin/chromium \
  python -m unittest discover -s integration/browser -p 'test_*.py' -v
```

The fixture fallback inlines source modules for local browser checks. **GitHub Actions does not use the fallback**: it tests real static HTTP serving and relative URLs. A browser test that needs DOMParser runs in the Chromium suite, not the Node suite.

## What to verify after publishing

On the GitHub Actions page, look for **three independent results**: (1) Lean proofs/Python finite cross-checks, (2) Pages deployment, and (3) **Browser integration — musical information preservation**. A green Pages check only means the site deployed; a green browser integration check means the specified user journeys ran.

Try the in-app **Check score consistency** button. Its report states modeled note count and warns about same-string overlaps. An empty warning list does *not* imply the original MusicXML or MIDI was exhaustively audited.

## Stable-release policy

Do **not** tag the repository based solely on this locally created package. First wait for all GitHub jobs to pass on the uploaded commit and perform a hands-on smoke test in the desktop browser (including audio and MIDI device, if available). Then create a **new release** with a clear website version and source commit, leaving the old `v0.5.2` release intact. The user must explicitly publish the release; this ZIP does not create a Git tag or release automatically.
