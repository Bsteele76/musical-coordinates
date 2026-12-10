/* Musical Coordinates — v1 in-browser model-integrity audit.
 * Checks only the editor's modeled information, never asserts a score-source audit.
 * Dependency-free in Node and browser; does not mutate the score.
 */
(function(root, factory) {
 const api = factory(
   typeof module === 'object' && module.exports ? require('./notation_editor_core.js') : root.CoordinateEditor,
   typeof module === 'object' && module.exports ? require('./notation_editor_performance.js') : root.CoordinateScorePlayback
 );
 if (typeof module === 'object' && module.exports) module.exports = api;
 if (root) root.CoordinateIntegrity = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function(E, P) {
 'use strict';
 if (!E || !P) throw Error('Load coordinate editor core and performance model before the integrity check.');
 const copy = o => JSON.parse(JSON.stringify(o));
 function musicalEvents(doc) {
   E.validate(doc);
   return doc.columns.flatMap((col, column) => col.notes.map(n => ({
     column, beat: col.beat, duration: n.duration,
     midi: E.describeNote(doc, col, n).midi,
     string: n.string, fret: n.fret
   }))).sort((a,b) => a.beat-b.beat || a.column-b.column || a.string-b.string);
 }
 function soundEvents(doc) {
   return musicalEvents(doc).map(n=>[n.beat,n.duration,n.midi]).sort((a,b)=>a[0]-b[0] || a[2]-b[2] || a[1]-b[1]);
 }
 function playedEvents(doc) {
   return musicalEvents(doc).map(n=>[n.column,n.beat,n.duration,n.midi,n.string,n.fret]);
 }
 function sameSound(before, after) { return JSON.stringify(soundEvents(before))===JSON.stringify(soundEvents(after)); }
 function samePhysicalEvents(before, after) { return JSON.stringify(playedEvents(before))===JSON.stringify(playedEvents(after)); }
 function verify(doc) {
   E.validate(doc);
   const originals=musicalEvents(doc), timeline=P.timeline(doc);
   const errors=[], warnings=[];
   // Verify the playback timeline is derived from, and agrees with, the editor events.
   const expected=originals.map(n=>[n.column,n.beat,n.duration,n.midi,n.string,n.fret]).sort();
   const actual=timeline.events.map(n=>[n.columnIndex,n.beat,n.duration,n.midi,n.string,n.fret]).sort();
   if (JSON.stringify(expected)!==JSON.stringify(actual)) errors.push('Playback timeline differs from the editable note-event data.');
   const byString=new Map();
   for (const e of originals) {
     const previous=byString.get(e.string);
     if (previous && previous.end>e.beat+1e-6) warnings.push(`String ${e.string+1} still sustains at beat ${e.beat} (preceding note ends at ${Number(previous.end.toFixed(4))}).`);
     if (!previous || e.beat+e.duration>previous.end) byString.set(e.string,{end:e.beat+e.duration});
   }
   const serialized=E.exportJSON(doc);
   const reopened=E.importJSON(serialized);
   if (E.exportJSON(reopened)!==serialized) errors.push('Editable JSON did not round-trip exactly.');
   if (!samePhysicalEvents(doc,reopened)) errors.push('Sounding note or guitar position changed on JSON round-trip.');
   const frameOverrideCounts={column:0,note:0,section:Object.keys(doc.sectionFrames||{}).length};
   for(const c of doc.columns) { if(c.frame)frameOverrideCounts.column++;for(const n of c.notes)if(n.frame)frameOverrideCounts.note++; }
   return {ok:errors.length===0, modeledEvents:originals.length, moments:doc.columns.length,
     scoreEndBeat:timeline.endBeat, frameOverrideCounts, errors, warnings,
     sourceAudit:'NOT PERFORMED: source-score transcription, articulated notation, and real instrument performance are outside this check.'};
 }
 function assertSameSound(before,after,label='Reframe') {
   if (!sameSound(before,after)) throw Error(`${label} unexpectedly changed the sounding note pitches or timing.`);
   return true;
 }
 function assertSamePhysicalEvents(before,after,label='Relabel/reframe') {
   if (!samePhysicalEvents(before,after)) throw Error(`${label} unexpectedly changed pitches, frets, strings, or timing.`);
   return true;
 }
 return {verify, musicalEvents, soundEvents, playedEvents, sameSound, samePhysicalEvents, assertSameSound, assertSamePhysicalEvents};
});
