// Node 22 built-in test runner; zero external dependencies.
const {test} = require('node:test');
const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs');
const root=path.resolve(__dirname, '../../docs');
const E=require(path.join(root,'notation_editor_core.js'));
const B=require(path.join(root,'notation_editor_bulk.js'));
const P=require(path.join(root,'notation_editor_performance.js'));
const G=require(path.join(root,'score_to_tab_import.js'));
const I=require(path.join(root,'notation_integrity.js'));
const C=require(path.join(root,'notation_editor_capture_core.js'));
const MIDI=require(path.join(root,'midi_reader.js'));
const XML=require(path.join(root,'musicxml_reader.js'));
const example=()=>E.createExample();
const flat=doc=>P.timeline(doc).events.map(e=>[e.beat,e.duration,e.midi,e.string,e.fret,e.frame.collection,e.frame.home]);
function assertNoMutation(before, after) {assert.equal(JSON.stringify(before),after);}

test('Baseline editor score and performance timeline contain same events',()=>{
 const doc=example(), report=I.verify(doc);
 assert.equal(report.ok,true);assert.equal(report.errors.length,0);
 assert.equal(report.modeledEvents,P.timeline(doc).events.length);
 assert.equal(report.moments,5);
});
test('Global reframe changes interpretation, not note, duration, or instrument position',()=>{
 const a=example(),b=E.reframeGlobal(a,E.frame(6,2));
 assert.equal(I.assertSamePhysicalEvents(a,b),true);
 assert.notDeepEqual(b.globalFrame,a.globalFrame);
 assert.equal(E.exportJSON(E.importJSON(E.exportJSON(b))),E.exportJSON(b));
});
test('Section frame inherits for sections without local overrides',()=>{
 const a=example();a.columns[0].frame=null;
 const b=E.setSectionFrame(a,'Intro',E.frame(8,5));
 assert.deepEqual(E.effectiveFrame(b,b.columns[0]),{collection:8,home:5});
 I.assertSamePhysicalEvents(a,b);
});
test('Column and note overrides do not change stored sound',()=>{
 const a=example(),b=E.setColumnFrame(a,1,E.frame(3,6));
 const c=E.setNoteFrame(b,1,2,E.frame(9,4));
 assert.deepEqual(E.effectiveFrame(c,c.columns[1],c.columns[1].notes.find(n=>n.string===2)),{collection:9,home:4});
 I.assertSamePhysicalEvents(a,c);
});
test('Switching numbers, solfa/ocean, modal labels and string names does not edit data',()=>{
 const a=example(),snapshot=E.exportJSON(a);
 const opts={showFrets:true,showLocations:true,showAbsolute:false,labels:'number',strings:'coordinate',showFrames:true};
 const num=E.exportText(a,opts);
 const sol=E.exportText(a,{...opts,labels:'solfa'});
 const greek=E.exportText(a,{...opts,labels:'mode'});
 const abs=E.exportText(a,{...opts,labels:'absolute',strings:'standard'});
 assert.notEqual(num,sol);assert.notEqual(sol,greek);assert.notEqual(greek,abs);
 assert.equal(E.exportJSON(a),snapshot);
});
test('Transposition and inverse restore sounding pitch and original beat duration',()=>{
 const a=example(),b=E.transpose(a,2,true),c=E.transpose(b,-2,true);
 assert.ok(!I.sameSound(a,b));
 assert.ok(I.sameSound(a,c), 'round-trip must restore sounding notes and timing');
 assert.equal(c.globalFrame.collection,a.globalFrame.collection);
});
test('Unplayable transpose leaves original project untouched',()=>{
 const a=example();a.columns[0].notes=[{string:0,fret:0,duration:1,frame:null}];
 const snapshot=E.exportJSON(a);
 assert.throws(()=>E.transpose(a,-1,false),/outside|cannot|range|guitar|string/);
 assert.equal(E.exportJSON(a),snapshot);
});
test('Bulk internal paste preserves durations and local frame; Excel fret paste does not invent them',()=>{
 const a=example();a.columns[0].notes[0].duration=2.5;a.columns[0].notes[0].frame={collection:12,home:7};
 const rect=B.range(0,1,0,3),clip=B.copyCells(a,rect);
 const pasted=B.pasteCells(a,4,1,clip);
 assert.equal(pasted.columns[4].notes.find(n=>n.string===1).duration,2.5);
 assert.deepEqual(pasted.columns[4].notes.find(n=>n.string===1).frame,{collection:12,home:7});
 const excel=B.fromTSV('5\t7\n9\t');const b=B.pasteCells(a,0,0,excel);
 assert.equal(b.columns[0].notes.find(n=>n.string===0).fret,5);
 assert.equal(b.columns[0].notes.find(n=>n.string===0).duration,1);
});
test('Invalid fret block paste and invalid guitar placement reject transaction without mutation',()=>{
 const a=example(),snapshot=E.exportJSON(a);
 assert.throws(()=>B.fromTSV('8\t29'),/Invalid fret/);
 assert.throws(()=>B.pasteCells(a,4,5,B.fromTSV('7\n7')),/below/);
 assert.equal(E.exportJSON(a),snapshot);
});
test('JSON reopening preserves framed source annotations and playback timeline',()=>{
 const a=example();a.columns[0].notes[0].source={format:'test',originalPitch:54};
 const b=E.importJSON(E.exportJSON(a));
 assert.deepEqual(b,a);
 assert.deepEqual(flat(a),flat(b));
});
test('Model audit warns when one physical string has overlapping held notes in successive moments',()=>{
 const a=example();a.columns[0].notes.find(n=>n.string===1).duration=3;
 a.columns[1].notes.push({string:1,fret:7,duration:1,frame:null});
 const b=I.verify(a);
 assert.equal(b.ok,true);assert.ok(b.warnings.some(x=>x.includes('String 2')));
 assert.match(b.sourceAudit,/NOT PERFORMED/);
});
test('Changed fret changes one sounding pitch and is reflected in score playback',()=>{
 const a=example(),b=E.setFret(a,0,1,10,1);
 assert.equal(P.timeline(b).events.find(e=>e.columnIndex===0&&e.string===1).midi,55);
 assert.ok(!I.sameSound(a,b));
});
test('Modeled ocean point vocabulary includes De, Ri, Fo, Sa and Li',()=>{
 const T=require(path.join(root,'translation_reader.js'));
 const found=new Set();for(let p=40;p<52;p++)found.add(T.location(p,4).sol);
 for(const x of ['De','Ri','Fo','Sa','Li'])assert.ok(found.has(x),x);
});
test.skip('Imported MusicXML multi-part excerpt is editable and survives JSON (DOMParser requires browser; exercised by browser suite)',()=>{
 const source=fs.readFileSync(path.join(root,'examples/sample_two_voice.musicxml'),'utf8');
 const parsed=XML.parse(source);assert.ok(parsed.notes.length>=4);
 const ids=parsed.groups.map(x=>x.id);
 const selected=G.convert(parsed,ids,0,Math.min(12,G.preview(parsed,ids).onsetCount),{collection:4,home:6},'test.musicxml');
 assert.equal(I.verify(selected.doc).ok,true);
 assert.ok(I.sameSound(selected.doc,E.importJSON(E.exportJSON(selected.doc))));
});
test('Imported MIDI two-part excerpt is editable and survives JSON',()=>{
 const bytes=fs.readFileSync(path.join(root,'examples/two_parts_tempo_chords.mid'));
 const parsed=MIDI.parse(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength));
 const ids=parsed.groups.map(x=>x.id);
 const selected=G.convert(parsed,ids,0,Math.min(12,G.preview(parsed,ids).onsetCount),{collection:4,home:6},'test.mid');
 assert.equal(I.verify(selected.doc).ok,true);
 assert.ok(I.sameSound(selected.doc,E.importJSON(E.exportJSON(selected.doc))));
});
test('Capturing quantized notes produces editable note-on/off events',()=>{
 const r=C.recorder(120);r.start(1000);r.noteOn(60,1000);r.noteOn(64,1000);r.noteOff(60,1500);r.noteOff(64,1500);
 const notes=r.stop(1501);assert.equal(notes.length,2);
 const d=C.applyTake(example(),notes,{mode:'replace',grid:0.25,bpm:120});
 assert.equal(I.verify(d).ok,true);assert.equal(P.timeline(d).events.length,2);
});
test('CSV export and text are views; JSON retains full score fields',()=>{
 const a=example(),csv=E.exportCSV(a),saved=E.exportJSON(a);
 assert.match(csv,/duration_beats/);assert.match(csv,/permanent_point/);
 assert.match(saved,/constructionCode/);
 assert.deepEqual(E.importJSON(saved),a);
});
