"""v0.19 — long-form passage benchmark, all ten fields preserved.

The three ABC melody sources were previously sampled in v0.15. Their pitch
classes and onset/duration ticks are frozen in a separate audited JSON fixture.
Register placement, chords' realized voices, velocities, channels and source
perspectives are AUTHOR/ANALYST-SUPPLIED, not present in the melody-only ABC.

The corpus includes short score-informed arrangements and repeated/transposed
stress cases. No stress case is claimed to be a new real musical composition.
Six v0.16/v0.18 text codecs share identical fields and the same independent
frame inheritance. Compact JSON is an additional full-information baseline.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import replace
from functools import lru_cache
from pathlib import Path

from benchmark import registered_events_v0_16 as v16
from benchmark import voice_relative_reuse_v0_18 as v18

FIXTURE = Path(__file__).with_name('long_form_score_fixtures_v0_19.json')
SCHEME_NAMES = (*v18.CODECS, 'compact_json_absolute')
SCALE_SIZES = (128, 256, 512, 1024, 2048)
HARMONY_RE = re.compile(r'([A-G])([#b]?)(m7|maj7|m|7)?\Z')
PC_BASE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
INTERVALS = {
    None: (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 7, 10),
    'm7': (0, 3, 7, 10), 'maj7': (0, 4, 7, 11),
}


@lru_cache(maxsize=1)
def source_fixtures() -> dict:
    data = json.loads(FIXTURE.read_text())
    scores = data['scores']
    if set(scores) != {'ode_to_joy_16_bars', 'amazing_grace_16_bars', 'greensleeves_8_bars'}:
        raise ValueError('unexpected source fixture inventory')
    for score in scores.values():
        if len(score['notes']) == 0 or len(score['bars']) == 0:
            raise ValueError('empty source fixture')
        if any(pc not in range(12) or dur <= 0 or tick < 0 for tick, dur, pc in score['notes']):
            raise ValueError('malformed source notes')
    return scores


def register_melody(notes: list[list[int]], first_pitch: int) -> list[int]:
    """Revoice the supplied pitch classes near a chosen reference register.

    Deliberate analytical realization: does NOT claim historical ABC octaves.
    The tie rule chooses the lower octave and is deterministic.
    """
    if not notes:
        raise ValueError('empty melody')
    previous = first_pitch
    result = []
    for i, (_, _, pc) in enumerate(notes):
        allowed = [p for p in range(48, 85) if p % 12 == pc]
        pitch = min(allowed, key=lambda p: (abs(p - previous), p))
        result.append(pitch)
        previous = pitch
    return result


def harmony_pcs(symbol: str) -> tuple[int, tuple[int, ...]]:
    match = HARMONY_RE.fullmatch(symbol)
    if match is None:
        raise ValueError('unrecognized chord annotation')
    letter, accidental, quality = match.groups()
    root = (PC_BASE[letter] + {'':0, '#':1,'b':-1}[accidental]) % 12
    return root, tuple((root + i) % 12 for i in INTERVALS[quality])


def _low_near(pc: int, around: int, low: int, high: int) -> int:
    allowed = [p for p in range(low, high + 1) if p % 12 == pc]
    if not allowed:
        raise AssertionError('register band lacks this pitch class')
    return min(allowed, key=lambda p: (abs(p - around), p))


def score_informed_arrangement(score_key: str) -> list[v16.NoteEvent]:
    """Score-derived monophonic melody + explicitly synthesized backing voices.

    Actual chord tags of two sources determine harmony *classes*. For Ode to
    Joy, even the chord choices are authored. All realizations/voicings are
    composed for this experiment; never present these as scored counterpoint.
    """
    fixture = source_fixtures()[score_key]
    first = {'ode_to_joy_16_bars':66, 'amazing_grace_16_bars':62,
             'greensleeves_8_bars':69}[score_key]
    pitches = register_melody(fixture['notes'], first)
    collection, modal = fixture['collection'], fixture['modal']
    raw: list[v16.NoteEvent] = []
    for (tick, duration, _pc), pitch in zip(fixture['notes'], pitches, strict=True):
        raw.append(v16.NoteEvent(0, tick, duration, 0, 0, 100,
                                 pitch, collection, modal, 1))
    tags = fixture['chord_tags']
    if not tags:
        # Authored example backing harmony for the score-derived D melody.
        # One chord at each printed bar onset; no source chord tags are implied.
        chord_names = ('D','A','G','D','D','A','G','D',
                       'G','D','A','D','D','A','G','D')
        tags = [(bar[0], chord_names[i % len(chord_names)])
                for i, bar in enumerate(fixture['bars'])]
    end_tick = max(t + dur for t, dur in fixture['bars'])
    for j, (tick, symbol) in enumerate(tags):
        end = tags[j + 1][0] if j + 1 < len(tags) else end_tick
        if end <= tick:
            raise ValueError('invalid chord span in frozen source')
        root, pcs = harmony_pcs(symbol)
        # Explicitly authored voicing: root in voice 1, upper chord tones in
        # voices 2..4. Seventh is present only for seventh-chord tags.
        locations = [(1, _low_near(root, 45, 36, 59))]
        for idx, pc in enumerate(pcs[1:], start=2):
            locations.append((idx, _low_near(pc, 60 + 4*(idx-2), 55, 83)))
        for voice, pitch in locations:
            raw.append(v16.NoteEvent(0, tick, end - tick, voice, voice % 16,
                                     76 + voice, pitch, collection, modal,
                                     min(voice, 7)))
    raw.sort(key=lambda n: (n.onset_tick, n.voice, n.midi_pitch))
    out = [replace(note, note_id=i) for i, note in enumerate(raw)]
    v16.validate_passage(out)
    return out


def repeated_transposed_stress(base: list[v16.NoteEvent], size: int) -> list[v16.NoteEvent]:
    """Controlled larger workload, not an independently transcribed score.

    Repeats a score-informed arrangement with known transpositions and analyst
    modal pivots. Both authors' frame tags are metadata, not inferred sound.
    Unique note IDs and exact interleaving/overlap are retained.
    """
    if size <= 0:
        raise ValueError('size must be positive')
    v16.validate_passage(base)
    period = max(n.onset_tick + n.duration_ticks for n in base) + 24
    transpositions = (0, 2, -2, 5, 0, 7, -5, 0)
    modal_centers = (1, 5, 6, 2, 4, 3, 7, 6)
    raw = []
    rep = 0
    while len(raw) < size:
        trans = transpositions[rep % len(transpositions)]
        home = modal_centers[rep % len(modal_centers)]
        for note in base:
            pitch = note.midi_pitch + trans
            if not 0 <= pitch <= 127:
                raise ValueError('stress transposition outside MIDI range')
            raw.append(replace(note, onset_tick=note.onset_tick+rep*period,
                               midi_pitch=pitch,
                               collection=(note.collection+trans)%12,
                               modal_center=home))
            if len(raw) == size:
                break
        rep += 1
    raw.sort(key=lambda n: (n.onset_tick,n.voice,n.midi_pitch))
    out = [replace(note, note_id=i) for i, note in enumerate(raw)]
    v16.validate_passage(out)
    return out


def corpus() -> dict[str, list[v16.NoteEvent]]:
    pieces = {k:score_informed_arrangement(k) for k in source_fixtures()}
    seed = pieces['amazing_grace_16_bars']
    for length in SCALE_SIZES:
        pieces[f'controlled_repeated_arrangement_{length:04d}'] = repeated_transposed_stress(seed,length)
    return pieces


def encode_json(events: list[v16.NoteEvent]) -> str:
    v16.validate_passage(events)
    items = [[n.note_id,n.onset_tick,n.duration_ticks,n.voice,n.channel,
              n.velocity,n.midi_pitch,n.collection,n.modal_center,n.source_point]
             for n in events]
    return json.dumps(items,separators=(',',':'),ensure_ascii=True)


def decode_json(stream: str) -> list[v16.NoteEvent]:
    if not isinstance(stream,str):
        raise ValueError('JSON stream must be text')
    try:
        decoded = json.loads(stream)
    except (json.JSONDecodeError,TypeError) as err:
        raise ValueError('invalid JSON') from err
    if not isinstance(decoded,list):
        raise ValueError('JSON root must be an array')
    result = []
    for row in decoded:
        if not isinstance(row,list) or len(row)!=10:
            raise ValueError('expected exactly ten event fields')
        result.append(v16.NoteEvent(*row[:6], row[6], row[7], row[8], row[9]))
    v16.validate_passage(result)
    if encode_json(result) != stream:
        raise ValueError('noncanonical JSON stream')
    return result


def encode(notes: list[v16.NoteEvent], scheme: str) -> str:
    if scheme == 'compact_json_absolute':
        return encode_json(notes)
    return v18.encode(notes,scheme)


def decode(stream: str, scheme: str) -> list[v16.NoteEvent]:
    if scheme == 'compact_json_absolute':
        return decode_json(stream)
    return v18.decode(stream,scheme)


def _frame_changes(notes: list[v16.NoteEvent]) -> dict[str,int]:
    previous = None
    changes = Counter()
    for n in notes:
        now = (n.collection,n.modal_center)
        if previous is None:
            changes['first']+=1
        elif now==previous:
            changes['unchanged']+=1
        elif now[0]==previous[0]:
            changes['modal_only']+=1
        elif now[1]==previous[1]:
            changes['collection_only']+=1
        else:
            changes['both']+=1
        previous=now
    return dict(changes)


def _round(numerator: int, denom: int) -> float:
    return round(100*numerator/denom,3) if denom else 0.0


def analyze_case(name: str, notes: list[v16.NoteEvent]) -> dict:
    counts = {}
    for codec in SCHEME_NAMES:
        encoded=encode(notes,codec)
        if decode(encoded,codec)!=notes:
            raise AssertionError(f'inexact round trip for {name}: {codec}')
        counts[codec]=len(encoded)
        if len(encoded.encode('utf-8')) != len(encoded):
            raise AssertionError('the benchmark is ASCII, byte and char counts must agree')
    reuse=v18.point_knowledge(notes)['counts']
    return {
        'events':len(notes), 'duration_ticks':max(n.onset_tick+n.duration_ticks for n in notes),
        'voices':len({n.voice for n in notes}),
        'frame_changes':_frame_changes(notes), 'char_counts':counts,
        'coord_voice_delta_savings_vs_own_base_percent':_round(counts['coordinate']-counts['voice_delta_coordinate'],counts['coordinate']),
        'abs_voice_delta_savings_vs_own_base_percent':_round(counts['absolute_midi']-counts['voice_delta_absolute'],counts['absolute_midi']),
        'coordinate_delta_minus_optimized_absolute_delta':counts['voice_delta_coordinate']-counts['voice_delta_absolute'],
        'point_knowledge_counts':reuse,
    }


def report() -> dict:
    examples=corpus()
    cases={name:analyze_case(name,events) for name,events in examples.items()}
    actual_names=[x for x in cases if not x.startswith('controlled_')]
    total={scheme:sum(cases[n]['char_counts'][scheme] for n in actual_names) for scheme in SCHEME_NAMES}
    alltotal={scheme:sum(c['char_counts'][scheme] for c in cases.values()) for scheme in SCHEME_NAMES}
    return {
        'version':'0.19 research candidate',
        'semantics':'ten exact v0.16 registered note fields; analytical frames and source tags explicitly supplied',
        'source_examples':actual_names,
        'source_notes':'Score-derived single melodies plus authored multi-voice realizations; NONE is a verified original polyphonic score.',
        'events_in_three_score_informed_arrangements':sum(cases[n]['events'] for n in actual_names),
        'events_in_controlled_stress_cases':sum(c['events'] for n,c in cases.items() if n.startswith('controlled_')),
        'total_event_instances':sum(c['events'] for c in cases.values()),
        'score_informed_totals':total,'all_case_totals':alltotal,
        'score_informed_coordinate_savings_percent':_round(total['coordinate']-total['voice_delta_coordinate'],total['coordinate']),
        'score_informed_absolute_savings_percent':_round(total['absolute_midi']-total['voice_delta_absolute'],total['absolute_midi']),
        'cases':cases,
        'limitations':[
            'The source melodies were already transcribed and excerpted in v0.15; pitch-class/tick snapshots are copied from its parser. Exact original octave, articulation and dynamics are NOT reconstructed.',
            'Every accompaniment voice/voicing and all modal source tags are authored analytical choices, not score evidence of performance or composer intention.',
            'Scaling cases are constructed repetitions and transpositions of the Amazing Grace arrangement, not independent real compositions or samples.',
            'Character counts concern reversible ASCII text encodings of the same ten modeled note fields. This is not a benchmark against semantically equivalent Standard MIDI Files or MusicXML.',
            'The compact JSON baseline uses a documented ordered ten-field numeric tuple; it is not presumed to be an optimized production interchange format.',
            'A note belongs to its previously ONSET-ordered event in the same voice for pitch deltas, including notes that overlap.',
            'An optimized conventional relative system may reuse the same stable underlying map; modal home relabeling is not unavoidable.',
            'No conclusions about human learning efficiency, real-audio mode detection, or general notation superiority follow from these results.',
            'Lean proves mathematical properties of typed voice streams and stable locations, not that scores were entered correctly or Python codec byte counts.'
        ],
        'lean_status':'new proof candidates; GitHub Actions required for compilation'
    }


if __name__=='__main__':
    print(json.dumps(report(),indent=2))
