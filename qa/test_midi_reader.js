'use strict';
const assert=require('node:assert/strict'), fs=require('node:fs'), path=require('node:path');
const {parse}=require('../docs/midi_reader.js');
const fixture=path.join(__dirname,'../sample_midi');
const standard=parse(fs.readFileSync(path.join(fixture,'ode_to_joy_4bars.mid')));
assert.equal(standard.format,0);assert.equal(standard.ppq,96);assert.equal(standard.notes.length,15);
assert.equal(standard.durationMs,2000);assert.equal(standard.notes[0].pitch,66);
assert.equal(standard.notes[0].releaseMs,125);
const poly=parse(fs.readFileSync(path.join(fixture,'two_parts_tempo_chords.mid')));
assert.equal(poly.format,1);assert.equal(poly.ppq,480);assert.equal(poly.tracks.length,3);
assert.equal(poly.groups.length,2);assert.equal(poly.notes.length,4);assert.equal(poly.durationMs,1500);
assert.deepEqual(poly.notes.map(n=>[n.pitch,n.onsetMs,n.releaseMs]),[[60,0,500],[64,0,500],[48,0,1500],[67,500,1500]]);
assert.equal(poly.tickToMs(240),250);assert.equal(poly.tickToMs(720),1000);
// Running status, note-on zero velocity note-off; onsets simultaneous; timing retained.
const body=Buffer.from([0x00,0x90,0x3c,0x64,0x00,0x40,0x60,0x81,0x70,0x3c,0x00,0x00,0x40,0x00,0x00,0xff,0x2f,0x00]);
const head=Buffer.from([0x4d,0x54,0x68,0x64,0,0,0,6,0,0,0,1,0,96]);
const trackHead=Buffer.from([0x4d,0x54,0x72,0x6b,0,0,0,body.length]);
const run=parse(Buffer.concat([head,trackHead,body]));
assert.equal(run.notes.length,2);assert.deepEqual(run.notes.map(n=>[n.pitch,n.onsetTick,n.releaseTick]),[[60,0,240],[64,0,240]]);
// Reject invalid types and unsupported SMPTE division with human-readable errors.
let invalid=Buffer.from(head);invalid.writeUInt16BE(2,8);
assert.throws(()=>parse(Buffer.concat([invalid,trackHead,body])),/type 2/);
invalid=Buffer.from(head);invalid.writeUInt16BE(0xe728,12);
assert.throws(()=>parse(Buffer.concat([invalid,trackHead,body])),/SMPTE/);
assert.throws(()=>parse(Buffer.from('not a midi')),/MThd|Truncated/);
assert.throws(()=>parse(Buffer.alloc(3*1024*1024+1)),/too large/);
// Midi bytes stay intact, explicit MIDI-key fields not inferred as collection/modal home.
assert.equal(poly.notes[0].velocity,95);assert.equal(poly.notes[2].track,2);
assert.equal(poly.tempoMap[1].mpqn,1000000);
console.log('PASS MIDI parser: type 0/1; 4-part timing; overlaps; tempo map; running status; zero-velocity release; rejections');
