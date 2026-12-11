Musical Coordinates Research v0.34 — Canonical Chord Modifications
=================================================================

Installation: extract ZIP, copy contents into the ROOT of your existing
musical-coordinates GitHub Desktop repository, preserving subdirectories.
Replace MusicalCoordinates.lean. Do NOT delete or replace .git.

This is an incremental RESEARCH update; it does NOT replace the application,
the public website, historical benchmark files or the existing v0.32/v0.33 APIs.

Core rules:
  x3-4      G7 construction; omit the relative four-continental-step tone
  x16       same ordered relative sounding notes, more compact procedure
  -x3-4     reverse construction; offset 4 is measured backwards
  x32^1     octave replacement at existing offset 2
  x3+2^1    duplicate offset 2 one octave higher
  a>p       La to Mi modal-range construction
  x         implicit default triad

All distances are fixed solfa LOCATION steps, not semitones.
A collection/home such as 4:1 is SHARED by the passage, not charged
per chord. Source-preserving mode retains the author's written procedure.

Run Python tests:
  python -m unittest discover -s tests -q
Run benchmark:
  python -m benchmark.canonical_chord_grammar_v0_34
GitHub verification:
  https://github.com/Bsteele76/musical-coordinates/actions

Important: the new Lean theorems are proof candidates until GitHub compiles
them. Historic Excel 034 and v symbols have NOT been interpreted.
