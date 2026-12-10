"""v0.16: registered, polyphonic musical-event encodings.

A note event includes a stable ID, exact MIDI pitch, onset/duration, voice,
channel, velocity, collection, modal center and explicitly selected source.
This is a limited note-event model, not a complete MIDI or MusicXML score.

The three lossless TEXT schemes have identical fields and canonical inherited
v0.14 frame declarations: coordinate-relative to Ionian collection origin,
modal-relative to the selected center, and absolute MIDI note number.

An illustrative Standard MIDI File exporter intentionally projects away the
additional frame, source, ID, and voice fields; the MIDI file is NOT an equal-
information alternative to the text strings. Nothing here benchmarks MusicXML.
"""
from __future__ import annotations

import json
import re
import struct
from collections import Counter
from dataclasses import dataclass, replace
from pathlib import Path

SCHEMES = ('coordinate', 'modal_relative', 'absolute_midi')
MODE_OFFSETS = (0, 2, 4, 5, 7, 9, 11)
# Clock: 1 A, 2 A#, 3 B, 4 C, ... 12 G#.
CLOCK_PCS = (9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 8)
PC_TO_CLOCK = {pc: i + 1 for i, pc in enumerate(CLOCK_PCS)}
PREFIX_RE = re.compile(r'(?:(?P<c>[1-9]|1[0-2])?:(?P<m>[1-7])?)?')
NUM = r'(?:0|[1-9][0-9]*)'
BODY_RE = re.compile(rf'(?P<id>{NUM}),(?P<voice>{NUM}),(?P<channel>{NUM}),(?P<velocity>{NUM}),(?P<source>{NUM}),(?P<pitch>.+)')
REG_RE = re.compile(rf'(?P<register>{NUM})\.(?P<local>{NUM})')
EVENT_RE = re.compile(rf'(?P<frame>[^@]*)@(?P<onset>{NUM})\+(?P<duration>[1-9][0-9]*)\|(?P<body>.+)')


@dataclass(frozen=True)
class NoteEvent:
    note_id: int
    onset_tick: int
    duration_ticks: int
    voice: int
    channel: int
    velocity: int
    midi_pitch: int
    collection: int  # 0..11 chromatic pitch class of Ionian collection anchor
    modal_center: int  # 1..7 stable modal point; never conflated with collection
    source_point: int  # 1..7 analyst/author-selected construction tag


def _check_int(name: str, value: int, low: int, high: int | None = None) -> None:
    if type(value) is not int or value < low or (high is not None and value > high):
        raise ValueError(f'{name} must be an integer in {low}..{high if high is not None else "unbounded"}')


def validate_note(n: NoteEvent) -> None:
    if not isinstance(n, NoteEvent):
        raise ValueError('expected NoteEvent')
    for name, a, b in (
        ('note_id', 0, None), ('onset_tick', 0, None), ('duration_ticks', 1, None),
        ('voice', 0, None), ('channel', 0, 15), ('velocity', 1, 127),
        ('midi_pitch', 0, 127), ('collection', 0, 11),
        ('modal_center', 1, 7), ('source_point', 1, 7),
    ):
        _check_int(name, getattr(n, name), a, b)


def validate_passage(events: list[NoteEvent] | tuple[NoteEvent, ...]) -> None:
    if not events:
        raise ValueError('empty note passage')
    seen = set()
    for n in events:
        validate_note(n)
        if n.note_id in seen:
            raise ValueError('note_id must distinguish repeated or overlapping notes')
        seen.add(n.note_id)
    if list(events) != sorted(events, key=lambda e: (e.onset_tick, e.note_id)):
        raise ValueError('notes must be ordered by (onset_tick, note_id)')


def _frame(n: NoteEvent) -> tuple[int, int]:
    return PC_TO_CLOCK[n.collection], n.modal_center


def _prefix(previous: tuple[int, int] | None, current: tuple[int, int]) -> str:
    c, m = current
    if previous is None or (previous[0] != c and previous[1] != m):
        return f'{c}:{m}'
    if previous == current:
        return ''
    if previous[0] == c:
        return f':{m}'
    return f'{c}:'


def _anchor(n: NoteEvent, scheme: str) -> int:
    if scheme == 'coordinate':
        return n.collection
    if scheme == 'modal_relative':
        return (n.collection + MODE_OFFSETS[n.modal_center - 1]) % 12
    raise ValueError('no relative anchor for absolute pitch')


def _pitch_text(n: NoteEvent, scheme: str) -> str:
    if scheme == 'absolute_midi':
        return str(n.midi_pitch)
    anchor = _anchor(n, scheme)
    return f'{n.midi_pitch // 12}.{((n.midi_pitch % 12) - anchor) % 12}'


def encode_passage(events: list[NoteEvent] | tuple[NoteEvent, ...], scheme: str = 'coordinate') -> str:
    if scheme not in SCHEMES:
        raise ValueError('unsupported scheme')
    validate_passage(events)
    previous = None
    lines = []
    for n in events:
        current = _frame(n)
        payload = f'{n.note_id},{n.voice},{n.channel},{n.velocity},{n.source_point},{_pitch_text(n,scheme)}'
        lines.append(f'{_prefix(previous, current)}@{n.onset_tick}+{n.duration_ticks}|{payload}')
        previous = current
    return '\n'.join(lines)


def decode_passage(encoded: str, scheme: str = 'coordinate') -> list[NoteEvent]:
    if scheme not in SCHEMES:
        raise ValueError('unsupported scheme')
    if not isinstance(encoded, str) or not encoded or '\r' in encoded:
        raise ValueError('empty or noncanonical event stream')
    previous = None
    result = []
    for line in encoded.split('\n'):
        event = EVENT_RE.fullmatch(line)
        if not event:
            raise ValueError('invalid note event')
        prefix = PREFIX_RE.fullmatch(event['frame'])
        if not prefix:
            raise ValueError('invalid frame prefix')
        c, m = prefix['c'], prefix['m']
        if previous is None and (c is None or m is None):
            raise ValueError('first frame must declare both coordinates')
        clock = int(c) if c is not None else previous[0]
        modal = int(m) if m is not None else previous[1]
        body = BODY_RE.fullmatch(event['body'])
        if not body:
            raise ValueError('invalid note body')
        collection = CLOCK_PCS[clock - 1]
        pitch_text = body['pitch']
        if scheme == 'absolute_midi':
            if not re.fullmatch(NUM, pitch_text):
                raise ValueError('invalid absolute pitch')
            midi_pitch = int(pitch_text)
        else:
            reg = REG_RE.fullmatch(pitch_text)
            if not reg:
                raise ValueError('invalid registered pitch')
            oct_bucket, local = int(reg['register']), int(reg['local'])
            if not 0 <= local < 12:
                raise ValueError('local offset outside pitch-class range')
            anchor = collection if scheme == 'coordinate' else (collection + MODE_OFFSETS[modal - 1]) % 12
            midi_pitch = 12 * oct_bucket + ((anchor + local) % 12)
        note = NoteEvent(
            note_id=int(body['id']), onset_tick=int(event['onset']),
            duration_ticks=int(event['duration']), voice=int(body['voice']),
            channel=int(body['channel']), velocity=int(body['velocity']),
            midi_pitch=midi_pitch, collection=collection, modal_center=modal,
            source_point=int(body['source']),
        )
        validate_note(note)
        result.append(note)
        previous = (clock, modal)
    validate_passage(result)
    if encode_passage(result, scheme) != encoded:
        raise ValueError('noncanonical or redundant frame declarations')
    return result


def transpose_with_frame(n: NoteEvent, semitones: int) -> NoteEvent:
    _check_int('semitones', semitones, -127, 127)
    pitch = n.midi_pitch + semitones
    _check_int('transposed pitch', pitch, 0, 127)
    return replace(n, midi_pitch=pitch, collection=(n.collection + semitones) % 12)


def _note(note_id: int, tick: int, dur: int, pitch: int, voice: int = 0,
          collection: int = 2, modal: int = 1, source: int = 1,
          velocity: int = 96, channel: int = 0) -> NoteEvent:
    return NoteEvent(note_id, tick, dur, voice, channel, velocity, pitch, collection, modal, source)


def sample_passages() -> dict[str, list[NoteEvent]]:
    """One score-derived melody and explicitly authored illustrative DAW patterns.

    Ode opening matches the first four v0.15 ABC bars with K:D and F#4.
    No synthetic counterpoint is misrepresented as a transcription.
    """
    ode_notes = [
        (66, 24), (66, 24), (67, 24), (69, 24),
        (69, 24), (67, 24), (66, 24), (64, 24),
        (62, 24), (62, 24), (64, 24), (66, 24),
        (66, 36), (64, 12), (64, 48),
    ]
    ode, time = [], 0
    for i, (pitch, duration) in enumerate(ode_notes):
        ode.append(_note(i, time, duration, pitch, collection=2))
        time += duration
    assert time == 384

    poly=[]
    # 3 independent lines; intentionally different velocities/channels.
    lines = [(0,0,[60,62,64,65,67,69,71,72]),
             (1,1,[48,48,50,52,53,55,55,48]),
             (2,2,[55,57,59,60,62,64,65,67])]
    note_id=0
    for voice,channel,pitches in lines:
        for i,pitch in enumerate(pitches):
            collection = [0,0,0,0,2,2,2,2][i]
            modal = [1,1,6,6,6,6,1,1][i]
            poly.append(_note(note_id,i*48,72 if voice == 2 else 48,pitch,voice,
                              collection=collection,modal=modal,source=(voice+1),
                              velocity=83+voice*12,channel=channel))
            note_id += 1
    poly.sort(key=lambda n:(n.onset_tick,n.note_id))

    # Exact same pitch may appear in simultaneous distinct voices and in
    # consecutive, retriggered notes. Identity + voice preserve all instances.
    duplicates = [
        _note(7,0,24,60,0,0,6,source=1,channel=0),
        _note(8,0,48,60,1,0,6,source=4,channel=0),
        _note(9,24,24,60,0,0,6,source=1,channel=0),
        _note(10,48,24,60,1,0,6,source=4,channel=0),
    ]
    register = [
        _note(i,i*16,24,p,0,9 if i%2 else 8,2 if i%3 else 6,source=7)
        for i,p in enumerate([0,1,11,12,59,60,61,69,72,126,127])
    ]
    stable = [_note(i,i*24,36,60 + (i%8),0,0,1,source=1) for i in range(24)]
    out = dict(ode_to_joy_4_bars=ode, authored_three_voice_polyphony=poly,
               repeated_identical_pitch=duplicates, registered_boundaries=register,
               stable_frame_24=stable)
    for events in out.values():
        validate_passage(events)
    return out


def midi_vlq(value: int) -> bytes:
    _check_int('MIDI delta ticks',value,0,0x0fffffff)
    buf=[value & 0x7f]
    value >>= 7
    while value:
        buf.insert(0,(value & 0x7f)|0x80)
        value >>=7
    return bytes(buf)


def to_standard_midi_file(events: list[NoteEvent], ticks_per_quarter: int = 96) -> bytes:
    """Valid format-0 SMF projection, *not* an equal-information encoding.

    Note-ons and note-offs preserve onset/duration/pitch/channel/velocity.
    Voice, construction source, reference frame and note IDs are not in MIDI
    Note On/Off events and are intentionally NOT represented in this file.
    Repeated overlapping same-channel same-pitch notes can be ambiguous to
    MIDI receivers and should not be interpreted as unique note IDs.
    """
    validate_passage(events)
    _check_int('ticks_per_quarter',ticks_per_quarter,1,0x7fff)
    changes=[]
    for note in events:
        changes.append((note.onset_tick,1,note.note_id,bytes([0x90|note.channel, note.midi_pitch, note.velocity])))
        changes.append((note.onset_tick+note.duration_ticks,0,note.note_id,bytes([0x80|note.channel, note.midi_pitch, 0])))
    changes.sort()
    body=bytearray(b'\x00\xff\x51\x03\x07\xa1\x20')  # 120 BPM
    prior=0
    for tick,_,__,event in changes:
        body.extend(midi_vlq(tick-prior));body.extend(event)
        prior=tick
    body.extend(b'\x00\xff\x2f\x00')
    hdr = b'MThd'+struct.pack('>IHHH',6,0,1,ticks_per_quarter)
    return hdr + b'MTrk' + struct.pack('>I',len(body)) + body


def report() -> dict:
    cases={}; total=0
    for name,events in sample_passages().items():
        details={}
        for scheme in SCHEMES:
            encoded=encode_passage(events,scheme)
            assert decode_passage(encoded,scheme)==events
            details[scheme]={'characters':len(encoded),'roundtrip':True}
        baseline=details['absolute_midi']['characters']
        coord=details['coordinate']['characters']
        same_pitch_overlap=sum(
            x.midi_pitch==y.midi_pitch and x.onset_tick==y.onset_tick
            for i,x in enumerate(events) for y in events[i+1:]
        )
        cases[name]={
            'notes':len(events),
            'simultaneous_repeated_pitch_pairs':same_pitch_overlap,
            'schemes':details,
            'coordinate_minus_absolute_chars':coord-baseline,
            'coordinate_percent_more_than_absolute':round(100*(coord-baseline)/baseline,3),
            'midi_projection_bytes':len(to_standard_midi_file(events)),
        }
        total+=len(events)
    return {
        'version':'v0.16 research candidate',
        'scope':'lossless for the defined registered-note fields, not complete score or MIDI semantic preservation',
        'corpus':'one 4-bar v0.15 ABC melody excerpt plus four authored illustrative event passages',
        'total_note_events':total,
        'cases':cases,
        'scheme_fields':['note_id','onset_tick','duration_ticks','voice','channel',
                         'velocity','midi_pitch','collection','modal_center','source_point'],
        'comparison':'three canonical text encodings retain identical fields; MIDI bytes are a lossy projection, not an equal-information competitor',
        'limitations':[
            'The MIDI file exporter is valid SMF format 0 but omits context, source point, ID, and voice; it is not equal-information.',
            'MIDI velocity does not encode articulation, tempo changes, expression, pitch bend or sound synthesis.',
            'The v0.15 melody source is converted to fixed registered notes only for the four-bar score excerpt; the complete printed score is not reconstructed.',
            'Four multi-voice or boundary passages were authored for testing and are not real-song transcriptions.',
            'Lean proves typed packet transport for this richer payload, not the Python text codec, MIDI exporter, or numeric character comparisons.',
            'No claim of universal compression advantage, human learning improvement, or musical superiority is established.'
        ],
        'lean':'candidate until GitHub verification',
    }


if __name__ == '__main__':
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--midi-demo',type=Path,help='write a playable format-0 Standard MIDI File (projected note events)')
    args=ap.parse_args()
    if args.midi_demo:
        args.midi_demo.parent.mkdir(parents=True,exist_ok=True)
        args.midi_demo.write_bytes(to_standard_midi_file(sample_passages()['ode_to_joy_4_bars']))
    print(json.dumps(report(),indent=2))
