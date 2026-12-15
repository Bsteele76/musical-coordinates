# v1.07 — Melodic navigation and mathematical transformations

A separately versioned companion to platform v1.00 and the v1.03 foundational course. The melody studio is at `docs/research/v107/` and uses the existing v0.92 coordinate engine and v0.98 visual registry. It preserves the original diatonic and pentatonic home selections while changing foreground. No formal declarations or frozen evidence files changed.

The editor represents a monophonic sequence of registered pitches and positive beat durations, with null pitches for rests. It provides pitch-time graphs using common scales, a registered number line, a semitone/fourth lattice, signed steps, total travel, net displacement, range and optional synthesized playback with a quiet home drone. The comparison snapshot includes musical context and tempo. Transformations are relative shift, retrograde, reflection, selected octave displacement and rhythmic scaling. Collection rotation, home change and global register change retain the relative phrase. Four structural exercises provide practice feedback.

MIDI capture supports one selected input and retains handler-arrival timing, key-down durations and silence, without rhythm quantization. Overlap and incomplete capture are rejected; previous work is retained. No upload, recording of audio, MIDI output or SysEx. Capture and audio stop on page hiding. Physical device behavior, latency, audibility and educational outcomes have not been independently measured. The application is a standalone companion, not session-synchronized with earlier studios.

See `docs/research/v107/guide.html` and `LOCAL_QA_v1_07.md` for limits and reproduction.
