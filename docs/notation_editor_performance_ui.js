/* Shared editing-to-playback controller. This module does not mutate the score.
   The registered document remains the only musical data source. */
(function(root,factory){const api=factory(root.CoordinateScorePlayback,root.CoordinateEditor,root.MusicalTranslate);root.CoordinatePerformanceDock=api;})(typeof globalThis!=='undefined'?globalThis:this,function(P,E,T){'use strict';
 if(!P||!E||!T)throw Error('Coordinate performance modules missing');
 const $=id=>document.getElementById(id),el=(tag,text,cls)=>{const x=document.createElement(tag);if(text!==undefined&&text!==null)x.textContent=String(text);if(cls)x.className=cls;return x;};
 const sNames=['B1','B2','B3','T','A','S'];const mod=(a,b)=>((a%b)+b)%b;
 function mount({getDoc,getSelection,onFocusColumn}){
  let doc=getDoc(),t=P.timeline(doc),sig=P.signature(doc),cursor=doc.columns[0].beat||0;
  let playing=false,startedWall=0,raf=0,ctx=null,voices=new Set(),scheduled=new Set(),lastVisual='',globeReady=false,globe=null,auditionNodes=new Set();
  const originOk=location.protocol!=='file:'&&location.origin!=='null';
  const tempo=()=>{const n=Number($('mc-bpm').value);return Number.isFinite(n)?Math.max(40,Math.min(240,n)):110;};
  const speed=()=>Number($('mc-speed').value)||1;
  const secPerBeat=()=>60/(tempo()*speed());
  const soundOn=()=>$('mc-sound').checked;
  const audioContext=()=>{try{ctx=ctx||new(window.AudioContext||window.webkitAudioContext)();if(ctx.state==='suspended')ctx.resume();return ctx;}catch(e){$('mc-sound').checked=false;status('Audio unavailable; visual playback remains available.');return null;}};
  const status=(message)=>{$('mc-play-status').textContent=message;};
  function stopVoices(collection){if(!ctx)return;const now=ctx.currentTime;for(const osc of collection){try{osc.stop(now+0.018);}catch(e){} }collection.clear();}
  function stopAllAudio(){stopVoices(voices);stopVoices(auditionNodes);}
  function tone(midi,start,duration,order=0,target=voices){if(!soundOn())return;const ac=audioContext();if(!ac)return;const startTime=Math.max(ac.currentTime+.002,start),len=Math.max(.035,duration);const osc=ac.createOscillator(),gain=ac.createGain();
   osc.type=order%2?'triangle':'sine';osc.frequency.value=440*Math.pow(2,(midi-69)/12);const level=.062/(1+0.15*order);
   gain.gain.setValueAtTime(.0002,startTime);gain.gain.exponentialRampToValueAtTime(level,startTime+.018);gain.gain.setValueAtTime(level*.72,startTime+Math.max(.03,len-.06));gain.gain.exponentialRampToValueAtTime(.0002,startTime+len);
   osc.connect(gain).connect(ac.destination);osc.start(startTime);osc.stop(startTime+len+.025);target.add(osc);osc.addEventListener('ended',()=>target.delete(osc));
  }
  function audition(){stopVoices(auditionNodes);doc=getDoc();t=P.timeline(doc);const index=getSelection().col,c=doc.columns[Math.max(0,Math.min(doc.columns.length-1,index))];
   if(!c||!c.notes.length){status(`Moment ${index+1} is empty. Enter a fret to hear it.`);return;}
   const ac=soundOn()?audioContext():null;const start=ac?ac.currentTime+.04:0;
   c.notes.forEach((n,i)=>tone(T.stringPitches[n.string]+n.fret,start,.67,i,auditionNodes));
   status(`Audition: moment ${index+1}, ${c.notes.length} sounding note${c.notes.length===1?'':'s'}${!soundOn()?' (sound off)':''}.`);
  }
  function pause(message){if(playing){cursor=Math.min(t.endBeat,Math.max(0,(performance.now()-startedWall)/1000/secPerBeat()));playing=false;cancelAnimationFrame(raf);raf=0;}stopVoices(voices);scheduled.clear();$('mc-play').textContent='▶ Play score';if(message)status(message);sync(true);}
  function stop(){pause();cursor=doc.columns[0].beat||0;sync(true);status('Stopped. The editor document has not changed.');}
  function seek(beat,focus=true){pause();cursor=Math.max(0,Math.min(t.endBeat,Number(beat)||0));if(focus)onFocusColumn(P.columnAt(doc,cursor));sync(true);status(`Moved to beat ${cursor.toFixed(2)}. Press Play or audition a chord.`);}
  function step(dir){const onsets=t.onsets;const eps=1e-8;const target=dir>0?(onsets.find(b=>b>cursor+eps)??t.endBeat):([...(onsets.filter(b=>b<cursor-eps))].pop()??0);seek(target);}
  function scheduleAt(position){if(!soundOn()||!playing)return;const ac=audioContext();if(!ac)return;const ahead=0.16/secPerBeat();
   for(const [i,event] of t.events.entries()){if(scheduled.has(i)||event.end<=position+1e-8||event.beat>position+ahead)continue;
    const begin=Math.max(event.beat,position),when=ac.currentTime+Math.max(.005,(begin-position)*secPerBeat());const duration=(event.end-begin)*secPerBeat();
    tone(event.midi,when,duration,event.string,voices);scheduled.add(i);
   }
  }
  function tick(now){if(!playing)return;cursor=Math.min(t.endBeat,Math.max(0,(now-startedWall)/1000/secPerBeat()));
   if(cursor>=t.endBeat-1e-8){if($('mc-loop').checked){stopVoices(voices);scheduled.clear();cursor=0;startedWall=performance.now();}else{pause('Reached the end of the score.');return;}}
   scheduleAt(cursor);sync();raf=requestAnimationFrame(tick);
  }
  function play(){if(playing){pause('Paused.');return;}
   doc=getDoc();t=P.timeline(doc);if(!t.events.length){status('Enter a note before starting playback.');return;}
   if(cursor>=t.endBeat-.00001)cursor=0;
   if(soundOn())audioContext();
   playing=true;scheduled.clear();startedWall=performance.now()-cursor*secPerBeat()*1000;$('mc-play').textContent='❚❚ Pause';status(`Playing at ${tempo()} BPM × ${speed()} using the editable score.`);scheduleAt(cursor);raf=requestAnimationFrame(tick);
  }
  function labelColor(string){return P.COLORS[string%P.COLORS.length];}
  function renderActiveNotes(events){const area=$('mc-live-notes');area.replaceChildren();if(!events.length){area.append(el('span','No notes sounding at this beat.','tiny'));return;}
   for(const e of events){const c=doc.columns[e.columnIndex],d=E.describeNote(doc,c,c.notes.find(n=>n.string===e.string)),chip=el('div',null,'mc-live-note');chip.style.setProperty('--voice',labelColor(e.string));const strong=el('b',`${sNames[e.string]} · fret ${e.fret} · ${T.midiName(e.midi)} · ${d.solfa} (${d.point})`),detail=el('small',`Frame ${d.frame.collection}:${d.frame.home} (${d.frameOrigin}) · ${e.duration} beat(s) · starts ${e.beat}`);chip.append(strong,detail);area.append(chip);}
  }
  function renderBelt(events,frame){const area=$('mc-belt');area.replaceChildren();const counts=new Map();for(const e of events){const p=mod(e.midi,12);counts.set(p,(counts.get(p)||0)+1);}for(const slot of P.slots(frame.collection)){const x=el('div',null,'mc-slot'+([1,3,6,8,10].includes(slot.index)?' ocean':'')+(counts.has(slot.pitchClass)?' on':''));x.append(el('b',slot.solfa),el('small',slot.point),el('em',T.toName(slot.pitchClass)));if(counts.get(slot.pitchClass)>1)x.append(el('small',`${counts.get(slot.pitchClass)} notes`));area.append(x);}}
  function renderTorus(events,frame){const area=$('mc-torus');area.replaceChildren();const pcs=new Set(events.map(e=>mod(e.midi,12)));const activeSlot=new Set(events.map(e=>T.location(e.midi,frame.collection).slot));const fragment=document.createDocumentFragment();for(let y=0;y<12;y++)for(let x=0;x<12;x++){const pc=P.torusPitchClass(frame.collection,x,y);const cell=el('div',null,'mc-torus-cell'+(pcs.has(pc)?' hot':'')+([1,3,6,8,10].includes(mod(pc-T.pitchForSlot(0,frame.collection),12))?' ocean':''));cell.title=`x=${x}, y=${y}: ${T.toName(pc)} · ${T.location(pc,frame.collection).sol}`;cell.textContent=pcs.has(pc)?'●':'·';fragment.append(cell);}area.append(fragment);}
  function renderFretboard(events){const area=$('mc-fretboard');area.replaceChildren();const start=Number($('mc-fret-window').value)||0;area.append(el('span','String','mc-fret-cell header'));for(let fret=start;fret<=start+12;fret++)area.append(el('span',String(fret),'mc-fret-cell header'));
   const lookup=new Map(P.visibleGuitar(events,start,12).map(p=>[`${p.string}:${p.fret}`,p]));for(let str=0;str<6;str++){area.append(el('span',`${sNames[str]} · ${T.stringTuning[str]}`,'mc-fret-label'));for(let fret=start;fret<=start+12;fret++){const p=lookup.get(`${str}:${fret}`);const cell=el('span',p.played.length?'●':p.matching.length?'◦':'·','mc-fret-cell'+(p.played.length?' played':p.matching.length?' match':''));cell.title=`${sNames[str]}, fret ${fret}: ${T.midiName(p.midi)}${p.played.length?' · played here':p.matching.length?' · alternative exact pitch':''}`;area.append(cell);}}
  }
  function drawGlobe(events,frame){const iframe=$('mc-globe');if(!globeReady||!iframe.contentWindow)return;const valid=events.filter(e=>e.midi>=28&&e.midi<=96).slice(0,3);const vs=valid.map(e=>{const prev=P.previousForString(t,e);return {name:sNames[e.string],midi:e.midi,from:prev&&prev.midi>=28&&prev.midi<=96?prev.midi:e.midi,to:e.midi,color:labelColor(e.string)};});const payload={type:'mc:performance-frame',collection:frame.collection,home:frame.home,register:0,voices:vs,progress:1};iframe.contentWindow.postMessage(payload,originOk?location.origin:'*');}
  function highLightScore(events,col){for(const head of document.querySelectorAll('#score-grid .col-head'))head.classList.toggle('mc-playing-heading',Number(head.dataset.col)===col);const live=new Set(events.map(e=>`${e.columnIndex}:${e.string}`));for(const cell of document.querySelectorAll('#score-grid .tabcell'))cell.classList.toggle('mc-playing-cell',live.has(`${cell.dataset.col}:${cell.dataset.string}`));}
  function sync(force=false){doc=getDoc();const state=P.derivedAt(doc,t,cursor),notes=state.events,frame=state.frame;
   $('mc-scrub').value=String(Math.round(1000*cursor/t.endBeat));$('mc-readout').textContent=`Beat ${cursor.toFixed(2)} / ${t.endBeat.toFixed(2)}`;
   const visualKey=JSON.stringify([notes.map(e=>[e.columnId,e.string,e.midi,e.beat,e.end,e.frame]),frame.collection,frame.home,state.columnIndex,Number($('mc-fret-window').value),doc.globalFrame]);
   if(force||lastVisual!==visualKey){lastVisual=visualKey;$('mc-current-frame').textContent=`Current view frame ${frame.collection}:${frame.home}`;const c=doc.columns[state.columnIndex];$('mc-current-chord').textContent=`Moment ${state.columnIndex+1} · ${c?.standardChord?'Chord '+c.standardChord+' · ':''}${c?.constructionCode?'Construction '+c.constructionCode+' · ':''}${notes.length} sounding note${notes.length===1?'':'s'}`;
    $('mc-timing-hint').textContent=doc.timingBasis.includes('symbol')?'· Timing is symbolic until manually edited.':'';
    renderActiveNotes(notes);renderBelt(notes,frame);renderTorus(notes,frame);renderFretboard(notes);drawGlobe(notes,frame);highLightScore(notes,state.columnIndex);
   }
  }
  function refresh(){const next=getDoc(),nextSig=P.signature(next),changed=nextSig!==sig;
   if(changed&&playing)pause('The score changed. Playback paused so the next Play uses your revised notes.');
   const old=doc;doc=next;t=P.timeline(doc);sig=nextSig;cursor=Math.max(0,Math.min(cursor,t.endBeat));lastVisual='';sync(true);
   if(changed&&$('mc-auto-audition').checked&&!playing){audition();}
  }
  function focusColumn(index){if(playing)return;const c=getDoc().columns[index];if(!c)return;cursor=c.beat;lastVisual='';sync(true);}
  const globeFrame=$('mc-globe');globeFrame.addEventListener('load',()=>{globeReady=true;lastVisual='';sync(true);});
  $('mc-play').addEventListener('click',play);$('mc-stop').addEventListener('click',stop);$('mc-audition').addEventListener('click',audition);
  $('mc-prev').addEventListener('click',()=>step(-1));$('mc-next').addEventListener('click',()=>step(1));$('mc-scrub').addEventListener('input',()=>seek(t.endBeat*Number($('mc-scrub').value)/1000));
  for(const id of ['mc-bpm','mc-speed'])$(id).addEventListener('change',()=>{if(playing)pause('Playback paused after speed or tempo change. Press Play to resume at the same beat.');else sync(true);});
  $('mc-fret-window').addEventListener('change',()=>{lastVisual='';sync(true);});$('mc-sound').addEventListener('change',()=>{if(!soundOn())stopAllAudio();});
  // Keep visual state visible and accurate even if the external planet page is unavailable.
  sync(true);
  return {refresh,focusColumn,audition,pause,stop,seek,getState:()=>({playing,cursor,events:t.events.length,endBeat:t.endBeat})};
 }
 return {mount};
});
