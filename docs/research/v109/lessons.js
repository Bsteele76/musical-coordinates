/* Classroom draft; shared source for student and teacher material. */
(function(root){const lessons=[
  {
    "id": 1,
    "title": "Signed movement",
    "subject": "Arithmetic",
    "minutes": 20,
    "level": "Introductory",
    "objective": "Add signed integers and distinguish a point from its displacement.",
    "script": "Draw a number line with zero in the middle. Start at Mi (4), travel seven gaps left and land at −3 (La). Say the starting landmark and the measured movement separately. Hear the two notes; the sound goes down, although La has a higher permanent continental address than Mi. Have students predict a new destination before moving the controls.",
    "barrier": "Letter names and tonic-relative scale degrees do not count uniform semitone gaps; E–F and F–G are each one letter step but span one and two semitones. A chromatic keyboard or semitone number line can repair that discrepancy.",
    "activity": "Students stand on a floor number line, call out a signed movement, then predict and hear the corresponding pitch movement.",
    "exercises": [
      [
        "Start at 4 and move −7. Where do you land, and how far did you travel?",
        "−3; 7 units; La."
      ],
      [
        "Start at −2 and move +5. What are the destination and signed displacement?",
        "3; +5; Ri."
      ]
    ],
    "transfer": "An elevator begins on level −2 and goes up 5 floors. Predict level 3 without music. Then reverse the problem.",
    "link": "../v103/",
    "independentTransfer": "An elevator begins on level −4 and goes up 7 floors. Where does it end?"
  },
  {
    "id": 2,
    "title": "Wrap a number line into a cycle",
    "subject": "Mathematics",
    "minutes": 25,
    "level": "Intermediate",
    "objective": "Separate Euclidean quotient and remainder from a registered position.",
    "script": "Draw twelve places around a clock. At 11, move +4 to registered 15: residue 3, quotient 1. Try −1: quotient −1 and residue 11. A full revolution returns to the same landmark but not the same octave. Explain that the clock is a view of the line, not a replacement for it.",
    "barrier": "Letter labels repeat every octave, so they cannot alone recover signed register or uniform distance. Conventional octave numbers, MIDI and pitch-class theory supply this information separately.",
    "activity": "Use a paper clock and a counter for completed revolutions; compare the cycle and the registered line before listening.",
    "exercises": [
      [
        "Start at 11 and move +4. Give registered coordinate, quotient, remainder.",
        "15, 1, 3."
      ],
      [
        "Express −13 as 12q+r, with 0 ≤ r < 12.",
        "q=−2, r=11; Ti."
      ]
    ],
    "transfer": "A circular buffer of length 12 has an unbounded write index −13. Which slot is used? Slot 11. Distinguish index from slot.",
    "link": "../v103/",
    "independentTransfer": "A circular buffer of length 12 has write index −14. Which slot is used?"
  },
  {
    "id": 3,
    "title": "Seven continents and five oceans",
    "subject": "Set theory",
    "minutes": 20,
    "level": "Introductory",
    "objective": "Recognize a partition, intersection, union and invariant cardinality.",
    "script": "Use the twelve permanent identities. Color seven first, then only five. The five ocean notes are the complementary major-pentatonic pattern from Fo. Rotate the alignment and count again: neither subset grows nor overlaps. Explain that a pitch muted on the map is not deleted.",
    "barrier": "A seven-letter scale and accidentals can obscure the five complementary pitch classes as a coherent set. Standard pitch-class sets can express the same complement once introduced.",
    "activity": "Give groups twelve tokens. Sort into two disjoint subsets, rotate every token by the same offset and check the partition.",
    "exercises": [
      [
        "How many pitch classes belong to both the seven and five foregrounds?",
        "0; the intersection is empty."
      ],
      [
        "Rotate both by two semitones. What is the size of their union?",
        "12; translation permutes the classes."
      ]
    ],
    "transfer": "Partition twelve numbered tiles into two groups. Apply the same cyclic shift to both; verify the union and intersection without music.",
    "link": "../v098/",
    "independentTransfer": "Partition twelve numbered tiles into two groups of seven and five. Apply a shift of three modulo 12 to both. Find their union and intersection sizes."
  },
  {
    "id": 4,
    "title": "A weighted coordinate grid",
    "subject": "Geometry",
    "minutes": 30,
    "level": "Intermediate",
    "objective": "Calculate a linear projection and distinguish grid addresses from projected pitches.",
    "script": "Mark (0,0). Right adds one semitone; down adds five. At (2,1) the projected coordinate is 7. At (−3,2) it is also 7: the two grid addresses differ but the registered pitch is the same. Move twelve units horizontally and distinguish pitch class from register.",
    "barrier": "Instrument-specific grids may change interval size at string boundaries (standard guitar tuning is an example); a weighted abstract grid states the rule independently. Conventional Tonnetz and other maps can also be defined explicitly.",
    "activity": "Trace two routes from (0,0) to (2,1). Count the same weighted displacement regardless of order; compare another grid point with the same projection.",
    "exercises": [
      [
        "Find p=x+5y at (2,1).",
        "7; Sol."
      ],
      [
        "Compare (−3,2) and (2,1). Are the addresses and projected pitches equal?",
        "Different addresses; both project to 7."
      ]
    ],
    "transfer": "On a weighted grid, east is +1 and south +5. Find two distinct addresses with output 6: e.g. (6,0) and (1,1).",
    "link": "../v095/#visual-views",
    "independentTransfer": "On a weighted grid east adds 1 and south adds 5. Find two distinct addresses giving output 8."
  },
  {
    "id": 5,
    "title": "Distance traveled versus displacement",
    "subject": "Geography",
    "minutes": 20,
    "level": "Introductory",
    "objective": "Distinguish total path length, signed displacement and direct distance.",
    "script": "Walk from zero seven units right and five left. The journey covers twelve units but ends at two. Listen to Do–Sol–Re. The same destination can be reached in one +2 move, yet the journeys differ. Our length counts absolute semitone differences; it is not physical meters or Euclidean grid length.",
    "barrier": "Scale-degree steps or pitch-class membership alone do not specify the registered path. Staff notation with register and explicit interval calculation can recover it.",
    "activity": "Students draw a route, count each leg separately, then compute the net change. Compare the sound of a direct route with the longer one.",
    "exercises": [
      [
        "Travel +7 then −5 from 0. Give distance and displacement.",
        "12 and +2."
      ],
      [
        "Travel +8 then −8. Give distance and displacement.",
        "16 and 0."
      ]
    ],
    "transfer": "A walker travels 7 meters east and 5 west along a straight road. Compute distance and displacement; explain why they differ.",
    "link": "../v107/",
    "independentTransfer": "Walk 9 meters east and 6 west. Compute total distance and signed displacement."
  },
  {
    "id": 6,
    "title": "Planet and stars",
    "subject": "Astronomy / reference frames",
    "minutes": 30,
    "level": "Intermediate",
    "objective": "Apply cyclic translation and identify a difference invariant under frame change.",
    "script": "Fix the outer twelve slots and rotate the inner landmark ring. Mi–Sol stays three semitones apart while absolute pitches change. Change home to La without rotating: the absolute realizations stay fixed, but distances from home change. The analogy is a rotating coordinate frame, not a physical model of celestial motion.",
    "barrier": "Movable-do and scale degrees can make the tonic a new labeling origin; absolute letter names encode a different frame. Explicit pitch-class translation allows either convention to express invariants.",
    "activity": "Use two paper disks with labels. Have one learner rotate alignment and another move the home marker; predict which readouts change.",
    "exercises": [
      [
        "At C alignment, Mi and Sol are classes 4 and 7. Rotate by +2: what changes?",
        "Absolute classes become 6 and 9; their difference remains +3."
      ],
      [
        "Keep alignment fixed and change home from Do to La. Does Mi change identity or absolute pitch?",
        "Neither; the home-relative measurement changes."
      ]
    ],
    "transfer": "Two labeled marks on a rotating dial are three slots apart. Rotate both by five slots and predict their cyclic separation.",
    "link": "../v100/",
    "independentTransfer": "Two marks on a twelve-slot dial are three slots apart. Rotate both five slots. What is their cyclic separation?"
  },
  {
    "id": 7,
    "title": "Frequency and octave ratios",
    "subject": "Physics",
    "minutes": 25,
    "level": "Intermediate",
    "objective": "Use the exponential frequency law and octave ratio in 12-tone equal temperament.",
    "script": "Begin at A4=440 Hz. One octave up doubles frequency; one down halves it. Each equal-tempered semitone multiplies by 2^(1/12). Equal semitone increments are equal logarithmic steps, not equal hertz increments. Listen at a comfortable volume; pitch perception and acoustics are broader than this simple model.",
    "barrier": "Conventional note names can denote frequency given a tuning and register, but do not by themselves express the uniform logarithmic coordinate. MIDI and frequency tables provide a bridge.",
    "activity": "Calculate octave frequencies before playback. Compare the frequency difference from 220 to 440 and 440 to 880 even though both are octaves.",
    "exercises": [
      [
        "A4 is 440 Hz. What are one octave lower and one higher?",
        "220 Hz and 880 Hz."
      ],
      [
        "What is the frequency multiplier for two octaves downward?",
        "1/4; e.g. 440 becomes 110 Hz."
      ]
    ],
    "transfer": "A quantity doubles each step; start at 440 and apply −2 steps. Explain why equal steps produce unequal additive differences.",
    "link": "../v105/",
    "independentTransfer": "A quantity starts at 320 and doubles each step. Apply −2 steps. Find the result."
  },
  {
    "id": 8,
    "title": "Translate and reflect a melody",
    "subject": "Algebra / geometry",
    "minutes": 25,
    "level": "Intermediate",
    "objective": "Apply p+k and 2c−p, and reason about invariant intervals.",
    "script": "Write Do–Mi–Sol as 0,4,7. Add 2 to every coordinate: 2,6,9. Reflect the original around 4: 8,4,1. Differences +4,+3 become −4,−3 under reflection. Distinguish reflection from reversing event order; time order has not changed.",
    "barrier": "Conventional spelling and interval quality can require additional decisions during transformations. A registered numeric representation gives the equal-tempered pitch operation directly; spelling can still carry harmonic meaning.",
    "activity": "Work in pairs: one predicts transformed values, the other checks visually and listens to both transformations.",
    "exercises": [
      [
        "Translate [0,4,7] by +2.",
        "[2,6,9]; signed differences +4,+3."
      ],
      [
        "Reflect [0,4,7] about 4.",
        "[8,4,1]; signed differences −4,−3."
      ]
    ],
    "transfer": "Translate and reflect three ordered points on a number line. Explain which transformation reverses the direction of every difference.",
    "link": "../v107/",
    "independentTransfer": "Translate [1,3,6] by +3; then separately reflect the original about 2. Compare signed differences."
  },
  {
    "id": 9,
    "title": "A timeline with a chosen origin",
    "subject": "History / arithmetic",
    "minutes": 25,
    "level": "Intermediate",
    "objective": "Convert BCE/CE year labels to a continuous arithmetic index without inventing a historical year zero.",
    "script": "The usual BCE/CE historical convention runs 2 BCE, 1 BCE, 1 CE, 2 CE. For arithmetic only, assign indices −1,0,1,2 respectively. From the start of 3 BCE to the start of 2 CE is four year boundaries. The origin is chosen, not a claim about the precise historical date of Jesus’s birth. Use matching month/day boundaries; the simple exercise ignores calendar reforms.",
    "barrier": "This is an analogy between ordered measurement systems, not a claim that conventional music cannot teach history. Repeating note letters alone do not give an indefinite registered axis; the coordinate line provides a reusable example of signed indexing.",
    "activity": "Place four year-label cards on a number line and compare elapsed boundaries with counting the labeled years inclusively. Optional musical sonification maps chosen indices to notes, not dates to real frequencies.",
    "exercises": [
      [
        "Index 3 BCE and 2 CE with 1 BCE=0. How many year boundaries separate corresponding starts?",
        "−2 and +2; 4."
      ],
      [
        "From the beginning of 1 BCE to the beginning of 1 CE, how many years elapse in this simplified model?",
        "1 year; there is no year zero in the historical labels."
      ]
    ],
    "transfer": "Compute elapsed years from the start of 5 BCE to 3 CE: indices −4 and 3, difference 7. Distinguish numbering convention from events.",
    "link": "../v088/",
    "independentTransfer": "Find elapsed years from the start of 5 BCE to the start of 3 CE using the 1 BCE = 0 index."
  },
  {
    "id": 10,
    "title": "Translate without losing meaning",
    "subject": "Language / English",
    "minutes": 25,
    "level": "Intermediate",
    "objective": "Distinguish identity, derived scale degree, absolute spelling and context.",
    "script": "Use Mi, permanent point 3, at C alignment. With Do home, its derived scale degree is 3; with La home, its degree is 5, while Mi remains E. Change alignment to D: Mi sounds as F-sharp. Explain why a label can carry context: enharmonic F-sharp and G-flat sound alike in 12-EDO but can communicate different musical functions. No claim of total semantic equivalence.",
    "barrier": "Conventional labels can encode harmonic function and spelling, but the translator needs context. Stable identities and explicit alignment reduce repeated reinterpretation for pitch-only tasks; full notation may contain additional information.",
    "activity": "Ask one learner to state a relative point, another to report absolute realization using the shared alignment, and another to derive its scale degree from home.",
    "exercises": [
      [
        "At C alignment with La home, what are Mi’s permanent identity, absolute class and derived degree?",
        "Point 3; E (class 4); degree 5."
      ],
      [
        "Change to D alignment, retaining La home. What changes?",
        "Mi becomes F-sharp/G-flat (class 6); permanent identity and derived degree 5 stay."
      ]
    ],
    "transfer": "Translate a word or symbol whose meaning depends on context; list which contextual information must accompany it. Compare with the explicit musical alignment.",
    "link": "../v088/",
    "independentTransfer": "Give an example of a word with two meanings. What context would a translator need to distinguish them?"
  },
  {
    "id": 11,
    "title": "Generate rather than memorize",
    "subject": "Computer science",
    "minutes": 30,
    "level": "Intermediate",
    "objective": "Interpret a bounded generative algorithm, input parameters and output list.",
    "script": "Use the established chord grammar: i,d,p,y,x,a,n name the seven roots. A numeric suffix counts stacking jumps, not note count. For i3, start at Do and move two continental steps three times: 0,4,7,11. For x3: 7,11,14,17. Explain that the program is distinct from the output and a different program may yield the same sounding set.",
    "barrier": "Conventional chord symbols can be parsed computationally and convey useful quality information. This particular grammar exposes a common construction rule over stable roots instead of requiring separate root-specific tables.",
    "activity": "Write pseudocode for a loop from j=0 through jumps. Compute the extended scale index, retaining octaves. Compare against the interactive result.",
    "exercises": [
      [
        "How many occurrences does i3 generate and what are they?",
        "4: [0,4,7,11]."
      ],
      [
        "Generate x3, counting two continental steps per jump.",
        "[7,11,14,17]; four occurrences."
      ]
    ],
    "transfer": "Generate every other item in a circular seven-element array with a separate wrap counter; compare generated versus cached results.",
    "link": "../v108/",
    "independentTransfer": "Generate every other index in a seven-slot circular array starting at index 1. List four indices and their wrap counts."
  },
  {
    "id": 12,
    "title": "Measure coordinated movement",
    "subject": "Optimization",
    "minutes": 30,
    "level": "Advanced",
    "objective": "Compare registered voice assignments using total absolute movement and a bounded search.",
    "script": "Start with Do harmony [0,4,7]. Compare Fa root position [5,9,12] with its lower second inversion [0,5,9]. Pair sorted voices: total 15 versus 3. The latter is 80% less for this measure; that does not establish a better artistic result. Equal voice counts and a fixed register window are assumptions.",
    "barrier": "Conventional harmony and voice-leading theory already study these relationships. The coordinate architecture makes the same numerical objective accessible from the familiar registered landscape; other pitch representations can tie.",
    "activity": "Assign three students to voices. Let them move to the two destination voicings. Sum absolute moves. Then search octave shifts of each destination within the stated bounds.",
    "exercises": [
      [
        "Compute sorted-pair movement [0,4,7] → [5,9,12].",
        "5+5+5=15 semitones."
      ],
      [
        "Compare [0,4,7] → [0,5,9]. What is the movement and percent reduction from 15?",
        "0+1+2=3; 80% reduction; one stationary voice."
      ]
    ],
    "transfer": "Assign three workers at positions [0,4,7] to destinations [0,5,9] on a line. Compare total travel for different pairings, subject to equal counts.",
    "link": "../v108/",
    "independentTransfer": "Pair workers at positions [0,4,7] to destinations [0,5,9]. Compare total movement for sorted pairing and one other assignment."
  }
];if(typeof module==="object"&&module.exports)module.exports=lessons;else root.MCInterdisciplinaryLessons=lessons;})(globalThis);
