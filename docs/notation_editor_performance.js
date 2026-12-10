/* Musical Coordinates: event-preserving timeline for the editable tablature.
   Pure and testable in Node or browser. Musical pitch is derived solely from string/fret;
   frames are metadata and NEVER retune a note. */
(function(root,factory){const api=factory(typeof module==='object'&&module.exports?require('./notation_editor_core.js'):root.CoordinateEditor,typeof module==='object'&&module.exports?require('./translation_reader.js'):root.MusicalTranslate);if(typeof module==='object'&&module.exports)module.exports=api;if(root)root.CoordinateScorePlayback=api;})(typeof globalThis!=='undefined'?globalThis:this,function(E,T){'use strict';
 if(!E||!T)throw Error('Notation core and translation model are required');
 const COLORS=['#ffcf70','#48e5bb','#81c8ff','#ff87bc','#c5a5ff','#fa9b60'];
 const mod=(v,n)=>((v%n)+n)%n;
 function timeline(doc){E.validate(doc);const events=[];let endBeat=0;
  for(const [columnIndex,col] of doc.columns.entries()){
   endBeat=Math.max(endBeat,col.beat);
   for(const n of col.notes){const desc=E.describeNote(doc,col,n);
    const event={columnIndex,columnId:col.id,string:n.string,fret:n.fret,midi:desc.midi,beat:col.beat,end:col.beat+n.duration,duration:n.duration,frame:desc.frame,point:desc.point,solfa:desc.solfa,chord:col.standardChord||'',construction:col.constructionCode||''};
    events.push(event);endBeat=Math.max(endBeat,event.end);
   }
  }
  events.sort((a,b)=>a.beat-b.beat||a.string-b.string||a.columnIndex-b.columnIndex);
  return {events,endBeat:Math.max(1,endBeat,doc.columns[doc.columns.length-1].beat+1),onsets:[...new Set(doc.columns.map(c=>c.beat))].sort((a,b)=>a-b),columns:doc.columns.length};
 }
 function activeAt(t,beat){return t.events.filter(e=>e.beat<=beat+1e-8&&beat<e.end-1e-8);}
 function columnAt(doc,beat){let idx=0;for(let i=0;i<doc.columns.length;i++){if(doc.columns[i].beat<=beat+1e-8)idx=i;else break;}return idx;}
 function frameAt(doc,beat){return E.effectiveFrame(doc,doc.columns[columnAt(doc,beat)]);}
 function previousForString(t,event){let prev=null;for(const e of t.events){if(e===event)break;if(e.string===event.string&&e.beat<event.beat)prev=e;}return prev;}
 function derivedAt(doc,t,beat){const events=activeAt(t,beat);return {events,frame:frameAt(doc,beat),columnIndex:columnAt(doc,beat),beat};}
 function signature(doc){return JSON.stringify(doc.columns.map(c=>[c.beat,c.notes.map(n=>[n.string,n.fret,n.duration]) ]));}
 function slots(collection){return Array.from({length:12},(_,i)=>({index:i,pitchClass:mod(T.pitchForSlot(0,collection)+i,12),solfa:T.location(T.pitchForSlot(0,collection)+i,collection).sol,point:T.location(T.pitchForSlot(0,collection)+i,collection).number}));}
 function torusPitchClass(collection,x,y){return mod(T.pitchForSlot(0,collection)+x+5*y,12);}
 function visibleGuitar(events,startFret=0,span=12){const out=[];for(let string=0;string<6;string++)for(let fret=startFret;fret<=Math.min(24,startFret+span);fret++){const midi=T.stringPitches[string]+fret;out.push({string,fret,midi,matching:events.filter(e=>e.midi===midi),played:events.filter(e=>e.string===string&&e.fret===fret)});}return out;}
 function validateBeat(doc,beat){return Math.max(0,Math.min(timeline(doc).endBeat,Number.isFinite(beat)?beat:0));}
 return {COLORS,timeline,activeAt,columnAt,frameAt,previousForString,derivedAt,signature,slots,torusPitchClass,visibleGuitar,validateBeat};
});
