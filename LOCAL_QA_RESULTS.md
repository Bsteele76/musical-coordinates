# Local QA results · direct-entry web update

- `node local_qa/score_to_tab_check.js`: **PASS**. Event counts, exact sounding pitch reconstruction, overlapping onset grouping, alternate string/fret mapping, editability, rejection of unplayable and >6-note chords.
- `node local_qa/editor_regression.js`: **PASS**. Original frames, global/section/note overrides, note editing, transposition, chord labels, export and JSON round-trip.
- `node local_qa/translation_regression.js`: **PASS**. Original solfa/ocean vocabulary, mapping, tab parsing, chord translation and error handling.
- `python local_qa/browser_check.py`: **PASS**. Desktop direct cell input (0–24), Enter / Tab / Escape, derived location labels, collection reframe, MusicXML import, MIDI import, selectable groups, note edit after import, alternate playable position, JSON download, responsive layout, and embedded-homepage direct entry and MIDI import.
- All JavaScript modules: `node --check`: **PASS**.
- GitHub Actions and published browser behavior: **awaiting deployment**. This update changes website code only and adds no Lean theorem.

Caveats: only selected events are modeled; notation beyond the editor's documented scope is not preserved; imported string assignments are suggestions; overlap across successive onset moments can make a suggested string sequence physically impossible without a different arrangement.
