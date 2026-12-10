/* Musical Coordinates | explicit, lossless-in-scope score-to-guitar-excerpt converter.
 * Does not infer harmonic center, key, or a composer's intended guitar fingering.
 * This subset permits at most six attacks at a common onset and 128 onset columns.
 */
(function(root,factory){const api=factory(root.MusicalTranslate||(typeof require==='function'?require('./translation_reader.js'):null),root.CoordinateEditor||(typeof require==='function'?require('./notation_editor_core.js'):null));if(typeof module==='object'&&module.exports)module.exports=api;if(root)root.ScoreToTab=api;})(typeof globalThis!=='undefined'?globalThis:this,function(T,E){'use strict';
 if(!T||!E)throw Error('Load translation_reader.js and notation_editor_core.js first.');
 const round=x=>Math.round(x*1000000)/1000000;
 const notesFor=parsed=>(parsed.notes||[]).map(n=>({
   ...n,group:`${n.track}:${n.channel}`,beat:round(Number.isFinite(n.onsetQ)?n.onsetQ:n.onsetTick/parsed.ppq),
   length:round(Number.isFinite(n.endQ)?n.endQ-n.onsetQ:(n.releaseTick-n.onsetTick)/parsed.ppq)
 })).sort((a,b)=>a.beat-b.beat||a.pitch-b.pitch||a.track-b.track||a.channel-b.channel);
 function preview(parsed,groups){const selected=new Set(groups),notes=notesFor(parsed).filter(n=>selected.has(n.group));const onsets=[...new Set(notes.map(n=>n.beat))];return {notes,starts:onsets,groupCount:selected.size,noteCount:notes.length,onsetCount:onsets.length};}
 function availablePositions(pitch){const out=[];for(let s=0;s<6;s++){const fret=pitch-T.stringPitches[s];if(Number.isInteger(fret)&&fret>=0&&fret<=E.MAX_FRET)out.push({string:s,fret});}return out;}
 function placementsAtOnset(notes){
   if(notes.length>6)throw Error(`There are ${notes.length} simultaneous note attacks at beat ${notes[0].beat}; this guitar editor has only six strings. Select fewer parts or a different excerpt. Nothing was imported.`);
   const candidates=notes.map((n,i)=>{
     let positions=availablePositions(n.pitch);
     if(positions.length===0)throw Error(`MIDI pitch ${n.pitch} at beat ${n.beat} is outside the playable E2–E6 guitar range (frets 0–24). Select another excerpt; nothing was imported.`);
     if(Number.isInteger(n.string)&&Number.isInteger(n.fret)&&n.string>=1&&n.string<=6){
       const preferred=5-(n.string-1),exact=positions.find(p=>p.string===preferred&&p.fret===n.fret);
       if(exact){positions=positions.map(p=>({...p,cost:p===exact?-100:0}));}
     }
     return positions.map(p=>({...p,index:i,cost:(p.cost||0)+Math.max(0,p.fret-12)*0.75 + p.fret*0.16+ Math.abs(p.string-(5*i/Math.max(1,notes.length-1)))*0.35})).sort((a,b)=>a.cost-b.cost);
   });
   let best=null,bestCost=Infinity;function visit(i,used,cost,result){if(cost>=bestCost)return;if(i===notes.length){best=result.slice();bestCost=cost;return;}
     for(const p of candidates[i]){if(used&(1<<p.string))continue;result.push(p);visit(i+1,used|(1<<p.string),cost+p.cost,result);result.pop();}}
   visit(0,0,0,[]);
   if(!best)throw Error(`The notes sounding at beat ${notes[0].beat} cannot be assigned to distinct standard-tuned guitar strings. Select fewer parts. Nothing was imported.`);
   return best;
 }
 function convert(parsed,selectedGroups,start=0,count=32,frameOverride=E.frame(4,6),title='Imported musical excerpt'){
   const p=preview(parsed,selectedGroups);
   if(p.noteCount===0)throw Error('Select at least one part containing notes.');
   if(!Number.isInteger(start)||start<0||start>=p.onsetCount)throw Error('Choose a valid first onset moment.');
   if(!Number.isInteger(count)||count<1||count>128)throw Error('Import 1–128 onset moments at a time.');
   const picked=p.starts.slice(start,start+count),chosen=new Set(picked),events=p.notes.filter(n=>chosen.has(n.beat));
   const cols=[];
   for(const [i,beat] of picked.entries()){
     const attacked=events.filter(n=>n.beat===beat),placements=placementsAtOnset(attacked);
     const c=E.makeColumn(beat,`import_${i+1}`);c.notes=placements.map((position,k)=>{
       const n=attacked[k];if(n.length<=0||n.length>128)throw Error(`A note at beat ${beat} has duration ${n.length}; only durations >0 and ≤128 beats are editable here. Nothing was imported.`);
       return {string:position.string,fret:position.fret,duration:n.length,frame:null,
        source:{format:parsed.sourceFormat||`MIDI type ${parsed.format}`,group:n.group,originalPitch:n.pitch,originalBeat:n.beat,originalDuration:n.length,measure:n.measure??null,part:n.part??n.track,voice:n.voice??null,writtenPitch:n.writtenPitch??null}};
     }).sort((a,b)=>a.string-b.string);
     cols.push(c);
   }
   // Detect overlapping uses of a physical string across successive note attacks.
   const clashes=[];let releases=Array(6).fill(-Infinity);
   for(const c of cols)for(const n of c.notes){if(releases[n.string]>c.beat+1e-6)clashes.push(`${T.stringNames[n.string]} at beat ${c.beat}`);releases[n.string]=c.beat+n.duration;}
   const doc={schema:E.SCHEMA,title:title.slice(0,110),globalFrame:{...frameOverride},sectionFrames:{},columns:cols,
    sourceTab:null,sourceChordText:null,timingBasis:'Imported source quarter-note beats; note-off durations retained',
    importInfo:{sourceFormat:parsed.sourceFormat||`MIDI type ${parsed.format}`,selectedGroups:[...selectedGroups],selectedOnsets:picked.length,totalOnsets:p.onsetCount,firstOnset:start+1,selectedNotes:events.length,sourceWarnings:(parsed.warnings||[]).slice(0,12),possibleStringSustainConflicts:clashes.slice(0,20)},
    history:[{kind:'import-source-excerpt',selectedGroups:[...selectedGroups],onsets:picked.length,notes:events.length}]};
   E.validate(doc);
   return {doc,totalNotes:events.length,onsets:picked.length,totalOnsets:p.onsetCount,clashes};
 }
 function moveFingering(doc,colIndex,currentString,newString){
   E.validate(doc);const out=JSON.parse(E.exportJSON(doc)),col=out.columns[colIndex];if(!col)throw Error('Unknown column.');
   const note=col.notes.find(n=>n.string===currentString);if(!note)throw Error('Select a sounding note.');
   if(col.notes.some(n=>n.string===newString&&n!==note))throw Error('The chosen guitar string is already occupied at that moment.');
   const pitch=T.stringPitches[note.string]+note.fret,fret=pitch-T.stringPitches[newString];
   if(!Number.isInteger(fret)||fret<0||fret>E.MAX_FRET)throw Error('That string cannot play this exact pitch within frets 0–24.');
   note.string=newString;note.fret=fret;col.notes.sort((a,b)=>a.string-b.string);out.history.push({kind:'change-fingering',column:col.id,pitch,from:currentString,to:newString});
   return E.validate(out);
 }
 return {notesFor,preview,availablePositions,placementsAtOnset,convert,moveFingering};
});
