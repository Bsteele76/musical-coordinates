/* MusicXML 4.0 score-partwise pilot parser for Musical Coordinates.
 * Reads local uncompressed XML; does not execute scripts or fetch entities.
 * Normalizes written pitch, part/voice/staff, measure, tempo, rests, chords and ties.
 * This is a sounding-event viewer, not a complete engraving/import implementation.
 */
(function (root, factory) {
  const api=factory(); if(typeof module==='object'&&module.exports)module.exports=api;
  if(root)root.MusicalMusicXML=api;
})(typeof globalThis!=='undefined'?globalThis:this, function(){
'use strict';
const STEPS={C:0,D:2,E:4,F:5,G:7,A:9,B:11};
const MAX_CHARS=3*1024*1024,MAX_NOTES=30000,PPQ=480;
function direct(el,tag){return Array.from(el.children||[]).find(n=>n.localName===tag)||null;}
function children(el,tag){return Array.from(el.children||[]).filter(n=>n.localName===tag);}
function value(el,tag,def=''){const child=direct(el,tag);return child?child.textContent.trim():def;}
function number(el,tag,def=NaN){const v=Number(value(el,tag,def));return Number.isFinite(v)?v:def;}
function parse(text){
 if(typeof text!=='string'||!text.trim())throw Error('Choose an uncompressed MusicXML file (.musicxml or .xml).');
 if(text.length>MAX_CHARS)throw Error('MusicXML file exceeds the 3 MB viewer limit.');
 if(/<!\s*ENTITY/i.test(text)||/<!DOCTYPE[^>]*\[/i.test(text))throw Error('MusicXML entity declarations and internal DTD subsets are not accepted.');
 // Standard score-partwise external DTD headers are common; remove the header before DOMParser to avoid entity or network resolution.
 const sanitized=text.replace(/<!DOCTYPE\s+score-partwise\s+(?:(?:PUBLIC\s+"[^"]*"\s+"[^"]*")|(?:SYSTEM\s+"[^"]*"))?\s*>/i,'');
 if(/<!DOCTYPE/i.test(sanitized))throw Error('Unsupported MusicXML DOCTYPE. Export a score-partwise file.');
 if(typeof DOMParser==='undefined')throw Error('Your browser does not support XML parsing.');
 const xml=new DOMParser().parseFromString(sanitized,'application/xml');
 if(xml.querySelector('parsererror'))throw Error('Invalid XML syntax.');
 const root=xml.documentElement;
 if(root.localName!=='score-partwise')throw Error('Please export an uncompressed, partwise MusicXML score (.musicxml).');
 const parts=children(root,'part'), warnings=[];
 if(parts.length===0)throw Error('The score has no written parts.');
 if(parts.length>64)throw Error('More than 64 score parts; please export a smaller excerpt.');
 const meta=new Map();const partList=direct(root,'part-list');
 if(partList)for(const p of children(partList,'score-part'))meta.set(p.getAttribute('id'),value(p,'part-name','Part'));
 const perParts=[], maxMeasureLengths=[];let total=0;
 for(let partIndex=0;partIndex<parts.length;partIndex++){
  const part=parts[partIndex],measures=children(part,'measure');let divisions=1,transpose=0;
  let partRows=[],tempoRows=[],harmonyRows=[],voiceIDs=new Map();
  for(let m=0;m<measures.length;m++){
   const measure=measures[m];let cursor=0,lastChordStart=0,maxEnd=0;
   const measureN=measure.getAttribute('number')||String(m+1);
   for(const el of Array.from(measure.children)){
    const tag=el.localName;
    if(tag==='attributes'){
     const d=number(el,'divisions',divisions);if(Number.isFinite(d)&&d>0)divisions=d;
     const tr=direct(el,'transpose');if(tr){transpose=number(tr,'chromatic',0)+12*number(tr,'octave-change',0);}
     continue;
    }
    if(tag==='backup'||tag==='forward'){
     const move=number(el,'duration',0)/divisions;
     if(!Number.isFinite(move)||move<0)throw Error('Invalid backup/forward duration.');
     cursor=Math.max(0,cursor+(tag==='backup'?-move:move));maxEnd=Math.max(maxEnd,cursor);continue;
    }
    if(tag==='direction'||tag==='sound'){
     const sound=tag==='sound'?el:direct(el,'sound');
     let bpm=sound?Number(sound.getAttribute('tempo')):NaN;
     if(!(bpm>0)&&tag==='direction'){
       const dt=direct(el,'direction-type'),met=dt&&direct(dt,'metronome');
       if(met&&value(met,'beat-unit')==='quarter')bpm=number(met,'per-minute');
     }
     if(Number.isFinite(bpm)&&bpm>0&&bpm<=600)tempoRows.push({measureIndex:m,q:cursor,bpm});
     continue;
    }
    if(tag==='harmony'){
     const r=direct(el,'root'),step=r&&value(r,'root-step'),alter=r?number(r,'root-alter',0):0;
     if(step&&Object.prototype.hasOwnProperty.call(STEPS,step)){
      const kind=direct(el,'kind');harmonyRows.push({measureIndex:m,q:cursor,rootStep:step,rootAlter:alter,kind:kind?kind.textContent.trim():'',kindText:kind?.getAttribute('text')||''});
     }continue;
    }
    if(tag!=='note')continue;
    const grace=direct(el,'grace'),chord=direct(el,'chord'),duration=number(el,'duration',0)/divisions;
    const noteStart=chord?lastChordStart:cursor;
    if(!chord)lastChordStart=cursor;
    if(!Number.isFinite(duration)||duration<0)throw Error('Invalid MusicXML note duration.');
    if(!chord)cursor+=duration;
    maxEnd=Math.max(maxEnd,cursor,noteStart+duration);
    if(grace){warnings.push('Grace/cue timing is not reconstructed.');continue;}
    if(direct(el,'rest'))continue;
    const pitch=direct(el,'pitch');if(!pitch){warnings.push('Unpitched percussion or cue note skipped.');continue;}
    const step=value(pitch,'step'),octave=number(pitch,'octave'),alter=number(pitch,'alter',0);
    if(!Object.prototype.hasOwnProperty.call(STEPS,step)||!Number.isInteger(octave)||!Number.isInteger(alter)){
      warnings.push('A note with missing/unsupported written pitch was skipped.');continue;
    }
    const writtenPitch=12*(octave+1)+STEPS[step]+alter;
    const soundingPitch=writtenPitch+transpose;
    if(soundingPitch<0||soundingPitch>127){warnings.push('Notes beyond MIDI pitch 0–127 were skipped.');continue;}
    const voice=value(el,'voice','1'),staff=value(el,'staff','1'),voiceId=voice+':'+staff;
    if(!voiceIDs.has(voiceId))voiceIDs.set(voiceId,voiceIDs.size);
    const ties=children(el,'tie').map(x=>x.getAttribute('type'));
    const tech=direct(direct(el,'notations')||{children:[]},'technical');
    const string=tech?number(tech,'string'):NaN,fret=tech?number(tech,'fret'):NaN;
    partRows.push({measureIndex:m,measure:measureN,q:noteStart,lastingQ:duration,part:partIndex,voice,staff,channel:voiceIDs.get(voiceId),pitch:soundingPitch,writtenPitch,step,alter,octave,transpose,tieStart:ties.includes('start'),tieStop:ties.includes('stop'),string:Number.isInteger(string)?string:null,fret:Number.isInteger(fret)?fret:null,velocity:90});
    total++;if(total>MAX_NOTES)throw Error('Score contains more than 30,000 note events.');
   }
   maxMeasureLengths[m]=Math.max(maxMeasureLengths[m]||0,maxEnd);
  }
  perParts.push({name:meta.get(part.getAttribute('id'))||`Part ${partIndex+1}`,rows:partRows,tempos:tempoRows,harmonies:harmonyRows,voices:voiceIDs,measureCount:measures.length});
 }
 const measureStart=[];let quarter=0;
 for(let m=0;m<maxMeasureLengths.length;m++){measureStart[m]=quarter;quarter+=maxMeasureLengths[m]||0;}
 const tempi=[{q:0,bpm:120,order:-1}];let countTempo=0;
 for(const part of perParts)for(const t of part.tempos){tempi.push({q:(measureStart[t.measureIndex]||0)+t.q,bpm:t.bpm,order:countTempo++});}
 tempi.sort((a,b)=>a.q-b.q||a.order-b.order);
 const tempoMap=[];
 for(const ev of tempi){const prev=tempoMap[tempoMap.length-1];if(prev&&Math.abs(prev.q-ev.q)<1e-8){prev.bpm=ev.bpm;continue;}
  const ms=prev?prev.ms+60000*(ev.q-prev.q)/prev.bpm:0;
  tempoMap.push({q:ev.q,ms,bpm:ev.bpm,tick:Math.round(ev.q*PPQ),mpqn:Math.round(60000000/ev.bpm)});
 }
 function qToMs(q){let lo=0,hi=tempoMap.length-1;while(lo<hi){let mid=Math.ceil((lo+hi)/2);if(tempoMap[mid].q<=q)lo=mid;else hi=mid-1;}const r=tempoMap[lo];return r.ms+60000*(q-r.q)/r.bpm;}
 const rows=[];for(const part of perParts)for(const row of part.rows){
  const onsetQ=(measureStart[row.measureIndex]||0)+row.q;
  rows.push({...row,onsetQ,endQ:onsetQ+row.lastingQ});
 }
 rows.sort((a,b)=>a.onsetQ-b.onsetQ||a.part-b.part||a.channel-b.channel||a.pitch-b.pitch);
 const notes=[],openTies=new Map();
 for(const row of rows){const key=`${row.part}:${row.channel}:${row.pitch}`;let attached=false;
  if(row.tieStop&&openTies.has(key)){
   const prev=openTies.get(key);
   if(Math.abs(prev.endQ-row.onsetQ)<1e-5){prev.endQ=Math.max(prev.endQ,row.endQ);attached=true;if(!row.tieStart)openTies.delete(key);}
  }
  if(!attached){
   const note={...row};notes.push(note);if(row.tieStart)openTies.set(key,note);
  }else if(row.tieStart&&!openTies.has(key)){openTies.set(key,notes[notes.length-1]);}
 }
 if(!notes.length)throw Error('No supported sounding pitches found in this MusicXML score.');
 for(let i=0;i<notes.length;i++){
  const note=notes[i];note.id=i;note.track=note.part;
  note.onsetTick=Math.round(note.onsetQ*PPQ);note.releaseTick=Math.round(note.endQ*PPQ);
  note.onsetMs=qToMs(note.onsetQ);note.releaseMs=qToMs(note.endQ);
 }
 const tracks=perParts.map((p,i)=>({index:i,name:p.name,channels:Array.from(p.voices.values())}));
 const groups=[];for(let i=0;i<perParts.length;i++){
  const p=perParts[i];for(const [key,ch] of p.voices){const count=notes.filter(n=>n.track===i&&n.channel===ch).length;
    if(count)groups.push({id:`${i}:${ch}`,track:i,channel:ch,name:`${p.name} · ${key.replace(':',' / staff ')}`,count});
  }
 }
 const harmonies=perParts.flatMap((p,i)=>p.harmonies.map(h=>({...h,part:i,onsetQ:(measureStart[h.measureIndex]||0)+h.q}))); 
 if(rows.some(n=>n.transpose!==0))warnings.push('Instrument transposition was applied to playback; written pitch and spelling remain in the event metadata.');
 if(rows.some(n=>n.tieStart||n.tieStop))warnings.push('Adjacent sounding tied notes were merged; individual notated tie segments remain outside the player model.');
 if(harmonies.length)warnings.push('Written chord symbols are retained as metadata but not interpreted as additional sounding notes.');
 if(root.querySelector('repeat, ending'))warnings.push('Repeat bars/endings are not unfolded into performance order.');
 warnings.push('Engraving, articulations, dynamics, lyrics, slurs and exact notated score layout are not reproduced.');
 const durationMs=Math.max(qToMs(quarter),...notes.map(n=>n.releaseMs));
 return {format:'musicxml',sourceFormat:'MusicXML score-partwise',ppq:PPQ,tracks,groups,notes,tempoMap,durationMs,totalTicks:Math.round(quarter*PPQ),warnings:Array.from(new Set(warnings)),harmonies,measureStart,metadata:{title:value(direct(root,'work')||{},'work-title',value(root,'movement-title','')),parts:parts.length,measures:maxMeasureLengths.length},tickToMs:tick=>qToMs(tick/PPQ)};
}
return {parse};
});
