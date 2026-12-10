// Application release smoke checks, dependency-free (Node 22)
const {test}=require('node:test');
const assert=require('node:assert/strict');
const path=require('node:path');
const fs=require('node:fs');
const root=path.resolve(__dirname,'../../docs');
const read=(n)=>fs.readFileSync(path.join(root,n),'utf8');
test('application 1.0 manifest and release information agree',()=>{
 const v=JSON.parse(read('application-version.json'));
 assert.equal(v.version,'1.0.0');
 assert.equal(v.schema,'musical-coordinates.notation-editor.v1');
 assert.match(read('release.html'),/application v1\.0\.0/i);
});
test('all packaged local script references exist',()=>{
 for (const name of ['index.html','notation_editor.html','translation_lab.html','coordinate_bridge.html','release.html']) {
   const html=read(name);
   for (const match of html.matchAll(/<script[^>]+src=["']([^"']+)["']/g)){
     const url=match[1].replaceAll('&amp;','&');
     if (/^(?:https?:)?\/\//.test(url)) continue;
     const filename=url.split(/[?#]/)[0];
     assert.ok(fs.existsSync(path.join(root,filename)),`${name} references missing ${filename}`);
   }
 }
});
test('core release links and built-in example files resolve',()=>{
 for (const file of ['index.html','notation_editor.html'])
   assert.match(read(file),/href="release\.html"/);
 for (const example of ['examples/sample_two_voice.musicxml','examples/two_parts_tempo_chords.mid','examples/coordinate_notation_editor_example.json'])
   assert.ok(fs.existsSync(path.join(root,example)),`Missing ${example}`);
});
