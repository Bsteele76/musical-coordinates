"""v0.16: executable tests of registered note events and SMF projection."""
from __future__ import annotations

import struct
import unittest
from dataclasses import replace
from itertools import product

from benchmark.registered_events_v0_16 import (
    CLOCK_PCS, MODE_OFFSETS, NoteEvent, SCHEMES, _note, decode_passage,
    encode_passage, midi_vlq, report, sample_passages,
    to_standard_midi_file, transpose_with_frame, validate_note,
    validate_passage,
)


def _read_vlq(src: bytes, pos: int) -> tuple[int,int]:
    value=0
    for _ in range(4):
        b=src[pos];pos+=1
        value=(value<<7)|(b&0x7f)
        if not b&0x80:
            return value,pos
    raise ValueError('malformed variable length delta')


def read_midi_messages(midi: bytes):
    """Minimal independent checker for our format-0 Note-On/Off export."""
    assert midi[:4]==b'MThd'
    assert struct.unpack_from('>IHHH',midi,4)==(6,0,1,96)
    assert midi[14:18]==b'MTrk'
    n=struct.unpack_from('>I',midi,18)[0]
    data=midi[22:]
    assert len(data)==n
    p=0;time=0;messages=[];end=False
    while p<len(data):
        delta,p=_read_vlq(data,p)
        time+=delta
        first=data[p];p+=1
        if first==0xff:
            kind=data[p];p+=1
            length,p=_read_vlq(data,p)
            payload=data[p:p+length];p+=length
            if kind==0x2f:
                assert length==0 and p==len(data)
                end=True
            elif kind==0x51:
                assert payload==bytes.fromhex('07a120')
            else:
                raise AssertionError('unexpected meta-event')
        elif first&0xf0 in (0x80,0x90):
            pitch,velocity=data[p:p+2];p+=2
            messages.append((time,first,pitch,velocity))
        else:
            raise AssertionError(f'unexpected status {first:02x}')
    assert end
    return messages


class RegisteredEventsTests(unittest.TestCase):
    def test_roundtrip_all_sample_passages_all_schemes(self):
        for name,events in sample_passages().items():
            for scheme in SCHEMES:
                with self.subTest(name=name,scheme=scheme):
                    text=encode_passage(events,scheme)
                    self.assertEqual(decode_passage(text,scheme),events)
                    self.assertEqual(encode_passage(decode_passage(text,scheme),scheme),text)

    def test_exact_fields_not_lost(self):
        event=sample_passages()['repeated_identical_pitch'][1]
        self.assertEqual(event.note_id,8)
        self.assertEqual(event.voice,1)
        self.assertEqual(event.channel,0)
        self.assertEqual(event.midi_pitch,60)
        self.assertEqual(event.duration_ticks,48)
        self.assertEqual(event.modal_center,6)
        self.assertEqual(event.source_point,4)
        for scheme in SCHEMES:
            self.assertEqual(decode_passage(encode_passage([event],scheme),scheme),[event])

    def test_same_pitch_simultaneously_different_ids_and_voices(self):
        ev=sample_passages()['repeated_identical_pitch']
        self.assertEqual(ev[0].midi_pitch,ev[1].midi_pitch)
        self.assertEqual(ev[0].onset_tick,ev[1].onset_tick)
        self.assertNotEqual(ev[0].note_id,ev[1].note_id)
        self.assertNotEqual(ev[0].voice,ev[1].voice)

    def test_ode_excerpt_duration_correct_and_registered(self):
        ev=sample_passages()['ode_to_joy_4_bars']
        self.assertEqual(len(ev),15)
        self.assertEqual(ev[0].midi_pitch,66)
        self.assertEqual([(e.midi_pitch,e.duration_ticks) for e in ev[-3:]],[(66,36),(64,12),(64,48)])
        self.assertEqual(ev[-1].onset_tick+ev[-1].duration_ticks,384)
        self.assertTrue(all(e.voice==0 and e.collection==2 for e in ev))

    def test_independent_frame_prefixes(self):
        notes=[_note(0,0,24,60,collection=0,modal=6),
               _note(1,24,24,61,collection=0,modal=6),
               _note(2,48,24,62,collection=0,modal=2),
               _note(3,72,24,63,collection=1,modal=2),
               _note(4,96,24,64,collection=2,modal=3)]
        expected=['4:6','',' :2','5:','6:3']
        for scheme in SCHEMES:
            lines=encode_passage(notes,scheme).splitlines()
            self.assertEqual([line.split('@')[0] for line in lines],
                             ['4:6','',':2','5:','6:3'])
            self.assertEqual(decode_passage('\n'.join(lines),scheme),notes)

    def test_all_84_frames_x_128_pitches_all_schemes(self):
        """All 10,752 (frame, exact pitch) pairs in all three encodings."""
        count=0
        for pc,mode,pitch in product(range(12),range(1,8),range(128)):
            n=_note(0,0,24,pitch,collection=pc,modal=mode)
            for scheme in SCHEMES:
                self.assertEqual(decode_passage(encode_passage([n],scheme),scheme),[n])
            count+=1
        self.assertEqual(count,10752)

    def test_frame_changes_every_ordered_pair(self):
        """All 84*84 frame changes, including all inheritance branches."""
        frames=[(c,m) for c in range(12) for m in range(1,8)]
        for (c1,m1),(c2,m2) in product(frames,repeat=2):
            passage=[_note(0,0,24,60,collection=c1,modal=m1),
                     _note(1,24,24,127,collection=c2,modal=m2)]
            for scheme in SCHEMES:
                text=encode_passage(passage,scheme)
                self.assertEqual(decode_passage(text,scheme),passage)

    def test_octaves_0_to_127_both_ends(self):
        ev=sample_passages()['registered_boundaries']
        self.assertEqual(ev[0].midi_pitch,0)
        self.assertEqual(ev[-1].midi_pitch,127)
        for scheme in SCHEMES:
            self.assertEqual(decode_passage(encode_passage(ev,scheme),scheme),ev)

    def test_noncanonical_inherited_frame_rejected(self):
        ev=[_note(0,0,24,60,collection=0,modal=6),
            _note(1,24,24,61,collection=0,modal=6)]
        good=encode_passage(ev)
        a,b=good.split('\n')
        for edited in [a+'\n4:6'+b, a+'\n:6'+b,a+'\n4:'+b,
                       a+'\n'+b.replace('@24','@024'),a+'\n'+b+'\n',
                       '@0+24|0,0,0,96,1,5.0', a+'\n4:8'+b,
                       a+'\r\n'+b, a+'\n'+b.replace(',5.1',',5.13')]:
            with self.subTest(edited=edited[:50]),self.assertRaises(ValueError):
                decode_passage(edited)

    def test_noncanonical_pitch_and_field_validation(self):
        n=_note(0,0,24,60,collection=0,modal=1)
        bad=[replace(n,midi_pitch=128),replace(n,midi_pitch=-1),
             replace(n,velocity=0),replace(n,velocity=128),
             replace(n,duration_ticks=0),replace(n,channel=16),
             replace(n,collection=12),replace(n,modal_center=8),
             replace(n,source_point=0),replace(n,note_id=-1),
             replace(n,onset_tick=-1),replace(n,voice=-1),
             replace(n,velocity=True)]
        for e in bad:
            with self.subTest(e=e),self.assertRaises(ValueError): validate_note(e)
        with self.assertRaises(ValueError):encode_passage([])
        with self.assertRaises(ValueError):decode_passage('')
        with self.assertRaises(ValueError):encode_passage([n],'nope')
        with self.assertRaises(ValueError):decode_passage('4:1@0+24|0,0,0,96,1,60','nope')
        with self.assertRaises(ValueError):encode_passage([n,n])
        with self.assertRaises(ValueError):encode_passage([replace(n,note_id=1,onset_tick=24),n])

    def test_transposition_exact_and_out_of_bounds(self):
        for p in range(12,116):
            n=_note(0,0,24,p,collection=10,modal=7)
            t=transpose_with_frame(n,12)
            self.assertEqual(t.midi_pitch,p+12)
            self.assertEqual(t.collection,n.collection)
            for scheme in SCHEMES:
                self.assertEqual(decode_passage(encode_passage([t],scheme),scheme),[t])
        with self.assertRaises(ValueError): transpose_with_frame(_note(0,0,24,127),1)
        with self.assertRaises(ValueError): transpose_with_frame(_note(0,0,24,0),-1)

    def test_notation_comparisons_preserve_identical_fields(self):
        for passage in sample_passages().values():
            meanings=[decode_passage(encode_passage(passage,s),s) for s in SCHEMES]
            self.assertTrue(all(x==passage for x in meanings))

    def test_absolute_is_more_compact_in_this_pilot(self):
        r=report()
        self.assertEqual(r['total_note_events'],78)
        self.assertTrue(all(case['coordinate_minus_absolute_chars']>0 for case in r['cases'].values()))
        self.assertTrue(all(case['schemes']['coordinate']['roundtrip'] for case in r['cases'].values()))

    def test_midi_vlq_boundaries(self):
        self.assertEqual(midi_vlq(0),b'\x00')
        self.assertEqual(midi_vlq(127),b'\x7f')
        self.assertEqual(midi_vlq(128),b'\x81\x00')
        self.assertEqual(midi_vlq(16383),b'\xff\x7f')
        self.assertEqual(midi_vlq(0x0fffffff),bytes.fromhex('ffffff7f'))
        with self.assertRaises(ValueError):midi_vlq(-1)
        with self.assertRaises(ValueError):midi_vlq(0x10000000)

    def test_midi_standard_export_exact_note_messages(self):
        for name,ev in sample_passages().items():
            with self.subTest(name=name):
                midi=to_standard_midi_file(ev)
                messages=read_midi_messages(midi)
                self.assertEqual(len(messages),2*len(ev))
                self.assertEqual(sorted((t,status&0x0f,p,v) for t,status,p,v in messages if status&0xf0==0x90),
                                 sorted((x.onset_tick,x.channel,x.midi_pitch,x.velocity) for x in ev))
                self.assertEqual(sorted((t,status&0x0f,p) for t,status,p,v in messages if status&0xf0==0x80),
                                 sorted((x.onset_tick+x.duration_ticks,x.channel,x.midi_pitch) for x in ev))

    def test_midi_projection_intentionally_loses_metadata(self):
        n=_note(1,0,24,60,collection=0,modal=1,source=1,voice=2)
        changed=replace(n,collection=2,modal_center=6,source_point=7,voice=15,note_id=42)
        self.assertNotEqual(n,changed)
        self.assertNotEqual(encode_passage([n]),encode_passage([changed]))
        self.assertEqual(to_standard_midi_file([n]),to_standard_midi_file([changed]))


if __name__=='__main__':
    unittest.main()
