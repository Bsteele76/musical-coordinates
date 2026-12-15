# v1.10 — The integrated musical mansion

Baseline: verified v1.09, commit `afbb4a9` (user-supplied Actions screenshot). The v1.00 release and citation metadata are frozen. This supplement adds a shared session around existing studios, not a replacement mathematical engine.

## Shared state and integration

- One schema-1 session retains collection alignment, octave band, independent seven- and five-note home indices, foreground, star preference, map assistance, selected pitch class, tempo, drone preference, registered melody events (including rests and durations), current chord token / actual voicing / provenance, and progression.
- Five original studios gain opt-in same-origin frame adapters. The parent captures a validated snapshot before a room switch or save; the child reads the state on entry. Standalone behavior is unchanged. Only the active studio is loaded. Embedded navigation links open separately.
- Listening plays the shared melody with its durations and rests. Voice and MIDI provide pitch-sequence practice, not rhythmic grading. MIDI can use the shared chord as a note-set target (not duplicated-voice grading). Harmony preserves its original grammar and progression. Mathematics inspects the same musical material; separate classroom lessons remain independent.
- Neutral foreground is projected to seven in listening/voice, preserving the canonical preference until a learner explicitly changes it. Star preference is applied where supported; selected landmark is a pitch class, not a cursor. Map-hidden preference is applied to listening/voice only.
- Explicit local save/restore/delete and validated JSON import/export. No audio, hardware permission, practice scores, live MIDI events or unfinished capture is persisted. Room switching releases active hardware and stops playback. Room-specific quiz state, undo and comparison histories reset. No automatic harmonization.

## Reuse audit

Fixed six-room illustrative workload: 49 logical record occurrences and 13 distinct shared records; 36 avoided repeat entries (73.469...%). Both workloads use five room switches. Each melody, chord or progression counts as one record regardless of size. No claim about click counts, wall-clock time, cognitive benefit, or global superiority. Any equivalent integrated architecture can tie; the standalone applications do not natively express every shared record. The listening studio's unsupported absolute-name visibility preference is excluded from its requirements.

## Reproduce

- `node --test integration/model/*.test.js`
- `python -m unittest discover -s tests -p 'test_mansion_v1_10.py' -v`
- `python -m http.server 8765 --directory docs` then `MC_SITE_URL=http://127.0.0.1:8765 python -m unittest discover -s integration/browser -p 'test_mansion.py' -v`
- Local fixture mode uses the same assets embedded in same-origin `srcdoc` frames and simulated devices, because local Chromium HTTP navigation is blocked in the development environment. Hosted CI uses the actual served pages.

No new Lean declarations. Physical hardware, audibility, latency, independent accessibility review and empirical educational outcomes remain untested.
