const assert=require('node:assert/strict');
const E=require('../docs/notation_editor_core.js');
const G=require('../docs/score_to_tab_import.js');
const parsed={format:1,sourceFormat:'MIDI1',ppq:480,groups:[{id:'0:0',name:'Melody',count:3},{id:'1:1',name:'Bass',count:1}],
 notes:[{track:0,channel:0,pitch:60,onsetTick:0,releaseTick:480},{track:0,channel:0,pitch:64,onsetTick:0,releaseTick:960},{track:0,channel:0,pitch:67,onsetTick:480,releaseTick:960},{track:1,channel:1,pitch:48,onsetTick:0,releaseTick:960}],warnings:[]};
const view=G.preview(parsed,['0:0','1:1']);assert.equal(view.noteCount,4);assert.equal(view.onsetCount,2);
const v=G.convert(parsed,['0:0','1:1'],0,2,E.frame(4,6),'Sample');assert.equal(v.doc.columns.length,2);
assert.equal(v.totalNotes,4);assert.equal(v.doc.columns[0].notes.length,3);
const sorted=v.doc.columns[0].notes.map(n=>[40,45,50,55,59,64][n.string]+n.fret).sort((a,b)=>a-b);
assert.deepEqual(sorted,[48,60,64]);
assert.equal(v.doc.columns[0].notes.filter(n=>n.source.format==='MIDI1').length,3);
assert.equal(v.doc.columns[0].notes.find(n=>n.source.originalPitch===64).duration,2);
const note=v.doc.columns[0].notes.find(n=>n.source.originalPitch===60);
const options=G.availablePositions(60).filter(p=>p.string!==note.string&&!v.doc.columns[0].notes.some(n=>n.string===p.string));
if(options.length){const moved=G.moveFingering(v.doc,0,note.string,options[0].string);assert.equal(moved.columns[0].notes.find(n=>n.source.originalPitch===60).fret+ [40,45,50,55,59,64][options[0].string],60);assert.deepEqual(v.doc,E.importJSON(E.exportJSON(v.doc)));}
assert.throws(()=>G.convert(parsed,['0:0'],100,2),/first onset/);
const beyond={...parsed,notes:[{track:0,channel:0,pitch:25,onsetTick:0,releaseTick:480}]};
assert.throws(()=>G.convert(beyond,['0:0']),/outside the playable/);
const tooMany={...parsed,notes:Array.from({length:7},(_,i)=>({track:0,channel:0,pitch:52+i*2,onsetTick:0,releaseTick:480}))};
assert.throws(()=>G.convert(tooMany,['0:0']),/only six strings/);
assert.equal(E.createExample().columns.length,5);
console.log('Score-to-tab core tests passed');
