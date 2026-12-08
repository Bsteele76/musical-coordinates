# Data and comparison provenance

## 168-case chord label corpus

`benchmark/v5_factorial_all_168_chords.csv` is a **constructed factorial dataset**, not an empirical sample of popular compositions or a claim about typical musical frequency. It contains 12 collection origins × 7 diatonic roots × 2 chord stack sizes (triad/seventh construction), with integer printed-label lengths for specified encodings. The compared representations do not necessarily preserve every pitch spelling, intended construction, register or performance detail; their semantic parity is an open research issue.

`MusicalCoordinates/ChordCensus.lean` represents the supplied lengths as a list and formally checks the sums and conditional comparisons; `benchmark/export_chord_census_lean.py` regenerates the module from the CSV. The mathematical proof is of **arithmetic on declared input values**, not of a statistical advantage in real music.

## Pentatonic benchmark

`benchmark/measure.py` compares an S7 subset, direct P5 template, six-tick ocean rotation/reindexing, and precompiled 12-bit pitch-class mask. Counting conventions for lookups, translations, and memberships are deliberately explicit and should not be interpreted as human time or a processor-independent speed score.

## What has been intentionally excluded

Exploratory Excel workbooks, any outside ABC score excerpts or transcriptions, and unreviewed third-party music are **not in this public source package**. Readers can reproduce the mathematical examples and generated comparisons using the included code and test corpus. Original datasets and results are distributed for review with reuse rights reserved pending separate licensing.
