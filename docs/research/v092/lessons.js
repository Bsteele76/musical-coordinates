/* Original candidate teaching material; not a validated study instrument. */
(function(root){const lessons=[
  {
    "id": 1,
    "title": "Meet the twelve landmarks",
    "goal": "Recognize the seven collection members and five other chromatic locations without treating the latter as nonexistent.",
    "stage": 1,
    "connection": "Geography: a landmark remains a landmark even when it is outside the region you are exploring.",
    "coordinate": [
      "Imagine a planet with twelve equally spaced pitch-class locations. Do, Re, Mi, Fa, Sol, La and Ti are the seven foreground landmarks; De, Ri, Fo, Sa and Li are the other five. Each has a permanent identity. The foreground is not the entire planet.",
      "Start with alignment 4 (C). Sing or play Do–Re–Mi–Re–Do, then compare Do–De–Re. A point can be heard or selected without knowing its absolute name. The seven foreground points have permanent IDs 1–7, not distances in semitones."
    ],
    "conventional": [
      "Use the chromatic scale C, C♯/D♭, D, D♯/E♭, E, F, F♯/G♭, G, G♯/A♭, A, A♯/B♭, B. The C-major collection uses C D E F G A B. All twelve pitches remain available.",
      "Play C–D–E–D–C, then C–C♯–D. In C major, C is degree 1, D degree 2, E degree 3. Pitch names identify absolute classes; scale degrees describe position relative to tonic."
    ],
    "activity": "Play the first three foreground notes and then all chromatic notes between the first and third. Listen, point, or silently trace the path.",
    "questions": [
      {
        "prompt": "How many pitch classes occur in one chromatic octave?",
        "options": [
          "7",
          "12",
          "24"
        ],
        "answer": 1,
        "why": "There are twelve pitch classes in this model."
      },
      {
        "prompt": "In the C collection, which pitch is outside the seven-note foreground?",
        "options": [
          "D",
          "F",
          "F♯/G♭"
        ],
        "answer": 2,
        "why": "F♯/G♭ is an available chromatic location, not a foreground member."
      },
      {
        "prompt": "Does hiding the five other notes remove their pitches from the chromatic system?",
        "options": [
          "Yes",
          "No"
        ],
        "answer": 1,
        "why": "Visibility does not change the underlying data."
      }
    ]
  },
  {
    "id": 2,
    "title": "Points are not distances",
    "goal": "Measure directed semitone differences while preserving the identities of the endpoints.",
    "stage": 2,
    "connection": "Arithmetic: a point at 4 is not four steps from every possible origin.",
    "coordinate": [
      "Use the chromatic positions 0–11 as coordinates. Mi is at 4 and Sol at 7, so moving from Mi to Sol is +3 semitones; the reverse on the same register is −3. The position of Mi is independent of the selected start.",
      "Permanent foreground ID 3 (Mi) is distinct from chromatic coordinate 4. Count spaces between points, not endpoints."
    ],
    "conventional": [
      "An interval has direction and size. E to G rises three semitones (minor third); G down to E descends three. Generic interval numbers count letter positions inclusively, so a third may have three or four semitones.",
      "Use the chromatic strip for exact arithmetic: C to E is four semitones, C to E♭ three. Retain letter spelling as a separate useful convention."
    ],
    "activity": "Select E/Mi then G/Sol. Compare the reverse movement; count edges, not visited points.",
    "questions": [
      {
        "prompt": "From E4 to G4, what is the signed semitone displacement?",
        "options": [
          "+2",
          "+3",
          "+4"
        ],
        "answer": 1,
        "why": "G4 is three semitones above E4."
      },
      {
        "prompt": "From G4 down to E4?",
        "options": [
          "−3",
          "+3",
          "−2"
        ],
        "answer": 0,
        "why": "Reversing direction negates the registered distance."
      },
      {
        "prompt": "How many semitones from a pitch to itself at the same register?",
        "options": [
          "0",
          "1",
          "12"
        ],
        "answer": 0,
        "why": "A unison has zero pitch displacement."
      }
    ]
  },
  {
    "id": 3,
    "title": "The registered pitch line",
    "goal": "Distinguish pitch class from registered position; move in both directions.",
    "stage": 3,
    "connection": "History and number lines: a mathematical origin can support negative and positive displacement. Traditional BC/AD has no year zero; astronomical numbering is a separate encoding.",
    "coordinate": [
      "Choose Do in octave band 0 as registered coordinate 0. Above it, 12 is Do again in band +1; below it, −12 is Do in band −1. A registered coordinate P has class P mod 12 and band floor(P/12).",
      "The line is a mathematical idealization; audible and playable pitches are finite. Move from −2 to +3: the distance is +5, even across the origin."
    ],
    "conventional": [
      "Octave labels distinguish C4 from C5 although they share pitch class C. MIDI uses semitone numbers, with middle C typically 60. We can subtract a reference note, for instance C4, to get a signed line.",
      "MIDI 58 to 63 is +5 semitones, corresponding to offsets −2 to +3 from MIDI 60. Octave naming varies by software; MIDI numbers are unambiguous within their supported range."
    ],
    "activity": "Change the octave band and play the same pitch class. Watch the registered readout change by twelve.",
    "questions": [
      {
        "prompt": "If C4 is coordinate 0, what is C5?",
        "options": [
          "1",
          "7",
          "12"
        ],
        "answer": 2,
        "why": "An octave is twelve semitones."
      },
      {
        "prompt": "What is the displacement from −2 to +3?",
        "options": [
          "+1",
          "+5",
          "−5"
        ],
        "answer": 1,
        "why": "Subtract the start: 3 − (−2) = 5."
      },
      {
        "prompt": "What class (0–11) does registered coordinate −1 have?",
        "options": [
          "−1",
          "11",
          "1"
        ],
        "answer": 1,
        "why": "Modulo 12 wraps −1 to 11."
      }
    ]
  },
  {
    "id": 4,
    "title": "Wrap the line into a circle",
    "goal": "Navigate a twelve-point cycle clockwise or counterclockwise.",
    "stage": 4,
    "connection": "Clocks and modular arithmetic: wrapping preserves class but drops the count of completed cycles.",
    "coordinate": [
      "Fold the registered line into the equator: after Ti (11) comes Do (0). Moving +5 from position 8 reaches position 1. Reverse motion is allowed.",
      "The circle alone cannot tell whether you moved +5 or −7, or how many octaves you crossed. Keep signed motion or registration when the task needs it."
    ],
    "conventional": [
      "The chromatic scale repeats after twelve semitones. Number the pitch classes C=0 through B=11 for computation. A G♯/A♭ (8) shifted five semitones reaches C♯/D♭ (1).",
      "You can count either direction on a chromatic circle. Absolute pitch-class endpoints are sufficient for directed cyclic distance but not for a unique registered interval."
    ],
    "activity": "Select class 8, count five forward around the circle and compare seven backward.",
    "questions": [
      {
        "prompt": "Starting at class 8, move +5. Which class results?",
        "options": [
          "0",
          "1",
          "3"
        ],
        "answer": 1,
        "why": "13 modulo 12 is 1."
      },
      {
        "prompt": "Starting at class 1, move −3. Which class results?",
        "options": [
          "10",
          "2",
          "4"
        ],
        "answer": 0,
        "why": "−2 modulo 12 is 10."
      },
      {
        "prompt": "Do the endpoints 0 and 7 alone determine a unique registered displacement?",
        "options": [
          "Yes",
          "No"
        ],
        "answer": 1,
        "why": "+7, −5 and many octave-shifted distances share those endpoints."
      }
    ]
  },
  {
    "id": 5,
    "title": "The fourth and fifth axis",
    "goal": "Recognize the five-semitone fourth and seven-semitone fifth as reverse cyclic directions.",
    "stage": 5,
    "connection": "Number theory and physics: 5 is coprime to 12; a just fourth has ratio 4:3, near the equal-tempered fourth.",
    "coordinate": [
      "Step down one grid row to add five semitones (ascending fourth); step up to subtract five, equivalent to +7 modulo 12. Starting at Do, twelve fourth steps visit every class before returning.",
      "The fourth and fifth axis is a second way of navigating the same twelve locations, not a second collection. Starting at Do, two ascending fourths give Do–Fa–Li (classes 0, 5, 10)."
    ],
    "conventional": [
      "The circle of fourths/fifths organizes pitches by five or seven semitones. From C, ascending fourths give F, B♭, E♭, and so on. Enharmonic spellings can express the key relationship; pitch classes wrap after twelve moves.",
      "A perfect fourth is five semitones and a perfect fifth seven; the just frequency ratios 4:3 and 3:2 are close to their equal-tempered counterparts."
    ],
    "activity": "Follow the second axis for three moves, then reverse direction. Compare the first fourth and fifth by listening.",
    "questions": [
      {
        "prompt": "From class 0, two ascending fourth steps give which class?",
        "options": [
          "7",
          "10",
          "2"
        ],
        "answer": 1,
        "why": "Two fourths add 10 semitones."
      },
      {
        "prompt": "What cyclic step reverses +5?",
        "options": [
          "+5",
          "+6",
          "+7"
        ],
        "answer": 2,
        "why": "5 + 7 = 12, which wraps to the same class."
      },
      {
        "prompt": "How many distinct classes does repeated +5 visit?",
        "options": [
          "5",
          "7",
          "12"
        ],
        "answer": 2,
        "why": "5 and 12 have greatest common divisor 1."
      }
    ]
  },
  {
    "id": 6,
    "title": "Explore the repeating grid",
    "goal": "Navigate horizontal +1 and downward +5; distinguish grid location from pitch identity.",
    "stage": 6,
    "connection": "Geometry and programming: evaluate x + 5y, then reduce modulo 12.",
    "coordinate": [
      "The grid has two axes. Relative class at (x,y) is (x+5y) mod 12. At (2,1) the class is 7, Sol. Two different cells may share a pitch class because the lattice repeats.",
      "Open additional rows and columns of the same geography. A coordinate describes a cell; its class describes the sound modulo octave. Registered x+5y retains more information."
    ],
    "conventional": [
      "Use a chromatic/fourths grid labeled with absolute pitch names. From C at (0,0), horizontal motion is one semitone and downward motion is five. At (2,1) find G.",
      "The same pitch class recurs in more than one cell, as on many instruments. A cell address and a pitch-class label answer different questions. Use arithmetic or visual patterns."
    ],
    "activity": "Expand the grid to five rows. Compare (2,1) with (7,0), then inspect the 12-row tile.",
    "questions": [
      {
        "prompt": "At (2,1), what is (x+5y) modulo 12?",
        "options": [
          "3",
          "7",
          "10"
        ],
        "answer": 1,
        "why": "2 + 5 = 7."
      },
      {
        "prompt": "Do (2,1) and (7,0) represent the same pitch class?",
        "options": [
          "Yes",
          "No"
        ],
        "answer": 0,
        "why": "Both evaluate to 7."
      },
      {
        "prompt": "Does a pitch-class label alone uniquely identify a grid cell?",
        "options": [
          "Yes",
          "No"
        ],
        "answer": 1,
        "why": "The grid contains repeated class labels."
      }
    ]
  },
  {
    "id": 7,
    "title": "The stars and the planet",
    "goal": "Convert relative coordinates to absolute pitch with independent alignment.",
    "stage": 7,
    "connection": "Astronomy: a rotating coordinate frame has an internal geography even while its external alignment changes.",
    "coordinate": [
      "The planet contains the permanent relative points; the stars identify the absolute pitch classes. Alignment a specifies where Do is. In collection 4, Do=C. In collection 6, Do=D. Mi stays Mi and is four semitones above Do.",
      "Absolute class = (alignment + relative coordinate) mod 12. Turn the star labels off when only relative distances matter. Turn them back on when communicating or playing an absolute pitch."
    ],
    "conventional": [
      "A transposable scale pattern can be represented as semitone offsets from a collection anchor. C major and D major share the same interval pattern. Add the absolute anchor to the offset: the third of D major is F♯.",
      "A relative interval does not require the key when its two offsets are known. Use the key only to realize absolute notes. Keep conventional names and correct enharmonic spelling when communicating."
    ],
    "activity": "Switch C collection to D collection. Observe which identities stay fixed and which absolute names change.",
    "questions": [
      {
        "prompt": "The anchor moves from C to D. The point four semitones above it becomes which absolute class?",
        "options": [
          "E",
          "F",
          "F♯/G♭"
        ],
        "answer": 2,
        "why": "D + 4 semitones is F♯."
      },
      {
        "prompt": "Does the distance from offset 0 to offset 4 change under this transposition?",
        "options": [
          "Yes",
          "No"
        ],
        "answer": 1,
        "why": "A common translation preserves distances."
      },
      {
        "prompt": "What extra information is needed to realize relative offset 4 as an absolute class?",
        "options": [
          "Alignment",
          "A different interval name",
          "Nothing"
        ],
        "answer": 0,
        "why": "The anchor tells where relative zero maps."
      }
    ]
  },
  {
    "id": 8,
    "title": "Three independent dials",
    "goal": "Separate collection alignment, modal home and octave band.",
    "stage": 8,
    "connection": "Variables and transformations: changing one parameter need not change the others.",
    "coordinate": [
      "Dial one aligns the collection to the stars (1=A through 12=G♯). Dial two chooses one of seven homes; dial three chooses register. C collection with La as home is 4:6. Changing home does not move the collection.",
      "Changing octave adds 12 to registered pitch without changing class. Keep construction roots separate from the selected modal home."
    ],
    "conventional": [
      "A collection can support different modal tonics: C major and A natural minor share the same seven pitch classes, but different tonic and function. Transposing a collection changes the pitch classes; moving to another octave does not.",
      "Practice three separate operations: change key collection, select tonic within the collection, then shift register. A chord root is not automatically a tonic."
    ],
    "activity": "Change one control at a time. Compare collection 4 home 1 and collection 4 home 6, then change octave.",
    "questions": [
      {
        "prompt": "In the C collection with A as home, which pitch collection remains?",
        "options": [
          "C D E F G A B",
          "A B C♯ D E F♯ G♯",
          "C D E♭ F G A♭ B♭"
        ],
        "answer": 0,
        "why": "Changing tonic within a collection does not change its members."
      },
      {
        "prompt": "Moving a note up an octave changes what?",
        "options": [
          "Pitch class only",
          "Registered pitch only",
          "Both"
        ],
        "answer": 1,
        "why": "The class repeats every twelve semitones."
      },
      {
        "prompt": "Does selecting a different chord root necessarily change modal home?",
        "options": [
          "Yes",
          "No"
        ],
        "answer": 1,
        "why": "Chord construction origin and tonal center are separate."
      }
    ]
  },
  {
    "id": 9,
    "title": "Melody and modal home",
    "goal": "Hear and describe the same landmarks against different homes.",
    "stage": 9,
    "connection": "Maps and perception: changing your starting location changes routes and reference distances, not landmark identity.",
    "coordinate": [
      "In collection 4, Mi is point 3, chromatic offset 4. With Do as home, Mi is four semitones above home; with La as home, ascending cyclic distance to Mi is seven. The selected home changes the relationship, not the name Mi.",
      "Play a home tone, then the short melody Mi–Sol–Mi. Repeat with La as home. Listen for the different feeling of the same notes; a drone is a cue, not proof that a particular mode has been established."
    ],
    "conventional": [
      "In C major E is degree 3; with A as tonic in the same natural-minor collection, E is degree 5. Both are the same absolute class E. Tonic-relative intervals and degrees tell different aspects of the melody.",
      "Play C then E–G–E; repeat after A. Practice identifying the tonic separately from the absolute melody. Modal perception depends on emphasis, duration and context."
    ],
    "activity": "Use the home sound button, then play E–G–E; change home to A and repeat. Sing or trace instead if audio is unavailable.",
    "questions": [
      {
        "prompt": "With A as tonic in the C collection, E is which diatonic degree?",
        "options": [
          "3",
          "5",
          "7"
        ],
        "answer": 1,
        "why": "A B C D E: E is fifth in that ordering."
      },
      {
        "prompt": "Ascending cyclic distance from A to E is how many semitones?",
        "options": [
          "4",
          "5",
          "7"
        ],
        "answer": 2,
        "why": "A to E is seven semitones upward."
      },
      {
        "prompt": "Changing home from C to A while retaining E–G–E changes what?",
        "options": [
          "The absolute melody",
          "Its relationship to home",
          "The number of chromatic classes"
        ],
        "answer": 1,
        "why": "The melody stays, but its tonic-relative function changes."
      }
    ]
  },
  {
    "id": 10,
    "title": "Build chords inside the geography",
    "goal": "Construct diatonic triads from selectable roots without changing the modal center.",
    "stage": 10,
    "connection": "Geometry: repeated construction rules act on different starting points in a fixed space.",
    "coordinate": [
      "Choose Mi (3) as the construction root. Taking alternate foreground points gives 3–5–7, Mi–Sol–Ti. Choose La (6) next: 6–1–3, La–Do–Mi. Both constructions retain Mi as the same point.",
      "The local root-relative distances of both minor triads are 0,3,7. Those are measurements, not new permanent IDs. Chord root selection does not rename the planet or set its home."
    ],
    "conventional": [
      "Diatonic triads use alternate scale notes: E–G–B and A–C–E in the C collection. Both are minor because the root-to-third is three semitones and root-to-fifth is seven.",
      "In C major these are iii and vi; in A minor they are v and i (natural minor). Roman numerals are tonic-relative, chord symbols express root and quality, and shared E is still E."
    ],
    "activity": "Select E/Mi or A/La as root and play the generated diatonic triad. Compare their shared tone without changing home.",
    "questions": [
      {
        "prompt": "Which triad is built from E using alternate notes of C major?",
        "options": [
          "E–F–G",
          "E–G–B",
          "E–G♯–B"
        ],
        "answer": 1,
        "why": "The diatonic E triad uses E, G and B."
      },
      {
        "prompt": "Which tone is shared by E–G–B and A–C–E?",
        "options": [
          "G",
          "C",
          "E"
        ],
        "answer": 2,
        "why": "E belongs to both triads."
      },
      {
        "prompt": "What are the root-relative semitone offsets of A–C–E?",
        "options": [
          "0, 3, 7",
          "1, 3, 5",
          "0, 4, 7"
        ],
        "answer": 0,
        "why": "A to C is three semitones, A to E seven."
      }
    ]
  },
  {
    "id": 11,
    "title": "Voice leading: move without rebuilding",
    "goal": "Track common tones and signed registered movement between chords.",
    "stage": 11,
    "connection": "Optimization: compare paths using an explicit cost, such as total absolute semitone movement.",
    "coordinate": [
      "Keep the geography visible. Move E4–G4–B4 to E4–A4–C5. E stays; G rises two and B rises one. Total absolute movement is 3.",
      "The second chord is A minor in inversion. The pitch classes alone cannot specify voice-leading movement: retain register and voice correspondence. A shorter path is one possible objective, not the whole of musical expression."
    ],
    "conventional": [
      "Use common-tone retention and close-position voice leading. From Em (E4 G4 B4) to Am/E (E4 A4 C5), hold E and move the two upper voices by +2 and +1.",
      "Inversions, spelling and independent voice motion matter. Compare absolute semitone movements on a keyboard or pitch line; choose a musical goal beyond movement minimization if needed."
    ],
    "activity": "Play E4–G4–B4 and E4–A4–C5 on the line or sing individual voices. Identify what remains unchanged.",
    "questions": [
      {
        "prompt": "Which voice stays fixed in E4–G4–B4 → E4–A4–C5?",
        "options": [
          "E4",
          "G4",
          "B4"
        ],
        "answer": 0,
        "why": "The first voice retains E4."
      },
      {
        "prompt": "What is the sum of absolute movements for the stated voice correspondence?",
        "options": [
          "1",
          "3",
          "5"
        ],
        "answer": 1,
        "why": "0 + 2 + 1 = 3."
      },
      {
        "prompt": "Do unordered pitch-class sets alone specify exact registered voice-leading paths?",
        "options": [
          "Yes",
          "No"
        ],
        "answer": 1,
        "why": "Register and voice matching are needed."
      }
    ]
  },
  {
    "id": 12,
    "title": "Bridge to conventional language",
    "goal": "Translate pitch relationships to legacy names and explain where additional context is needed.",
    "stage": 12,
    "connection": "Language and computing: an encoding can preserve one kind of information while omitting another.",
    "coordinate": [
      "Keep the geography, then expose conventional readouts. Collection 4 with points 1–3–5 gives C–E–G; collection 6 gives D–F♯–A. In Ionian home these are I; in Aeolian home the same collection-root triad is III.",
      "A chord symbol does not specify every voicing or octave. F♯ and G♭ share a pitch class in equal temperament but can have different spelling and harmonic meaning. Translate with the context needed for the purpose."
    ],
    "conventional": [
      "Practice communicating through chord symbols, scale degrees, Roman numerals and pitch-class or MIDI numbers. C–E–G is C major; in C major it is I, in A natural minor it is III. Transpose it to D major: D–F♯–A.",
      "Chord symbols omit many voicing details; enharmonic spelling and tonal context add information. Use appropriate representations and translate among them instead of treating any one shorthand as complete."
    ],
    "activity": "Toggle conventional names and change collection. Construct the same major triad, then describe it using conventional chord names and Roman numerals.",
    "questions": [
      {
        "prompt": "C–E–G is what chord symbol?",
        "options": [
          "Cm",
          "C",
          "Cdim"
        ],
        "answer": 1,
        "why": "Its root is C, major third E, and perfect fifth G."
      },
      {
        "prompt": "In A natural minor, C major is which Roman numeral?",
        "options": [
          "I",
          "iii",
          "III"
        ],
        "answer": 2,
        "why": "C is the third degree and the triad is major."
      },
      {
        "prompt": "Does the symbol C major uniquely specify octave and voicing?",
        "options": [
          "Yes",
          "No"
        ],
        "answer": 1,
        "why": "Many registered realizations share the symbol."
      }
    ]
  }
];if(typeof module==="object"&&module.exports)module.exports=lessons;else root.MCLessons=lessons;})(globalThis);
