'use strict';const assert=require('node:assert/strict'),E=require('../docs/notation_editor_core.js'),T=require('../docs/translation_reader.js');
function afterMidi(doc){return doc.columns.map(c=>c.notes.map(n=>T.stringPitches[n.string]+n.fret).sort((a,b)=>a-b));}
function frameSig(doc){return doc.columns.map(c=>c.notes.map(n=>E.effectiveFrame(doc,c,n).collection+':'+E.effectiveFrame(doc,c,n).home));}
let d=E.createExample();assert.equal(d.columns.length,5);assert.equal(d.columns[0].notes.length,3);
let first=d.columns[0],f=first.notes.find(n=>n.string===1);let descr=E.describeNote(d,first,f);assert.equal(descr.midi,53);assert.equal(descr.pitch,'F 3');assert.equal(descr.solfa,'Fa');assert.equal(descr.point,'4');assert.equal(descr.frame.collection,4);
const oldSounds=afterMidi(d),oldStrFret=d.columns.map(c=>c.notes.map(n=>[n.string,n.fret]));
// Change ONLY global frame: no physical/midi changes, local override wins.
let global=E.reframeGlobal(d,{collection:9,home:2});assert.deepEqual(afterMidi(global),oldSounds);assert.deepEqual(global.columns.map(c=>c.notes.map(n=>[n.string,n.fret])),oldStrFret);assert.equal(E.describeNote(global,global.columns[0],global.columns[0].notes.find(n=>n.string===1)).solfa,'Fa'); // local 4:4 is still active.
let local=E.setColumnFrame(global,0,null);assert.equal(E.describeNote(local,local.columns[0],local.columns[0].notes.find(n=>n.string===1)).solfa,'Do');assert.equal(E.describeNote(local,local.columns[0],local.columns[0].notes.find(n=>n.string===1)).frame.home,2);
local=E.setNoteFrame(local,0,1,{collection:4,home:7});assert.equal(E.describeNote(local,local.columns[0],local.columns[0].notes.find(n=>n.string===1)).solfa,'Fa');assert.equal(E.describeNote(local,local.columns[0],local.columns[0].notes.find(n=>n.string===1)).frameOrigin,'note');
// Changing only modal home doesn't change local location names.
const fLocal=E.setNoteFrame(local,0,1,{collection:4,home:1});assert.equal(E.describeNote(fLocal,fLocal.columns[0],fLocal.columns[0].notes.find(n=>n.string===1)).solfa,'Fa');assert.deepEqual(afterMidi(fLocal),afterMidi(local));
// Section-level frames form a separate inherited layer; override specificity wins.
let section=E.setColumnFrame(d,0,null);section=E.setSectionFrame(section,'Intro',{collection:9,home:2});
assert.equal(E.describeNote(section,section.columns[0],section.columns[0].notes.find(n=>n.string===1)).solfa,'Do');
assert.equal(E.describeNote(section,section.columns[0],section.columns[0].notes.find(n=>n.string===1)).frameOrigin,'section');
section=E.setNoteFrame(section,0,1,{collection:4,home:6});
assert.equal(E.describeNote(section,section.columns[0],section.columns[0].notes.find(n=>n.string===1)).solfa,'Fa');
assert.equal(E.describeNote(section,section.columns[0],section.columns[0].notes.find(n=>n.string===1)).frameOrigin,'note');
let secTr=E.transpose(section,2,true);assert.equal(secTr.sectionFrames.Intro.collection,11);
assert.equal(E.describeNote(secTr,secTr.columns[0],secTr.columns[0].notes.find(n=>E.describeNote(secTr,secTr.columns[0],n).midi===55)).solfa,'Fa');
assert.deepEqual(E.importJSON(E.exportJSON(section)),section);
// Add/edit/remove notes and register validation.
let edited=E.setFret(d,0,4,3,1.5);assert.equal(edited.columns[0].notes.length,4);assert.equal(edited.columns[0].notes.find(n=>n.string===4).duration,1.5);edited=E.setFret(edited,0,4,null);assert.equal(edited.columns[0].notes.length,3);assert.throws(()=>E.setFret(d,0,2,25),/0 to 24/);assert.throws(()=>E.setFret(d,0,2,1,-1),/duration/i);
// A valid transpose moves each exact pitch by +2, and rotated frames preserve all stable coordinates.
for(const shift of [-2,1,2,3,5,7,12])for(const follow of [false,true]){try{const trans=E.transpose(d,shift,follow);for(let i=0;i<d.columns.length;i++){
  const srcSounds=afterMidi(d)[i],destSounds=afterMidi(trans)[i];assert.deepEqual(destSounds,srcSounds.map(x=>x+shift));
  const played=new Set(trans.columns[i].notes.map(n=>n.string));assert.equal(played.size,trans.columns[i].notes.length);
  if(follow){const lhs=d.columns[i].notes.map(n=>T.location(T.stringPitches[n.string]+n.fret,E.effectiveFrame(d,d.columns[i],n).collection).sol).sort();const rhs=trans.columns[i].notes.map(n=>T.location(T.stringPitches[n.string]+n.fret,E.effectiveFrame(trans,trans.columns[i],n).collection).sol).sort();assert.deepEqual(lhs,rhs);}
 }}catch(e){assert.match(e.message,/playable|guitar|chord|fit/i);}}
assert.deepEqual(afterMidi(d),oldSounds,'transpose is immutable');
// Atomic failure: creating an E2 and moving down one semitone cannot be fingered.
let e=E.createExample();e=E.setFret(e,0,0,0);assert.throws(()=>E.transpose(e,-1,true),/outside the playable/);assert.equal(e.columns[0].notes.find(n=>n.string===0).fret,0);
// Opaque codes never guessed; parsed conventional chord symbols get transposed.
let t=E.transpose(d,2,true);assert.equal(t.columns[0].constructionCode,'y034');assert.ok(t.history.some(x=>x.kind==='manual-construction-requires-review'));
const y=E.createExample();y.columns[0].standardChord='C';const z=E.transpose(y,2,true);assert.equal(z.columns[0].standardChord,'D');
// Exact JSON v1 roundtrip, dates not needed, no source loss.
let js=E.exportJSON(d),round=E.importJSON(js);assert.deepEqual(round,d);assert.throws(()=>E.importJSON('{not JSON'),/not valid/);assert.throws(()=>E.importJSON(JSON.stringify({schema:'fake'})),/Not a Musical/);
// Source imports and chord-lyrics raw conservation.
const tab='e|--0-----1--\nB|--1-----1--\nG|--0-----2--\nD|--2-----3--\nA|--3--------\nE|-----------';let imported=E.importTab(tab,{collection:4,home:6});assert.equal(imported.columns.length,2);assert.equal(imported.sourceTab,tab);assert.equal(imported.timingBasis.startsWith('symbol order'),true);imported=E.attachChordLine(imported,'[C]Amazing [G]grace');assert.equal(imported.sourceChordText,'[C]Amazing [G]grace');assert.equal(imported.columns[0].standardChord,'C');
let cpy=E.cloneColumn(imported,0);assert.equal(cpy.columns.length,3);assert.equal(cpy.columns[1].notes.length,cpy.columns[0].notes.length);let del=E.removeColumn(cpy,1);assert.equal(del.columns.length,2);assert.throws(()=>E.removeColumn({ ...imported,columns:[imported.columns[0]] },0),/At least one/);
// CSV protects against spreadsheet formula execution for user-authored annotations.
const inj=E.createExample();inj.columns[0].constructionCode='=HYPERLINK("http://example.invalid")';const csv=E.exportCSV(inj);assert.match(csv,/'=HYPERLINK/);assert.match(csv,/permanent_point/);assert.match(csv,/sounding_midi/);
let txt=E.exportText(d,{showFrets:true,showLocations:true,labels:'solfa',strings:'coordinate',showAbsolute:true,showFrames:true,showConventional:true,showConstruction:true});assert.match(txt,/B1/);assert.match(txt,/y034/);assert.match(txt,/8\(Fa\)/);assert.match(txt,/4:4/);assert.match(txt,/\[F 3\]/);
assert.throws(()=>E.validate({...d,columns:[d.columns[0],d.columns[0]]}),/unique/);
console.log('Editor core PASS: frames, physical/pitch separation, atomic pitch transpose, tab & chords, note edit, roundtrip, CSV protection, faithful displays.');
