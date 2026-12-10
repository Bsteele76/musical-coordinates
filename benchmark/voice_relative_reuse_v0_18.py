"""v0.18 -- exact registered event stream with per-voice signed pitch differences.

An extension of the v0.16 canonical inherited-frame text grammar. It retains
all ten modeled note-event fields, including author/analyst source tags and
note identity; the only substituted field is the final MIDI/coordinate pitch.
Comparators are permitted the SAME frame inheritance and delta optimization.

The previous pitch for a voice is its previous event in the canonical ordered
stream, even if its notes overlap. It is NOT the most recently ending note.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Iterable

from benchmark import registered_events_v0_16 as v16
from benchmark import modal_address_reuse_v0_17 as v17

CODECS = ('absolute_midi','coordinate','modal_relative',
          'voice_delta_absolute','voice_delta_coordinate','voice_delta_modal_relative')
DELTA_TO_BASE = {'voice_delta_absolute':'absolute_midi',
                 'voice_delta_coordinate':'coordinate',
                 'voice_delta_modal_relative':'modal_relative'}
POS_DELTA = re.compile(r'\+[1-9][0-9]*\Z')
NEG_DELTA = re.compile(r'-[1-9][0-9]*\Z')


def demo_passages() -> dict[str,list[v16.NoteEvent]]:
    cases = v16.sample_passages()
    # Two independent authored voices. Several notes repeat across home
    # changes within the SAME C collection; one collection switch is real.
    pivot=[]
    ids=200
    for tick,modal,collection,root in (
        (0,1,0,60),(24,5,0,60),(48,6,0,60),(72,2,0,62),
        (96,5,0,62),(120,6,0,60),(144,1,0,64),(168,3,0,64),
        (192,4,0,65),(216,5,0,67),(240,1,2,66),(264,6,2,66),
    ):
        for voice,pitch,source in ((0,root,1),(1,max(0,root-12),4)):
            pivot.append(v16.NoteEvent(ids,tick,36,voice,voice,90, pitch,
                                        collection,modal,source))
            ids+=1
    pivot.sort(key=lambda n:(n.onset_tick,n.note_id))
    cases['authored_modal_pivots_two_voices']=pivot

    steps=[]
    pitch_a=60
    pitch_b=48
    for t in range(32):
        if t % 5 == 0:
            pitch_a += 0
        else:
            pitch_a += (1 if t%2 else -1)
        pitch_b += 0 if t%3 else 2
        for voice,pitch in ((0,pitch_a),(1,pitch_b)):
            steps.append(v16.NoteEvent(500+t*2+voice,t*12,20,voice,voice,82+voice*10,
                                       pitch,0,(1,6,5,2)[t%4],1+voice))
    steps.sort(key=lambda n:(n.onset_tick,n.note_id))
    cases['authored_stepwise_two_voices']=steps
    for events in cases.values():
        v16.validate_passage(events)
    return cases


def _delta_token(previous: int, pitch: int) -> str:
    d=pitch-previous
    return '=' if d==0 else ('+'+str(d) if d>0 else str(d))


def _prefer_token(direct: str, prev: int|None, pitch: int) -> str:
    """Choose fewer ASCII chars; choose delta if tied. Canonical rule."""
    if prev is None:
        return direct
    d=_delta_token(prev,pitch)
    return d if len(d) <= len(direct) else direct


def encode(events: list[v16.NoteEvent], codec: str) -> str:
    if codec not in CODECS:
        raise ValueError('unsupported codec')
    if codec in v16.SCHEMES:
        return v16.encode_passage(events,codec)
    base=DELTA_TO_BASE[codec]
    source_lines=v16.encode_passage(events,base).split('\n')
    previous={}
    encoded=[]
    for event,line in zip(events,source_lines,strict=True):
        prefix,direct = line.rsplit(',',1)
        token=_prefer_token(direct,previous.get(event.voice),event.midi_pitch)
        encoded.append(prefix+','+token)
        previous[event.voice]=event.midi_pitch
    return '\n'.join(encoded)


def decode(stream: str, codec: str) -> list[v16.NoteEvent]:
    if codec not in CODECS:
        raise ValueError('unsupported codec')
    if codec in v16.SCHEMES:
        return v16.decode_passage(stream,codec)
    if not isinstance(stream,str) or not stream or '\r' in stream:
        raise ValueError('empty or noncanonical voice-relative stream')
    base=DELTA_TO_BASE[codec]
    prior_voice={}
    expanded=[]
    previous_frame=None
    for line in stream.split('\n'):
        parsed=v16.EVENT_RE.fullmatch(line)
        if not parsed:
            raise ValueError('invalid event syntax')
        frame=v16.PREFIX_RE.fullmatch(parsed['frame'])
        if not frame:
            raise ValueError('invalid frame declaration')
        c,m=frame['c'],frame['m']
        if previous_frame is None and (c is None or m is None):
            raise ValueError('the initial frame must be complete')
        clock=int(c) if c is not None else previous_frame[0]
        modal=int(m) if m is not None else previous_frame[1]
        body=v16.BODY_RE.fullmatch(parsed['body'])
        if body is None:
            raise ValueError('invalid event body')
        voice=int(body['voice'])
        token=body['pitch']
        prev=prior_voice.get(voice)
        if token=='=' or POS_DELTA.fullmatch(token) or NEG_DELTA.fullmatch(token):
            if prev is None:
                raise ValueError('a voice must be seeded before its first delta')
            diff=0 if token=='=' else int(token)
            pitch=prev+diff
            if not 0 <= pitch <= 127:
                raise ValueError('decoded delta pitch out of MIDI range')
            if base=='absolute_midi':
                direct=str(pitch)
            else:
                collection=v16.CLOCK_PCS[clock-1]
                anchor=collection if base=='coordinate' else (collection+v16.MODE_OFFSETS[modal-1])%12
                direct=f'{pitch//12}.{((pitch%12)-anchor)%12}'
        else:
            direct=token
            if base=='absolute_midi':
                if re.fullmatch(v16.NUM, direct) is None:
                    raise ValueError('invalid absolute pitch')
                pitch=int(direct)
            else:
                reg=v16.REG_RE.fullmatch(direct)
                if not reg:
                    raise ValueError('invalid registered coordinate')
                offset=int(reg['local'])
                if offset>=12:
                    raise ValueError('local offset must be a pitch class')
                collection=v16.CLOCK_PCS[clock-1]
                anchor=collection if base=='coordinate' else (collection+v16.MODE_OFFSETS[modal-1])%12
                pitch=12*int(reg['register'])+(anchor+offset)%12
            if not 0 <= pitch <= 127:
                raise ValueError('decoded direct pitch out of MIDI range')
        expanded.append(line[:line.rfind(',')+1]+direct)
        prior_voice[voice]=pitch
        previous_frame=(clock,modal)
    result=v16.decode_passage('\n'.join(expanded),base)
    if encode(result,codec)!=stream:
        raise ValueError('noncanonical or nonminimal voice-relative token')
    return result


def point_knowledge(events: list[v16.NoteEvent]) -> dict:
    """Shared-parent diatonic lookup, NOT claiming to infer source_point.

    Notes chromatic to the parent are counted as unclassified rather than
    incorrectly assigned to one of the seven diatonic points.
    """
    v16.validate_passage(events)
    counts=Counter()
    examples=[]
    prior_fixed={}  # (collection, midi_pitch) -> (point, last center)
    for n in events:
        pc_offset=((n.midi_pitch % 12)-n.collection)%12
        if pc_offset not in v17.PARENT:
            counts['chromatic_outsiders']+=1
            continue
        point=v17.PARENT.index(pc_offset)
        degree=v17.degree_from_point(point,n.modal_center-1)
        expected=(point,v17.QUALITIES[point])
        assert v17.by_permanent_point(n.modal_center-1,point)==expected
        assert v17.by_ordinal_table(n.modal_center-1,degree)==expected
        assert v17.by_optimized_shared_map(n.modal_center-1,degree)==expected
        assert v17.by_major_minor_patch(n.modal_center-1,degree)==expected
        counts['diatonic_point_lookups']+=1
        counts['permanent_point_to_degree_conversions_if_ordinal_table']=1+counts.get('permanent_point_to_degree_conversions_if_ordinal_table',0)
        prior_key=(n.collection,n.midi_pitch)
        if prior_key in prior_fixed:
            former,center=prior_fixed[prior_key]
            if center != n.modal_center:
                assert former==point
                counts['same_note_collection_different_center_reuses']+=1
                if len(examples)<5:
                    examples.append({'note_id':n.note_id,'midi_pitch':n.midi_pitch,
                                     'previous_center':center,'new_center':n.modal_center,
                                     'stable_point':point+1})
        prior_fixed[prior_key]=(point,n.modal_center)
    counts['optimized_conventional_shared_map_ties']=counts['diatonic_point_lookups']
    return {'counts':dict(counts),'examples':examples}


def _token_stats(encoded: str) -> dict:
    tokens=[line.rsplit(',',1)[-1] for line in encoded.split('\n')]
    return {'seed_or_direct':sum(t not in ('=',) and not t.startswith(('+','-')) for t in tokens),
            'repeat':tokens.count('='),
            'signed_step':sum(t.startswith(('+','-')) for t in tokens)}


def report() -> dict:
    samples=demo_passages()
    cases={}
    total=Counter()
    for name,notes in samples.items():
        measures={}
        for codec in CODECS:
            txt=encode(notes,codec)
            assert decode(txt,codec)==notes
            measures[codec]={'characters':len(txt),'roundtrip':True}
            if codec.startswith('voice_delta'):
                measures[codec]['tokens']=_token_stats(txt)
        absolute=measures['absolute_midi']['characters']
        voice_abs=measures['voice_delta_absolute']['characters']
        coord=measures['coordinate']['characters']
        voice_coord=measures['voice_delta_coordinate']['characters']
        for k in ['events','absolute_baseline_chars','voice_absolute_chars',
                  'coordinate_baseline_chars','voice_coordinate_chars']:
            total[k]+=dict(events=len(notes),absolute_baseline_chars=absolute,
                voice_absolute_chars=voice_abs,coordinate_baseline_chars=coord,
                voice_coordinate_chars=voice_coord)[k]
        cases[name]={'events':len(notes),'chars':{k:v['characters'] for k,v in measures.items()},
                     'delta_tokens':{k:v.get('tokens') for k,v in measures.items() if 'tokens' in v},
                     'point_reuse':point_knowledge(notes)}
    absolute=total['absolute_baseline_chars']; voice_abs=total['voice_absolute_chars']
    coord=total['coordinate_baseline_chars']; voice_coord=total['voice_coordinate_chars']
    return {'version':'v0.18 research candidate',
            'event_model':'all ten v0.16 note fields preserved exactly',
            'corpus':'five v0.16 cases (one score-derived melody plus four authored), two newly authored polyphonic cases',
            'total_events':total['events'],
            'totals':{
                'absolute_midi_chars':absolute, 'voice_delta_absolute_chars':voice_abs,
                'coordinate_chars':coord, 'voice_delta_coordinate_chars':voice_coord,
                'absolute_delta_savings_percent':round(100*(absolute-voice_abs)/absolute,3),
                'coordinate_delta_savings_percent':round(100*(coord-voice_coord)/coord,3),
                'voice_coordinate_minus_equally_optimized_absolute_chars':voice_coord-voice_abs,
            },'cases':cases,
            'limitations':[
                'Text character counts are not MIDI or MusicXML binary sizes; UTF-8 here is ASCII.',
                'The two delta codecs use the same signed distance/repeat selection rule and the same frame prefixes.',
                'The first note of EACH voice must specify an absolute MIDI pitch or full registered coordinate.',
                'A delta means distance from the previous ONSET-ordered event in the same voice, not from a concurrent sounding note.',
                'Source point is an authored construction tag, not the sounding permanent point. Parent point is inferred only for diatonic notes.',
                'Chromatic outsiders have no unambiguous 7-point address in this restricted test and are reported, not silently assigned.',
                'Optimized conventional representations are allowed exactly the same shared-map and voice-delta design; no universal superiority follows.',
                'No psychoacoustic/recognition claims, learning gains or author-intent inference are established.',
                'Lean proofs cover typed pitch deltas and point/degree relationships, not the Python text parser or these totals.'
            ],'lean_status':'candidate awaiting GitHub Actions verification'}

if __name__=='__main__':
    print(json.dumps(report(),indent=2))
