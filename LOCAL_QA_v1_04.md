# Local QA v1.04

- Source baseline: local reconstruction; all 17 files from supplied v1.03 update matched byte-for-byte before editing. Remote repository not independently fetched.
- 6 new model tests passed; 100,800 generated question cases (including repeated cases across configurations), 1,440 scale playback contexts, all 12 expected patterns, reference/target and chord-root calculations, transposition and registered-path distractors, shuffled blocks and score strata checked.
- Full JavaScript suite: 100 passes, 1 existing conditional skip, zero failures.
- 3 new Python integrity tests passed; 19 v1.00–v1.04 Python integrity tests passed.
- 1 new Chromium browser test and previous v1.03 course browser test passed using embedded assets. Tested 360, 390 and 1280 pixel widths, independent retained homes, both modal question types, map-hidden study and question panels, completed-playback gating, first-answer scoring, unscored reveals, audio controls, score reset and no page errors. Actual audibility and hosted delivery were not measured locally.
- Static audit: 66 HTML pages, 955 local reference occurrences, 143 HTML fragment references; zero missing targets, invalid fragments or duplicate IDs. External and dynamic references excluded.
- Existing formal placeholder guard passed. No new Lean declarations. Lean build and full Python regression suite not run locally; GitHub verification pending.
- This is an instructional companion; not independently reviewed, no human participants, no microphone assessment. Map-hidden practice still includes named context and multiple-choice options. Scores are not standardized measures of independent recall or ability to sing. Fixed versus parallel modal comparisons are not separately stratified in the score table; reset between settings to compare them. Audio is synthesized, and no human learning outcomes are established.
