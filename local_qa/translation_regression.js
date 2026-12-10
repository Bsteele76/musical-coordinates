'use strict';
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');const path=require('node:path');
const T=require('../docs/translation_reader.js');
const tab=readFileSync(path.join(__dirname,'../docs/examples/sample_six_string_tab.txt'),'utf8');
function opts(shift=0,follow=true,collection=4,home=6){return {collection,home,shift,follow};}
const same=T.translateTab(tab,opts());assert.equal(same.events.length,10);
assert.equal(same.targetCollection,4);
assert.equal(T.location(60,4).sol,'Do');
assert.equal(T.location(61,4).sol,'De');
assert.equal(T.location(63,4).sol,'Ri');
assert.equal(T.location(66,4).sol,'Fo');
assert.equal(T.location(68,4).sol,'Sa');
assert.equal(T.location(70,4).sol,'Li');
assert.deepEqual(T.names,['Do','De','Re','Ri','Mi','Fa','Fo','Sol','Sa','La','Li','Ti']);
assert.deepEqual(T.stringNames,['Bass 1','Bass 2','Bass 3','Tenor','Alto','Soprano']);
assert.match(T.formatTab(same,'frets'),/Bass 1\s+E2/);
assert.match(T.formatTab(same,'solfa'),/Sol/);
assert.match(T.formatTab(same,'numeric'),/\b[1-7](\.5)?\b/);
const flipped=['E|---0---|','A|---1---|','D|---2---|','G|---3---|','B|---0---|','e|---0---|'].join('\n');
const flip=T.translateTab(flipped,opts());assert.deepEqual(new Set(flip.events.map(n=>n.sourceString)),new Set([0,1,2,3,4,5]));
for(const shift of [-10,-7,-3,0,2,5,7,12]){
 for(const follow of [true,false]){
   try{const result=T.translateTab(tab,opts(shift,follow));
     assert.equal(result.targetCollection,follow?1+((3+shift)%12+12)%12:4);
     for(const event of result.events){assert.equal(event.midi,event.originalMidi+shift);
       assert.equal(T.stringPitches[event.targetString]+event.targetFret,event.midi);
       assert.ok(event.targetFret>=0&&event.targetFret<=24);
       if(follow)assert.deepEqual(T.location(event.midi,result.targetCollection),T.location(event.originalMidi,4));
     }
     for(const column of result.columns){const at=result.events.filter(e=>e.column===column).map(e=>e.targetString);assert.equal(new Set(at).size,at.length);}
   }catch(error){assert.match(error.message,/cannot be played|cannot be placed/);}
 }
}
assert.throws(()=>T.translateTab(tab.replace('0','0h2'),opts()),/does not silently drop/);
assert.throws(()=>T.translateTab('E|0\nB|0',opts()),/exactly six/);
assert.throws(()=>T.translateTab(tab,opts(-12)),/cannot be played/);
assert.match(T.translateChords('C G/B Am Fmaj7',opts()).lines.join('\n'),/regular diatonic stack 62/);
const texts='[C]Amazing [G]grace\nThat [Am]saved a soul';
const c=T.translateChords(texts,opts(2));assert(c.bracketed);assert.match(c.lines.join('\n'),/\[Do 12\]Amazing \[Sol 52\]grace/);assert.match(c.lines.join('\n'),/That \[La 62\]saved a soul/);
assert.throws(()=>T.translateChords('C X7',opts()),/could not recognize/i);
assert.throws(()=>T.translateChords('Cmaj13',opts()),/not supported yet/);
console.log('Translation unit tests: passed all permanent labels, mapping, tab, transpose, chord, unsupported-input checks.');
