globalThis.MCMasterData = {
  "version": "1.01",
  "baseline_commit": "a349a93",
  "status": "draft dependency model, not validated human learning",
  "tracks": {
    "geometry": "Mathematical geography",
    "ear": "Listening and singing",
    "rhythm": "Rhythm and expression",
    "instrument": "Instrumental technique",
    "melody": "Melody",
    "harmony": "Harmony",
    "advanced": "Creative and analytical fluency",
    "literacy": "Conventional literacy",
    "general": "General education"
  },
  "nodes": [
    {
      "id": "pulse",
      "track": "rhythm",
      "title": "Steady pulse",
      "requires": [],
      "criterion": "Tap eight evenly spaced beats.",
      "activity": "Clap with a recording or metronome."
    },
    {
      "id": "listen",
      "track": "ear",
      "title": "Sound, silence and contrast",
      "requires": [],
      "criterion": "Distinguish same/different and higher/lower examples.",
      "activity": "Echo two sounds with voice or an instrument."
    },
    {
      "id": "safe",
      "track": "instrument",
      "title": "Comfortable sound production",
      "requires": [],
      "criterion": "Produce and stop a comfortable sound without strain.",
      "activity": "Use voice, keyboard or a single guitar string; rest when needed."
    },
    {
      "id": "landmarks",
      "track": "geometry",
      "title": "Permanent pitch identities",
      "requires": [
        "listen"
      ],
      "criterion": "Identify twelve labels as recurring pitch-class addresses, without requiring absolute pitch.",
      "activity": "Match names and symbols on a small map; start with two points."
    },
    {
      "id": "beatgroups",
      "track": "rhythm",
      "title": "Beat subdivision and meter",
      "requires": [
        "pulse"
      ],
      "criterion": "Clap two subdivisions and locate the beginning of a group.",
      "activity": "Alternate simple duple and triple patterns."
    },
    {
      "id": "direction",
      "track": "geometry",
      "title": "Signed pitch movement",
      "requires": [
        "listen"
      ],
      "criterion": "Distinguish upward, downward and stationary movement.",
      "activity": "Echo rising and falling pairs; count gaps."
    },
    {
      "id": "step",
      "track": "geometry",
      "title": "Uniform semitone distance",
      "requires": [
        "direction"
      ],
      "criterion": "Measure an interval in signed semitones.",
      "activity": "Move one or more steps on a line."
    },
    {
      "id": "register",
      "track": "geometry",
      "title": "Registered line and octave",
      "requires": [
        "step",
        "landmarks"
      ],
      "criterion": "Distinguish a repeated class from an identical registered pitch.",
      "activity": "Compare octave equivalents by listening and on a line."
    },
    {
      "id": "cycle",
      "track": "geometry",
      "title": "Twelve-point cycle",
      "requires": [
        "register"
      ],
      "criterion": "Find a cyclic destination without confusing it with signed travel.",
      "activity": "Wrap a twelve-point line into a ring."
    },
    {
      "id": "foreground",
      "track": "geometry",
      "title": "Seven continents and five oceans",
      "requires": [
        "cycle"
      ],
      "criterion": "Select either complement without changing permanent identities.",
      "activity": "Use exact colors and symbols; mute the other foreground."
    },
    {
      "id": "fourth",
      "track": "geometry",
      "title": "Fourth/fifth cycle",
      "requires": [
        "cycle"
      ],
      "criterion": "Navigate +5 or -5 semitones, distinguishing +5 from -7 registered.",
      "activity": "Trace a full cyclic traversal."
    },
    {
      "id": "grid",
      "track": "geometry",
      "title": "Two-axis generative geography",
      "requires": [
        "step",
        "fourth"
      ],
      "criterion": "Compute x+5y and identify repeated classes.",
      "activity": "Pan a map without replacing landmarks."
    },
    {
      "id": "frames",
      "track": "geometry",
      "title": "Stars and planet",
      "requires": [
        "cycle"
      ],
      "criterion": "Explain which facts depend on alignment.",
      "activity": "Rotate the planet and hide the stars."
    },
    {
      "id": "home",
      "track": "geometry",
      "title": "Modal home and derived distance",
      "requires": [
        "foreground",
        "step"
      ],
      "criterion": "Change home without renaming a landmark.",
      "activity": "Compare Mi against Do and La."
    },
    {
      "id": "registerdial",
      "track": "geometry",
      "title": "Three independent dials",
      "requires": [
        "frames",
        "home",
        "register"
      ],
      "criterion": "Vary alignment, home and octave independently.",
      "activity": "Predict what changes in each operation."
    },
    {
      "id": "echo",
      "track": "ear",
      "title": "Short rhythmic and pitch echo",
      "requires": [
        "listen",
        "pulse",
        "safe"
      ],
      "criterion": "Reproduce a short motif in a comfortable range.",
      "activity": "Sing, hum or play back a two-note pattern."
    },
    {
      "id": "drone",
      "track": "ear",
      "title": "Sustained reference and target",
      "requires": [
        "echo",
        "home"
      ],
      "criterion": "Match a target against a supplied home reference.",
      "activity": "Listen, sing and inspect the relative point."
    },
    {
      "id": "earinterval",
      "track": "ear",
      "title": "Hear signed intervals",
      "requires": [
        "drone",
        "register"
      ],
      "criterion": "Distinguish direction and octave in selected pairs.",
      "activity": "Compare +5 and -7 from the same starting sound."
    },
    {
      "id": "mode7",
      "track": "ear",
      "title": "Seven diatonic listening patterns",
      "requires": [
        "drone",
        "foreground"
      ],
      "criterion": "Distinguish the seven supplied patterns using characteristic intervals.",
      "activity": "Compare seconds, thirds, fourths, fifths, sixths and sevenths."
    },
    {
      "id": "mode5",
      "track": "ear",
      "title": "Five pentatonic listening patterns",
      "requires": [
        "drone",
        "foreground"
      ],
      "criterion": "Identify the five supplied patterns, not just major/minor.",
      "activity": "Move the home across Fo, Sa, Li, Da, Ri."
    },
    {
      "id": "transposeear",
      "track": "ear",
      "title": "Relative auditory transposition",
      "requires": [
        "drone",
        "registerdial"
      ],
      "criterion": "Recognize a motif at a new alignment.",
      "activity": "Compare identical relative phrases at two collections."
    },
    {
      "id": "keyboard",
      "track": "instrument",
      "title": "Keyboard projection",
      "requires": [
        "registerdial",
        "safe"
      ],
      "criterion": "Locate the selected registered pitch on a keyboard.",
      "activity": "Play the same relative point at two alignments."
    },
    {
      "id": "guitar",
      "track": "instrument",
      "title": "Guitar projection",
      "requires": [
        "grid",
        "registerdial",
        "safe"
      ],
      "criterion": "Locate a registered pitch, accounting for the G\u2013B tuning discontinuity.",
      "activity": "Find alternate string/fret realizations."
    },
    {
      "id": "technique",
      "track": "instrument",
      "title": "Efficient physical movement",
      "requires": [
        "safe",
        "pulse"
      ],
      "criterion": "Play a short pattern steadily with relaxed technique.",
      "activity": "Use instrument-specific fingering and pacing."
    },
    {
      "id": "perform",
      "track": "instrument",
      "title": "Instrumental phrase performance",
      "requires": [
        "technique",
        "echo",
        "beatgroups"
      ],
      "criterion": "Perform a short phrase with stable pulse and intentional articulation.",
      "activity": "Use voice or a chosen instrument."
    },
    {
      "id": "rhythmread",
      "track": "literacy",
      "title": "Rhythm notation and timing",
      "requires": [
        "beatgroups"
      ],
      "criterion": "Read or encode simple note/rest durations.",
      "activity": "Compare a beat grid with standard notation."
    },
    {
      "id": "phrasing",
      "track": "rhythm",
      "title": "Phrasing, dynamics and articulation",
      "requires": [
        "beatgroups",
        "echo"
      ],
      "criterion": "Perform the same motif with two expressive intentions.",
      "activity": "Change accents, dynamics or articulation without changing pitches."
    },
    {
      "id": "melody",
      "track": "melody",
      "title": "Registered melodic path",
      "requires": [
        "register",
        "echo"
      ],
      "criterion": "Represent a motif as permanent points plus registered movement.",
      "activity": "Sing, plot and reproduce a short melody."
    },
    {
      "id": "motif",
      "track": "melody",
      "title": "Motif development",
      "requires": [
        "melody",
        "beatgroups"
      ],
      "criterion": "Repeat, vary and sequence a motif.",
      "activity": "Change rhythm while retaining a pitch pattern."
    },
    {
      "id": "melodytranspose",
      "track": "melody",
      "title": "Melodic transposition",
      "requires": [
        "melody",
        "frames"
      ],
      "criterion": "Preserve a relative phrase through collection changes.",
      "activity": "Predict and then hear the transposed phrase."
    },
    {
      "id": "chromatic",
      "track": "melody",
      "title": "Chromatic neighbors and passing tones",
      "requires": [
        "melody",
        "foreground"
      ],
      "criterion": "Use a muted point without renaming it.",
      "activity": "Add an ocean note to a diatonic phrase."
    },
    {
      "id": "root",
      "track": "harmony",
      "title": "Chord root versus modal home",
      "requires": [
        "home",
        "register"
      ],
      "criterion": "Select a chord root without moving modal home.",
      "activity": "Keep La as home and construct from Mi."
    },
    {
      "id": "triads",
      "track": "harmony",
      "title": "Diatonic triad construction",
      "requires": [
        "root",
        "foreground"
      ],
      "criterion": "Build every foreground triad by stable point identity.",
      "activity": "Compare 3\u20135\u20137 and 6\u20131\u20133 on one map."
    },
    {
      "id": "chordquality",
      "track": "harmony",
      "title": "Root-relative chord distances",
      "requires": [
        "triads",
        "step"
      ],
      "criterion": "Identify triad structures by semitone distances.",
      "activity": "Compare 0,4,7 with 0,3,7 and 0,3,6."
    },
    {
      "id": "extensions",
      "track": "harmony",
      "title": "Extensions and chromatic modifications",
      "requires": [
        "chordquality",
        "chromatic"
      ],
      "criterion": "Construct and explicitly describe seventh and altered chords.",
      "activity": "Add, remove or modify a registered member; distinguish chord families."
    },
    {
      "id": "voicing",
      "track": "harmony",
      "title": "Inversions and registered voicing",
      "requires": [
        "chordquality",
        "register"
      ],
      "criterion": "Keep pitch-class membership while changing bass or voicing.",
      "activity": "Move one chord member by an octave."
    },
    {
      "id": "voicelead",
      "track": "harmony",
      "title": "Voice leading",
      "requires": [
        "voicing",
        "melody"
      ],
      "criterion": "Track each registered voice between chords.",
      "activity": "Compare candidate movements; preserve voice identity."
    },
    {
      "id": "progressions",
      "track": "harmony",
      "title": "Progression and tonal function",
      "requires": [
        "triads",
        "home",
        "beatgroups"
      ],
      "criterion": "Hear and describe chords in an evolving home context.",
      "activity": "Play contrasting progressions; avoid assuming a chord alone establishes key."
    },
    {
      "id": "modulate",
      "track": "advanced",
      "title": "Collection and home changes in time",
      "requires": [
        "progressions",
        "melodytranspose"
      ],
      "criterion": "Distinguish collection rotation from home change in a passage.",
      "activity": "Analyze alternative contextual readings."
    },
    {
      "id": "texture",
      "track": "advanced",
      "title": "Multiple voices and texture",
      "requires": [
        "voicelead",
        "phrasing"
      ],
      "criterion": "Follow simultaneous independent voices.",
      "activity": "Sing one part while hearing another."
    },
    {
      "id": "improvise",
      "track": "advanced",
      "title": "Constrained improvisation",
      "requires": [
        "motif",
        "drone",
        "perform"
      ],
      "criterion": "Create and vary phrases over a reference or accompaniment.",
      "activity": "Alternate foregrounds and retain a motif."
    },
    {
      "id": "compose",
      "track": "advanced",
      "title": "Composition and arrangement",
      "requires": [
        "motif",
        "progressions",
        "texture"
      ],
      "criterion": "Create a short coherent passage with explicit pitch and rhythm.",
      "activity": "Revise a phrase, harmony and voicing."
    },
    {
      "id": "absolute_names",
      "track": "literacy",
      "title": "Absolute pitch names and spelling",
      "requires": [
        "frames"
      ],
      "criterion": "Translate a class at known alignment and distinguish enharmonic spelling.",
      "activity": "Compare E4 and contextual spellings; name Da/De alias."
    },
    {
      "id": "staff",
      "track": "literacy",
      "title": "Staff, clefs, accidentals and key signatures",
      "requires": [
        "absolute_names",
        "register",
        "rhythmread"
      ],
      "criterion": "Read a short conventional score with rhythm and registered pitch.",
      "activity": "Translate it to coordinates; preserve spelling metadata."
    },
    {
      "id": "legacyinterval",
      "track": "literacy",
      "title": "Conventional interval names",
      "requires": [
        "step",
        "absolute_names"
      ],
      "criterion": "Distinguish generic interval number, quality and semitone size.",
      "activity": "Compare C\u2013E and C\u2013F-flat with spelling retained."
    },
    {
      "id": "roman",
      "track": "literacy",
      "title": "Chord symbols, Roman numerals and Nashville numbers",
      "requires": [
        "chordquality",
        "home",
        "absolute_names"
      ],
      "criterion": "Translate a triad in a stated context without losing permanent identity.",
      "activity": "Compare Mi\u2013Sol\u2013Ti to E minor and context-specific numerals."
    },
    {
      "id": "ensemble",
      "track": "advanced",
      "title": "Ensemble communication and listening",
      "requires": [
        "perform",
        "roman",
        "phrasing"
      ],
      "criterion": "Follow a chart or communicate a short arrangement with another musician.",
      "activity": "Agree on tempo, key, form and cues."
    },
    {
      "id": "transfer",
      "track": "general",
      "title": "Cross-disciplinary mathematical transfer",
      "requires": [
        "grid",
        "registerdial"
      ],
      "criterion": "Apply signed displacement, modular arithmetic and frame conversion outside music.",
      "activity": "Solve a map, timeline or circular-buffer example."
    },
    {
      "id": "acoustics",
      "track": "general",
      "title": "Frequency, ratios and equal temperament",
      "requires": [
        "register",
        "step"
      ],
      "criterion": "Explain octave doubling and the equal-tempered semitone ratio.",
      "activity": "Compare 220 and 440 Hz and use 2^(1/12)."
    },
    {
      "id": "analysis",
      "track": "advanced",
      "title": "Independent musical analysis",
      "requires": [
        "modulate",
        "staff",
        "voicelead"
      ],
      "criterion": "Describe a passage with evidence and uncertainty about home and collection.",
      "activity": "Compare two interpretations; preserve spelling and timing."
    }
  ],
  "milestones": [
    {
      "id": "first_echo",
      "title": "First echo",
      "requires": [
        "echo"
      ]
    },
    {
      "id": "steady_phrase",
      "title": "Steady performed phrase",
      "requires": [
        "perform"
      ]
    },
    {
      "id": "map",
      "title": "Navigable mathematical map",
      "requires": [
        "grid",
        "registerdial"
      ]
    },
    {
      "id": "modal",
      "title": "Seven- and five-home listening",
      "requires": [
        "mode7",
        "mode5"
      ]
    },
    {
      "id": "transposition",
      "title": "Melodic and auditory transposition",
      "requires": [
        "melodytranspose",
        "transposeear"
      ]
    },
    {
      "id": "instruments",
      "title": "Keyboard and guitar mapping",
      "requires": [
        "keyboard",
        "guitar"
      ]
    },
    {
      "id": "harmonic",
      "title": "Triads and chord distances",
      "requires": [
        "chordquality"
      ]
    },
    {
      "id": "voice",
      "title": "Registered voice leading",
      "requires": [
        "voicelead"
      ]
    },
    {
      "id": "literacy",
      "title": "Conventional literacy",
      "requires": [
        "staff",
        "legacyinterval",
        "roman"
      ]
    },
    {
      "id": "creative",
      "title": "Improvisation and composition",
      "requires": [
        "improvise",
        "compose"
      ]
    },
    {
      "id": "transfer",
      "title": "General education transfer",
      "requires": [
        "transfer",
        "acoustics"
      ]
    },
    {
      "id": "analysis",
      "title": "Independent analysis and ensemble",
      "requires": [
        "analysis",
        "ensemble"
      ]
    }
  ]
};
