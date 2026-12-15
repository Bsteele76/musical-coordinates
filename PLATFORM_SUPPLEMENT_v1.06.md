# v1.06 — Real-time instrumental geography

Additive supplement to the verified v1.05 platform (commit 1ff8f49). Open `docs/research/v106/` on GitHub Pages. The earlier mathematical sources and voice studio are unchanged.

The studio uses the existing curriculum and identity engines to convert MIDI note numbers into registered coordinates and permanent identities. It tracks note-on/off, velocity, channel, sustain and selected channel-mode messages, plus a virtual keyboard. It offers eight assisted activities. Exact registered set and pitch-class set scores are distinct; timing and articulation are not graded. One selected MIDI input at a time, all channels. No SysEx, MIDI output, audio recording or external service. Physical hardware and educational outcomes remain untested. The standalone studio does not share session state with the previous applications.

Reproduce with `node --test integration/model/midi-geography.test.js`, `python -m unittest discover -s tests -p 'test_midi_geography_v1_06.py'`, and the existing browser workflow. See `docs/research/v106/guide.html` for assumptions, controls, and limitations. No new Lean declarations.
