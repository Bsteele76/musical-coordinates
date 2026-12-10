"""v0.20 independently published SATB polyphony pilot.

The source is a printed public-domain J.S. Bach score (BWV269), manually
normalized from the online LilyPond source. The four voice sequences, onset,
duration and registered pitch are score-derived WITH the stated transformations;
velocity, channel, collection-context and construction-source tags are analyst
assignments. This is lossless ONLY over extracted ten-field performance events,
NOT a roundtrip to the complete source LilyPond score.

There is only ONE independently published work in this v0.20 pilot. A/B parts
are two sections of the SAME work; do not count them as independent sources.
"""
from __future__ import annotations

import json
import re
from dataclasses import replace
from pathlib import Path
from collections import Counter
from benchmark import registered_events_v0_16 as v16
from benchmark import voice_relative_reuse_v0_18 as v18
from benchmark import long_form_v0_19 as v19

FIXTURE=Path(__file__).with_name('published_polyphony_fixture_v0_20.json')
TICKS_PER_QUARTER=48
PITCH_CLASS={'do':0,'re':2,'mi':4,'fa':5,'fad':6,'sol':7,'la':9,'si':11}
SCORE_TOKEN=re.compile(r"(fad|sol|do|re|mi|fa|la|si)([',]*)(1|2|4|8|16|32)(\.)?(~)?\Z")
VOICE_ORDER=('Soprano','Alto','Tenor','Bass')
SCHEMES=(*v18.CODECS,'compact_json_absolute')


def source() -> dict:
    f=json.loads(FIXTURE.read_text(encoding='utf-8'))
    assert list(f['voices'])==list(VOICE_ORDER)
    assert f['ticks_per_quarter']==48
    return f


def normalize_voice(text:str, voice:str) -> list[tuple[int,int,int]]:
    """MIDI-like event stream for one written voice.

    'si' without apostrophe is B3, 'si,' is B2, 'sol'' is G4.
    This fixture has explicit denominators for every note. A trailing '~'
    merges the next matching adjacent attack into a single sounding note.
    """
    notes=[]
    onset=0
    tie=False
    for token in text.split():
        m=SCORE_TOKEN.fullmatch(token)
        if not m:raise ValueError(f'{voice} unsupported token {token!r}')
        name,octave,denom,dot,next_tie=m.groups()
        midi=(4+octave.count("'")-octave.count(','))*12+PITCH_CLASS[name]
        duration=48*4//int(denom)
        if dot:duration=duration*3//2
        if not (0<=midi<=127 and duration>0):raise ValueError('invalid pitch or duration')
        if tie:
            if not notes or notes[-1][2]!=midi or notes[-1][0]+notes[-1][1]!=onset:
                raise ValueError('tie must join adjacent identical pitches')
            tick,old_dur,old_pitch=notes[-1]
            notes[-1]=(tick,old_dur+duration,old_pitch)
        else:
            notes.append((onset,duration,midi))
        onset+=duration
        tie=bool(next_tie)
    if tie:raise ValueError('unfinished tie')
    return notes


def source_sections()->dict[str,dict[str,list[tuple[int,int,int]]]]:
    raw=source()['voices']
    out={section:{} for section in ('A','B')}
    for voice in VOICE_ORDER:
        for section in ('A','B'):
            out[section][voice]=normalize_voice(raw[voice][section],voice)
    for section in out:
        totals={v:max(t+d for t,d,_ in notes) for v,notes in out[section].items()}
        if len(set(totals.values()))!=1:
            raise ValueError(f'{section} voice duration disagreement {totals}')
    return out


def make_notes(section:str='full')->list[v16.NoteEvent]:
    if section not in ('A','B','full'): raise ValueError('invalid section')
    sections=source_sections()
    offset=0
    plain=[]
    for name in (('A','B') if section=='full' else (section,)):
        for voice,identity in zip(VOICE_ORDER,range(4)):
            for t,d,p in sections[name][voice]:
                plain.append((t+offset,identity,d,p))
        offset+=max(t+d for t,d,_ in sections[name]['Soprano'])
    plain.sort(key=lambda row:(row[0],row[1],row[3]))
    events=[v16.NoteEvent(i,t,d,v,v,85,p,7,1,1) for i,(t,v,d,p) in enumerate(plain)]
    v16.validate_passage(events)
    return events


def with_analyst_mode_pivots(events:list[v16.NoteEvent])->list[v16.NoteEvent]:
    """Artificial context-only changes, NEVER attributed to Bach."""
    return [replace(n,modal_center=(1,5,6,2)[(n.onset_tick//(48*3))%4]) for n in events]


def stats(events:list[v16.NoteEvent])->dict:
    encoded={}
    for codec in SCHEMES:
        text=v19.encode(events,codec)
        assert v19.decode(text,codec)==events,(codec,'lossless roundtrip failed')
        assert text==v19.encode(v19.decode(text,codec),codec)
        encoded[codec]=len(text)
    count=Counter(n.voice for n in events)
    overlaps=0
    for i,a in enumerate(events):
        if any(b.voice!=a.voice and a.onset_tick<b.onset_tick+b.duration_ticks and b.onset_tick<a.onset_tick+a.duration_ticks for b in events[i+1:]):overlaps+=1
    reused=v18.point_knowledge(events)['counts']
    return {'events':len(events),'voices':len(count),'events_per_voice':{VOICE_ORDER[k]:v for k,v in sorted(count.items())},
            'simultaneous_cross_voice_overlap_events':overlaps,
            'different_voice_same_pitch_onset_pairs':sum(1 for i,a in enumerate(events) for b in events[i+1:] if a.voice!=b.voice and a.onset_tick==b.onset_tick and a.midi_pitch==b.midi_pitch),
            'chars':encoded,
            'coordinates_voice_delta_savings_percent':round(100*(encoded['coordinate']-encoded['voice_delta_coordinate'])/encoded['coordinate'],3),
            'delta_absolute_vs_delta_coordinate_chars':encoded['voice_delta_absolute']-encoded['voice_delta_coordinate'],
            'point_lookups':reused}


def report()->dict:
    batches={name:make_notes(name) for name in ('A','B','full')}
    batches['full_with_analyst_modal_pivots']=with_analyst_mode_pivots(batches['full'])
    return {'version':'0.20','source_work_count':1,
      'source_type':'independently published four-part chorale; published LilyPond source manually normalized',
      'score_context_metadata':'key in source score; mode and construction source chosen for model; pivot case is artificial',
      'source_url':source()['source'],
      'limits':['not original MusicXML', 'not lossless for engraving, repeats, fermatas, or articulation',
         'only one independently published work in this pilot',
         'manual source transcription needs independent note-by-note audit'],
      'cases':{name:stats(events) for name,events in batches.items()}}

if __name__=='__main__':print(json.dumps(report(),indent=2))
