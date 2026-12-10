"""Musical Coordinates v0.21: multi-score pilot, with disclosed limitations.

Uses ONE existing manually normalized SATB score (v0.20) and TWO additional
short, independently published printed-score pilot transcriptions, NOT
verified note-for-note against the original PDF. The source works differ in
voice count (2 or 4), pitch centers, structure, and register distribution.

The exact preservation claim is over modeled ten-field NOTE EVENTS, not over
MusicXML, the engraving itself, historical performance, or composer intent.
"""
from __future__ import annotations
import json
from dataclasses import replace
from collections import Counter
from pathlib import Path
from benchmark import published_polyphony_v0_20 as v20
from benchmark import registered_events_v0_16 as v16
from benchmark import long_form_v0_19 as v19

FIXTURE = Path(__file__).with_name('polyphonic_corpus_v0_21.json')
CODECS = v20.SCHEMES


def source_manifest()->dict:
    data=json.loads(FIXTURE.read_text(encoding='utf-8'))
    if data['version']!='0.21' or len(data['new_pilots'])!=2:
        raise ValueError('unexpected source manifest')
    return data


def new_pilot_events(key:str)->list[v16.NoteEvent]:
    score=source_manifest()['new_pilots'].get(key)
    if score is None: raise ValueError('unknown score id')
    if score['source_kind'].find('NOT independently note-audited') == -1:
        raise ValueError('transcription audit warning missing')
    raw=[]
    for voice,(name,lines) in enumerate(score['voices'].items()):
        for onset,duration,pitch in lines:
            if not all(type(x) is int for x in (onset,duration,pitch)):
                raise ValueError('noninteger event')
            raw.append((onset,voice,duration,pitch))
    if not raw: raise ValueError('no events')
    raw.sort(key=lambda x:(x[0],x[1],x[3]))
    events=[v16.NoteEvent(i,t,d,v,v,85,p,score['collection_pc'],score['modal_center'],1)
            for i,(t,v,d,p) in enumerate(raw)]
    v16.validate_passage(events)
    return events


def scores()->dict[str,list[v16.NoteEvent]]:
    pieces={'bwv269_four_part_full':v20.make_notes('full')}
    pieces.update({name:new_pilot_events(name) for name in source_manifest()['new_pilots']})
    return pieces


def independent_work_ids()->tuple[str,...]:
    return tuple(scores())


def change_centers_for_stress(notes:list[v16.NoteEvent])->list[v16.NoteEvent]:
    """Analyst-made context pivots, not an historical claim."""
    shifted=[replace(n,modal_center=(1,5,6,2,3,4,7)[(n.onset_tick//48)%7]) for n in notes]
    v16.validate_passage(shifted)
    return shifted


def stats(notes:list[v16.NoteEvent])->dict:
    v16.validate_passage(notes)
    chars={}
    for codec in CODECS:
        encoding=v19.encode(notes,codec)
        assert v19.decode(encoding,codec)==notes,(codec,'roundtrip')
        assert v19.encode(v19.decode(encoding,codec),codec)==encoding
        chars[codec]=len(encoding)
    counts=Counter(n.voice for n in notes)
    note_pairs=0
    for i,a in enumerate(notes):
        for b in notes[i+1:]:
            if a.voice!=b.voice and a.onset_tick < b.onset_tick+b.duration_ticks and b.onset_tick < a.onset_tick+a.duration_ticks:
                note_pairs+=1
    savings=100*(chars['coordinate']-chars['voice_delta_coordinate'])/chars['coordinate']
    return {
        'events':len(notes),'voices':len(counts),
        'duration_ticks':max(n.onset_tick+n.duration_ticks for n in notes),
        'cross_voice_overlap_pairs':note_pairs,
        'midi_pitch_classes':len({n.midi_pitch%12 for n in notes}),
        'chromatic_outsiders':sum(1 for n in notes if (n.midi_pitch-n.collection)%12 not in (0,2,4,5,7,9,11)),
        'chars':chars,
        'coordinate_delta_savings_percent':round(savings,3),
        'optimized_absolute_delta_advantage_chars':chars['voice_delta_coordinate']-chars['voice_delta_absolute']
    }


def report()->dict:
    cases=scores()
    results={name:stats(notes) for name,notes in cases.items()}
    overall={codec:sum(case['chars'][codec] for case in results.values()) for codec in CODECS}
    computed={name:stats(change_centers_for_stress(notes)) for name,notes in cases.items()}
    return {
        'version':'0.21',
        'work_count':3,
        'new_source_scores':list(source_manifest()['new_pilots']),
        'voice_counts':{name:results[name]['voices'] for name in results},
        'score_derived_model_note_events':sum(r['events'] for r in results.values()),
        'per_work':results,
        'totals':overall,
        'analyst_modal_pivot_stress_cases':computed,
        'limitations':[
            'Two new short PDF-based transcriptions await external note-by-note audit and may contain transcription errors.',
            'v0.20 BWV269 transcription has not been independently note-audited either.',
            'BWV510 is two independent staves, not an SATB arrangement; BWV347 and BWV269 use four voices.',
            'The modeled score events omit rests, ornamentation, voices-as-engraved distinctions, fermatas, repeat structure, notation spelling, tempo, and articulation.',
            'Channels, velocities, modal centers, source perspectives, and note identifiers are analytical metadata, not authored historical evidence.',
            'The modal-pivot stress cases were created by this study; do not count them as new score sources.',
            'MIDI-style in this test refers to ASCII MIDI pitch-number text; not the binary Standard MIDI File container.',
            'All codings round-trip the same ten numeric fields, but not every aspect of the source score.',
            'Comparisons are not against fully optimized MusicXML, MIDI, entropy coders, or adaptive compressors.',
            'The three works are all Bach chorale settings, so the sample is not genre-diverse.',
            'No human learning superiority or unique compression advantage is established.',
            'Lean proofs address typed-event transformations and structural invariants, not manual transcription correctness.'
        ],
        'lean_status':'proof candidate; must compile in GitHub to count as verified'
    }

if __name__=='__main__':print(json.dumps(report(),indent=2))
