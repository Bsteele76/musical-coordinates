/* Musical Coordinates capture model v1: pitched note-on/off events, step chords,
 * and all-or-nothing conversion to the registered six-string editor document.
 * No audio waveform or microphone recording, no automatic key inference. */
(function(root,factory){const api=factory(typeof module==='object'&&module.exports?require('./notation_editor_core.js'):root.CoordinateEditor,typeof module==='object'&&module.exports?require('./score_to_tab_import.js'):root.ScoreToTab,typeof module==='object'&&module.exports?require('./translation_reader.js'):root.MusicalTranslate);if(typeof module==='object'&&module.exports)module.exports=api;if(root)root.CoordinateCapture=api;})(typeof globalThis!=='undefined'?globalThis:this,function(E,G,T){'use strict';
 if(!E||!G||!T)throw Error('Load editor core, score-to-tab, and musical translator before capture.');
 const r6=n=>Math.round(n*1e6)/1e6;
 function requirePitch(p){if(!Number.isInteger(p)||p<0||p>127)throw Error('MIDI pitch must be an integer 0–127.');return p;}
 const keyFor=(source,channel,pitch)=>`${source}|${channel}|${pitch}`;
 function recorder(bpm=110){
  if(!(bpm>=40&&bpm<=240))throw Error('Recording BPM must be 40–240.');
  let begin=null,armed=false,held=new Map(),events=[];
  function noteOff(pitch,timeMs,source='screen',channel=0){requirePitch(pitch);const k=keyFor(source,channel,pitch),n=held.get(k);if(!n)return false;
   held.delete(k);const b=Math.max(0,(n.start-begin)*bpm/60000),end=Math.max(n.start+25,timeMs);
   events.push({pitch,beat:r6(b),duration:r6((end-n.start)*bpm/60000),source,channel,velocity:n.velocity});return true;
  }
  function noteOn(pitch,timeMs,source='screen',channel=0,velocity=100){requirePitch(pitch);if(!armed)return false;
   if(!Number.isFinite(timeMs))throw Error('Invalid event timestamp.');
   const k=keyFor(source,channel,pitch);if(held.has(k))noteOff(pitch,timeMs,source,channel);
   held.set(k,{source,channel,pitch,start:Math.max(timeMs,begin),velocity:Math.max(1,Math.min(127,velocity))});return true;
  }
  function start(timeMs){if(!Number.isFinite(timeMs))throw Error('Invalid recording start.');begin=timeMs;armed=true;held=new Map();events=[];}
  function stop(timeMs){if(armed){for(const n of [...held.values()])noteOff(n.pitch,timeMs,n.source,n.channel);armed=false;}return read();}
  function read(){return events.map(n=>({...n})).sort((a,b)=>a.beat-b.beat||a.pitch-b.pitch||a.channel-b.channel);}
  function elapsed(timeMs){return begin===null?0:r6(Math.max(0,timeMs-begin)*bpm/60000);}
  return {start,stop,noteOn,noteOff,read,elapsed,get recording(){return armed;},get activeCount(){return held.size;}};
 }
 function quantize(events,grid=0.25){if(![0,.25,.5,1].includes(grid))throw Error('Quantization must be Off, ¼, ½, or 1 beat.');if(!Array.isArray(events))throw Error('Expected a capture-event list.');
  return events.map((e,i)=>{requirePitch(e.pitch);if(!Number.isFinite(e.beat)||e.beat<0||!Number.isFinite(e.duration)||e.duration<=0)throw Error(`Captured note ${i+1} has invalid timing.`);
   const start=grid?r6(Math.round(e.beat/grid)*grid):r6(e.beat),rawEnd=e.beat+e.duration,end=grid?r6(Math.round(rawEnd/grid)*grid):r6(rawEnd),duration=Math.max(grid||.01,r6(end-start));
   if(duration>128)throw Error('A captured note exceeds the editor limit of 128 beats.');
   return {pitch:e.pitch,beat:start,duration:r6(duration),source:String(e.source||'keyboard').slice(0,50),channel:Number.isInteger(e.channel)?e.channel:0,velocity:Number.isInteger(e.velocity)?e.velocity:100};
  }).sort((a,b)=>a.beat-b.beat||a.pitch-b.pitch||a.channel-b.channel);
 }
 function toColumns(events,prefix='capture'){
  if(!events.length)throw Error('Record at least one note first. Nothing changed.');const starts=[...new Set(events.map(n=>n.beat))].sort((a,b)=>a-b);
  if(starts.length>128)throw Error(`This take has ${starts.length} onset moments; the editor supports 128 at once. Use a shorter take or a coarser grid. Nothing changed.`);
  return starts.map((beat,i)=>{
   const group=events.filter(n=>n.beat===beat),assigned=G.placementsAtOnset(group.map(n=>({pitch:n.pitch,beat:n.beat,length:n.duration})));
   const col=E.makeColumn(beat,`${prefix}_${i+1}_${Math.floor(Math.random()*1e7)}`);
   col.notes=group.map((n,k)=>({string:assigned[k].string,fret:assigned[k].fret,duration:n.duration,frame:null,source:{format:'live-note-capture',source:n.source,channel:n.channel,originalPitch:n.pitch,originalBeat:n.beat,originalDuration:n.duration,velocity:n.velocity}})).sort((a,b)=>a.string-b.string);
   return col;
  });
 }
 function applyTake(doc,captured,settings={}){
  E.validate(doc);const grid=settings.grid===undefined?.25:Number(settings.grid),mode=settings.mode||'append';if(!['append','replace'].includes(mode))throw Error('Capture destination must be append or replace.');
  const notes=quantize(captured,grid);const cols=toColumns(notes);
  const out=JSON.parse(E.exportJSON(doc));
  if(mode==='replace'){
   out.columns=cols;out.sectionFrames={};out.sourceTab=null;out.sourceChordText=null;
  }else{
   if(out.columns.length+cols.length>E.MAX_COLS)throw Error(`Adding ${cols.length} moments would exceed 128 columns; nothing was changed.`);
   const end=Math.max(...out.columns.flatMap(c=>[c.beat,...c.notes.map(n=>c.beat+n.duration)]));
   const offset=r6(Math.ceil((end-1e-8)*4)/4);
   cols.forEach(c=>{c.beat=r6(c.beat+offset);});out.columns.push(...cols);
  }
  out.timingBasis='Beat durations recorded at the chosen capture BPM; source offsets and quantization noted in history';
  out.history=Array.isArray(out.history)?out.history:[];
  out.history.push({kind:'record-note-performance',mode,grid,events:notes.length,columns:cols.length,bpm:settings.bpm||null});
  return E.validate(out);
 }
 function addStepChord(doc,columnIndex,pitches,duration=1){
  E.validate(doc);if(!Number.isInteger(columnIndex)||!doc.columns[columnIndex])throw Error('Choose a valid tablature moment.');
  if(!Array.isArray(pitches)||pitches.length===0)throw Error('Choose one or more piano notes before inserting the step chord.');
  if(!Number.isFinite(duration)||duration<=0||duration>128)throw Error('Step duration must be between 0 and 128 beats.');
  const out=JSON.parse(E.exportJSON(doc)),col=out.columns[columnIndex],existingStrings=new Set(col.notes.map(n=>n.string));
  const incoming=pitches.map(requirePitch);
  if(col.notes.length+incoming.length>6)throw Error('This chord would exceed the six guitar strings. Nothing changed.');
  // Preserve existing fingerings exactly; only place new notes on unused strings.
  const choices=incoming.map(pitch=>G.availablePositions(pitch).filter(p=>!existingStrings.has(p.string)).sort((a,b)=>a.fret-b.fret||a.string-b.string));
  if(choices.some(x=>!x.length))throw Error('One or more notes are not playable on an available string within frets 0–24. Nothing changed.');
  let best=null,bestCost=Infinity;
  function search(i,used,placements,cost){if(cost>=bestCost)return;if(i===choices.length){best=placements.slice();bestCost=cost;return;}for(const pos of choices[i]){if(used.has(pos.string))continue;used.add(pos.string);placements.push(pos);search(i+1,used,placements,cost+pos.fret*.1+Math.max(0,pos.fret-12));placements.pop();used.delete(pos.string);}}
  search(0,new Set(existingStrings),[],0);
  if(!best)throw Error('These notes cannot occupy distinct remaining guitar strings; nothing changed.');
  incoming.forEach((pitch,i)=>col.notes.push({string:best[i].string,fret:best[i].fret,duration,frame:null,source:{format:'step-entry',originalPitch:pitch}}));col.notes.sort((a,b)=>a.string-b.string);
  out.history.push({kind:'insert-step-chord',column:col.id,pitches:incoming,duration});return E.validate(out);
 }
 function advanceMoment(doc,columnIndex,step=1){E.validate(doc);if(!Number.isFinite(step)||step<=0||step>128)throw Error('Step length must be positive and at most 128 beats.');if(columnIndex<doc.columns.length-1)return {doc,index:columnIndex+1};
  const out=E.addColumn(doc,columnIndex),current=out.columns[columnIndex],next=out.columns[columnIndex+1];next.beat=r6(current.beat+step);return {doc:E.validate(out),index:columnIndex+1};
 }
 // MIDI 1.0 channel voice note-on/off. A note-on with velocity 0 is note-off.
 function parseMidiMessage(bytes){if(!bytes||bytes.length<3)return null;const status=bytes[0]&0xf0,channel=bytes[0]&0x0f,pitch=bytes[1],velocity=bytes[2];if((status!==0x90&&status!==0x80)||pitch>127||velocity>127)return null;return {type:status===0x90&&velocity>0?'on':'off',pitch,channel,velocity};}
 return {recorder,quantize,toColumns,applyTake,addStepChord,advanceMoment,parseMidiMessage};
});
