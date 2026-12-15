# Local QA v1.05

Reconstructed baseline: all 14 files in the supplied v1.04 update matched the local repository. Only README.md, docs/index.html and docs/research/index.html changed among 1,088 existing non-cache files; 1,085 preserved. All other files in this ZIP are additions.

- New model tests: 6 pass. 648 synthetic clean sine / harmonic signals (36 MIDI notes, three sample rates, three detunings, two spectra; maximum error 0.215 cents), plus silence/DC/low amplitude/noise rejection and stability checks. 26,640 exact coordinate round trips. The test range is narrower than the nominal detector range, and no actual voices were used.
- Complete JS suite: 106 pass, 1 existing conditional skip.
- New Python integrity tests: 3 pass. Previous v1.00–v1.04 integrity tests: 19 pass. Frozen source fingerprint test passed.
- New browser test and previous v1.04 browser test pass with embedded actual site assets. The new browser test uses mocked microphone samples and synthetic MediaStream tracks; checks stable capture, octave mismatch, retained homes, recall masking, playback gating, denial and late permission cancellation, and responsive widths (360, 390, 1280). Real microphone, physical audio and hosted HTTPS delivery not tested locally.
- Static audit: 68 pages, 979 local reference occurrences, 144 fragment references; zero missing targets, invalid fragments or duplicate IDs.
- Formal proof-placeholder guard passed. No new Lean declarations. Full Lean/Python and hosted browser regression pending GitHub Actions; Lean unavailable locally.

The model is provisional, not a validated singer or clinical assessment. No simultaneous drone scoring, continuous melody transcription, or persistence across page reload. Microphone stops on page hide. No audio recording or transmission by the page.
