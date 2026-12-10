const assert = require('node:assert/strict');
const E = require('../docs/notation_editor_core.js');
const B = require('../docs/notation_editor_bulk.js');
const T = require('../docs/translation_reader.js');
let tests=0;function test(name,fn){fn();tests++;console.log('PASS',name);}
const original=E.createExample();const saved=E.exportJSON(original);
test('copy chord includes all 6 physical strings and preserves duration and note frame',()=>{
 const doc=E.setFret(original,0,1,8,3.5),framed=E.setNoteFrame(doc,0,1,E.frame(9,4));
 const block=B.copyCells(framed,B.range(0,0,0,5));
 assert.equal(block.rows.length,6);assert.equal(block.rows[0].length,1);assert.equal(block.rows[1][0].fret,8);assert.equal(block.rows[1][0].duration,3.5);assert.deepEqual(block.rows[1][0].frame,{collection:9,home:4});
 const pasted=B.pasteCells(framed,1,0,block);assert.equal(pasted.columns[1].notes.find(n=>n.string===1).duration,3.5);assert.deepEqual(pasted.columns[1].notes.find(n=>n.string===1).frame,{collection:9,home:4});
 assert.equal(pasted.columns[1].standardChord,framed.columns[1].standardChord,'cell paste must not overwrite chord annotation');
});
test('block paste preserves other string cells and source doc',()=>{
 const block=B.fromTSV('0\t12\t24\n1\t\t3');const pasted=B.pasteCells(original,0,0,block);
 assert.equal(pasted.columns[0].notes.find(n=>n.string===0).fret,0);
 assert.equal(pasted.columns[1].notes.find(n=>n.string===0).fret,12);
 assert.equal(pasted.columns[2].notes.find(n=>n.string===1).fret,3);
 assert.equal(pasted.columns[1].notes.some(n=>n.string===1),false);
 assert.equal(pasted.columns[0].notes.find(n=>n.string===2).fret,9,'unselected Bass 3 note retained');
 assert.equal(E.exportJSON(original),saved,'original immutable');
});
test('clipboard paste extends passages with new blank columns up to count 128',()=>{
 const x=B.pasteCells(original,4,3,B.fromTSV('5\t7\t9\n3\t5\t7'));
 assert.equal(x.columns.length,7);assert.equal(x.columns[6].beat,6);
 assert.equal(x.columns[6].notes.find(n=>n.string===4).fret,7);
 assert.deepEqual(x.columns.map(c=>c.beat),[0,1,2,3,4,5,6]);
});
test('rectangle clear only removes selected notes',()=>{
 const x=B.clearCells(original,B.range(0,1,1,2));assert.equal(x.columns[0].notes.some(n=>n.string===1),false);
 assert.equal(x.columns[0].notes.some(n=>n.string===3),true);
 assert.equal(x.columns[0].standardChord,'F');
});
test('duplicate whole moments preserves annotations, frames, note duration with no false source attribution',()=>{
 const x=E.importJSON(saved);x.columns[0].notes[0].source={kind:'test'};
 const y=B.duplicateMoments(x,0,1,1);assert.equal(y.columns.length,7);
 assert.deepEqual(y.columns.map(c=>c.beat),[0,1,2,3,4,5,6]);
 assert.equal(y.columns[2].standardChord,'F');assert.equal(y.columns[2].constructionCode,'y034');
 assert.deepEqual(y.columns[2].frame,{collection:4,home:4});assert.equal(y.columns[2].notes[0].source,undefined);
 assert.equal(y.columns[2].notes[0].fret,x.columns[0].notes[0].fret);
});
test('insert 16 moments shifts following beats but preserves notes',()=>{
 const x=B.insertBlank(original,1,16);assert.equal(x.columns.length,21);assert.equal(x.columns[18].beat,18);
 assert.equal(x.columns[2].notes.length,0);assert.equal(x.columns[18].notes.length,original.columns[2].notes.length);
});
test('paste rejects out-of-range text all-or-nothing',()=>{
 for(const txt of ['25','-1','abc','7\t300','0\n1\n2\n3\n4\n5\n6'])assert.throws(()=>B.fromTSV(txt));
 assert.throws(()=>B.pasteCells(original,4,5,B.fromTSV('2\n3')));
 assert.equal(E.exportJSON(original),saved);
});
test('limit 128 moments guarded, source untouched',()=>{
 let large=original;while(large.columns.length<120)large=B.insertBlank(large,large.columns.length-1,Math.min(16,120-large.columns.length));
 assert.throws(()=>B.insertBlank(large,119,16),/128/);
 assert.throws(()=>B.pasteCells(large,119,0,B.fromTSV(Array(10).fill('1').join('\t'))),/128/);
 assert.equal(large.columns.length,120);
});
test('solfa names and reframing derive from retained fret data',()=>{
 const c=original.columns[0],n=c.notes.find(n=>n.string===1);assert.equal(n.fret,8);assert.equal(E.describeNote(original,c,n).solfa,'Fa');
 const out=E.setColumnFrame(original,0,E.frame(9,4));assert.equal(E.describeNote(out,out.columns[0],n).solfa,'Do');assert.equal(n.fret,out.columns[0].notes.find(n=>n.string===1).fret);
});
test('copy TSV rows are bass-first, columns are moments',()=>{
 const block=B.copyCells(original,B.range(0,1,2,3));assert.equal(block.width,3);assert.equal(block.height,3);
 assert.deepEqual(block.tsv.split('\n').map(row=>row.split('\t')).length,3);
});
test('original import/export remains valid',()=>{
 const x=B.pasteCells(original,0,0,B.fromTSV('8\t9\n3\t5'));
 assert.deepEqual(E.importJSON(E.exportJSON(x)),x);
 assert.ok(E.exportCSV(x).includes('sounding_midi'));
});
console.log(`\n${tests} bulk-editor core tests passed`);
