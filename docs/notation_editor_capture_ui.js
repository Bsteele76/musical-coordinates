/* Live note capture and step-entry for Musical Coordinates. No cloud upload, no audio recording.
   Site-level MIDI permissions are requested only from the user's Connect click. */
(function(root,factory){const api=factory(root.CoordinateCapture,root.CoordinateEditor,root.MusicalTranslate);root.CoordinateCaptureDock=api;})(typeof globalThis!=='undefined'?globalThis:this,function(C,E,T){'use strict';
 if(!C||!E||!T)throw Error('Capture core, editor, and pitch vocabulary must be loaded.');
 const $=id=>document.getElementById(id),node=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined&&text!==null)e.textContent=String(text);if(cls)e.className=cls;return e;};
 const names=['C','C♯','D','D♯','E','F','F♯','G','G♯','A','A♯','B'];const white=new Set([0,2,4,5,7,9,11]);
 const nameOf=m=>`${names[m%12]}${Math.floor(m/12)-1}`;
 function mount({getDoc,getSelection,applyChange,focusColumn,pausePlayback}){
  let recording=null,finished=[],takeBpm=null,pending=new Set(),ac=null,activeVoices=new Map(),midiAccess=null,selectedInput=null,timer=0,pressedKeys=new Set();
  const captureStatus=(message,type='')=>{const x=$('capture-status');x.textContent=message;x.className='status'+(type?' '+type:'');};
  const mode=()=> $('capture-mode').value;
  const currentBpm=()=>{const v=Number($('capture-bpm').value);if(!Number.isFinite(v)||v<40||v>240)throw Error('Enter a capture tempo between 40 and 240 BPM.');return v;};
  const keyFor=(source,channel,pitch)=>`${source}:${channel}:${pitch}`;
  function audio(){try{ac=ac||new(window.AudioContext||window.webkitAudioContext)();if(ac.state==='suspended')ac.resume().catch(()=>{});return ac;}catch(e){return null;}}
  function previewOn(pitch,source,channel){const ctx=audio();if(!ctx)return;const k=keyFor(source,channel,pitch);previewOff(pitch,source,channel);
   const osc=ctx.createOscillator(),gain=ctx.createGain();osc.type='triangle';osc.frequency.value=440*Math.pow(2,(pitch-69)/12);const now=ctx.currentTime;
   gain.gain.setValueAtTime(.0001,now);gain.gain.exponentialRampToValueAtTime(.08,now+.02);osc.connect(gain).connect(ctx.destination);osc.start();activeVoices.set(k,{osc,gain});
  }
  function previewOff(pitch,source,channel){const k=keyFor(source,channel,pitch),v=activeVoices.get(k);if(!v||!ac)return;activeVoices.delete(k);try{v.gain.gain.cancelScheduledValues(ac.currentTime);v.gain.gain.setTargetAtTime(.0001,ac.currentTime,.025);v.osc.stop(ac.currentTime+.16);}catch(e){}}
  function stopSounds(){for(const k of [...activeVoices.keys()]){const [pitch,...rest]=k.split(':').reverse();const n=Number(pitch);const channel=Number(rest[0]);const source=rest.slice(1).reverse().join(':');previewOff(n,source,channel);}}
  function refreshPiano(){const base=Number($('capture-key-base').value),area=$('capture-keys');area.replaceChildren();for(let oct=0;oct<2;oct++){
   const group=node('div',null,'mc-keyrow');for(let i=0;i<12;i++){
    const pitch=base+oct*12+i,pc=pitch%12,k=node('button',null,'mc-key'+(white.has(pc)?'':' black'));k.type='button';k.dataset.pitch=String(pitch);
    k.setAttribute('aria-label',`Play ${nameOf(pitch)}`);k.append(node('span',nameOf(pitch)),node('small',`MIDI ${pitch}`));
    if(pending.has(pitch))k.classList.add('pending');
    const down=e=>{e.preventDefault();if(e.pointerId!==undefined&&k.setPointerCapture)try{k.setPointerCapture(e.pointerId);}catch(_){}noteOn(pitch,'screen',0,95);};
    const up=e=>{e.preventDefault();noteOff(pitch,'screen',0);};
    k.addEventListener('pointerdown',down);k.addEventListener('pointerup',up);k.addEventListener('pointercancel',up);k.addEventListener('lostpointercapture',up);
    k.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&!e.repeat){e.preventDefault();noteOn(pitch,'screen',0,95);}});
    k.addEventListener('keyup',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();noteOff(pitch,'screen',0);}});
    group.append(k);
   }area.append(group);
  }}
  function updateKeys(){for(const k of document.querySelectorAll('#capture-keys .mc-key'))k.classList.toggle('pending',pending.has(Number(k.dataset.pitch)));}
  function pendingView(){const target=$('capture-step-chord');target.replaceChildren();if(!pending.size){target.append(node('span','Choose notes on the keyboard above.'));return;}
   for(const pitch of [...pending].sort((a,b)=>a-b))target.append(node('span',`${nameOf(pitch)} · ${pitch}`));}
  function stats(){const values=recording?recording.read():finished,live=!!recording?.recording,preview=$('capture-take-list');preview.textContent=values.length?values.slice(-9).map(n=>`${nameOf(n.pitch).padEnd(4)}  beat ${n.beat.toFixed(2).padStart(6)}  length ${n.duration.toFixed(2)}  ${n.source}`).join('\n'):'No captured notes yet.';
   if(values.length>9)preview.textContent=`${values.length-9} earlier notes…\n`+preview.textContent;
   $('capture-stop').disabled=!live;$('capture-record').disabled=live;$('capture-commit').disabled=live||!values.length;$('capture-save-take').disabled=live||!values.length;$('capture-mode').disabled=live;
   $('capture-led').classList.toggle('live',live);
  }
  function clock(){if(!recording?.recording){$('capture-clock').lastChild.textContent=`Not recording · ${finished.length} note${finished.length===1?'':'s'} in take`;timer=0;return;}
   $('capture-clock').lastChild.textContent=`Recording · ${recording.elapsed(performance.now()).toFixed(2)} beats · ${recording.activeCount} held`;
   timer=requestAnimationFrame(clock);
  }
  function noteOn(pitch,source='screen',channel=0,velocity=100){
   if(mode()==='step'){
    if(pending.has(pitch))pending.delete(pitch);else pending.add(pitch);pendingView();updateKeys();
    previewOn(pitch,source,channel);setTimeout(()=>previewOff(pitch,source,channel),180);
   }else{
    previewOn(pitch,source,channel);
    if(recording?.recording){recording.noteOn(pitch,performance.now(),source,channel,velocity);stats();}
   }
   for(const key of document.querySelectorAll(`#capture-keys .mc-key[data-pitch="${pitch}"]`))key.classList.add('active');
  }
  function noteOff(pitch,source='screen',channel=0){
   previewOff(pitch,source,channel);
   if(mode()==='live'&&recording?.recording){recording.noteOff(pitch,performance.now(),source,channel);stats();}
   for(const key of document.querySelectorAll(`#capture-keys .mc-key[data-pitch="${pitch}"]`))key.classList.remove('active');
  }
  function startRecord(){try{if(recording?.recording)return;
    const bpm=currentBpm();takeBpm=bpm;$('capture-mode').value='live';recording=C.recorder(bpm);recording.start(performance.now());finished=[];pausePlayback?.('Recording a new note performance.');
    stats();if(timer)cancelAnimationFrame(timer);timer=requestAnimationFrame(clock);
    captureStatus(`Recording at ${bpm} BPM. Play the on-screen keys or a connected MIDI keyboard; note releases determine durations.`,'success');
   }catch(e){captureStatus(e.message,'warning');}}
  function stopRecord(){if(!recording?.recording)return;finished=recording.stop(performance.now());if(timer){cancelAnimationFrame(timer);timer=0;}stopSounds();stats();clock();captureStatus(`Stopped: ${finished.length} pitched note events. Choose quantization and Append/Replace, then insert the take into editable tablature.`,finished.length?'success':'warning');}
  function commit(){if(recording?.recording){captureStatus('Stop recording first.','warning');return;}
   try{const opts={mode:$('capture-destination').value,grid:Number($('capture-grid').value),bpm:takeBpm??currentBpm()};const count=finished.length;
    if(!count)throw Error('No captured notes are ready.');const result=applyChange(doc=>C.applyTake(doc,finished,opts),`Inserted ${count} recorded note events into editable tablature. Review fingering choices.`);
    if(result){$('mc-bpm').value=String(opts.bpm);captureStatus(`${count} note${count===1?'':'s'} inserted. The performance player now uses ${opts.bpm} BPM; edit or reframe the notes in the score. Your take remains available until you record a new one.`,'success');}
   }catch(e){captureStatus(e.message,'warning');}
  }
  function placeStep(){try{const at=getSelection().col,duration=Number($('capture-step-duration').value),notes=[...pending].sort((a,b)=>a-b);let next=at;
    const result=applyChange(doc=>{let out=C.addStepChord(doc,at,notes,duration);const advance=C.advanceMoment(out,at,duration);next=advance.index;return advance.doc;},`Placed ${notes.length} step-entry note(s) and advanced to the next moment.`);
    if(result){pending.clear();pendingView();updateKeys();focusColumn(next);captureStatus(`Inserted ${notes.map(nameOf).join(' + ')} into moment ${at+1}; selected moment ${next+1}.`,'success');}
   }catch(e){captureStatus(e.message,'warning');}}
  function saveTake(){if(recording?.recording)return;const text=JSON.stringify({format:'musical-coordinates.raw-note-take.v1',bpm:takeBpm??Number($('capture-bpm').value),events:finished},null,2)+'\n';const blob=new Blob([text],{type:'application/json'}),url=URL.createObjectURL(blob),a=node('a');a.href=url;a.download='musical-coordinates-raw-take.json';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),20000);}
  function clearTake(){if(recording?.recording){captureStatus('Stop the take before discarding it.','warning');return;}finished=[];recording=null;takeBpm=null;stopSounds();stats();captureStatus('Raw take discarded. The existing tablature is unchanged.');}
  function refreshInputs(){const sel=$('capture-midi-source'),id=selectedInput?.id||sel.value,ports=midiAccess?[...midiAccess.inputs.values()].filter(p=>p.state==='connected'):[];sel.replaceChildren();sel.append(new Option('Choose a MIDI input', ''));for(const p of ports)sel.append(new Option(p.name||`MIDI input ${p.id}`,p.id));sel.disabled=!ports.length;
   if(ports.some(p=>p.id===id))sel.value=id;else{sel.value='';attachInput(null);}
  }
  function attachInput(port){if(selectedInput)selectedInput.onmidimessage=null;selectedInput=port;if(port){port.onmidimessage=event=>{const m=C.parseMidiMessage(event.data);if(!m)return;const source=`midi_${port.id}`;if(m.type==='on')noteOn(m.pitch,source,m.channel,m.velocity);else noteOff(m.pitch,source,m.channel);};
    captureStatus(`MIDI input selected: ${port.name}. Select Step or Live; press Record to capture note timing.`,'success');}
   $('capture-disconnect-midi').disabled=!midiAccess;
  }
  async function connectMidi(){if(!navigator.requestMIDIAccess){captureStatus('Web MIDI is not supported in this browser. Use on-screen/computer keys, or try the standalone page in Chrome or Edge.','warning');return;}
   if(!window.isSecureContext){captureStatus('MIDI input needs HTTPS or localhost. Use the published HTTPS website.','warning');return;}
   try{audio();midiAccess=await navigator.requestMIDIAccess({sysex:false});midiAccess.onstatechange=refreshInputs;refreshInputs();const count=[...midiAccess.inputs.values()].filter(p=>p.state==='connected').length;
    captureStatus(count?`MIDI permission granted. Select an input device (${count} available).`:'MIDI permission granted but no input device found. Connect a keyboard and choose it when it appears.',count?'success':'warning');
    $('capture-disconnect-midi').disabled=false;
   }catch(e){captureStatus(`MIDI permission unavailable or denied: ${e.message}. On-screen and computer-keyboard input still work.`,'warning');}
  }
  function disconnectMidi(){attachInput(null);if(midiAccess)midiAccess.onstatechange=null;midiAccess=null;refreshInputs();$('capture-disconnect-midi').disabled=true;captureStatus('MIDI listener disconnected. Browser/site permissions can still be managed in browser settings.');}
  const keyMap={a:0,w:1,s:2,e:3,d:4,f:5,t:6,g:7,y:8,h:9,u:10,j:11};
  document.addEventListener('keydown',e=>{if(!$('capture-typing')?.checked||e.repeat||e.ctrlKey||e.metaKey||e.altKey||e.target.closest?.('input,select,textarea,button,[contenteditable]'))return;const rel=keyMap[e.key.toLowerCase()];if(rel===undefined)return;e.preventDefault();const pitch=Number($('capture-key-base').value)+rel;pressedKeys.add(e.key.toLowerCase());noteOn(pitch,'typing',0,95);});
  document.addEventListener('keyup',e=>{const key=e.key.toLowerCase();if(!pressedKeys.has(key))return;pressedKeys.delete(key);const rel=keyMap[key];if(rel!==undefined)noteOff(Number($('capture-key-base').value)+rel,'typing',0);});
  $('capture-key-base').addEventListener('change',refreshPiano);
  $('capture-mode').addEventListener('change',()=>{stopSounds();captureStatus(mode()==='step'?'Step entry: click multiple notes, then Place chord & move to next moment.':'Live mode: press and release notes to preview, or start recording to capture timing.');});
  $('capture-place-step').addEventListener('click',placeStep);$('capture-clear-step').addEventListener('click',()=>{pending.clear();pendingView();updateKeys();});
  $('capture-record').addEventListener('click',startRecord);$('capture-stop').addEventListener('click',stopRecord);$('capture-discard').addEventListener('click',clearTake);$('capture-commit').addEventListener('click',commit);$('capture-save-take').addEventListener('click',saveTake);
  $('capture-connect-midi').addEventListener('click',connectMidi);$('capture-disconnect-midi').addEventListener('click',disconnectMidi);$('capture-midi-source').addEventListener('change',e=>{const port=midiAccess?.inputs.get(e.target.value)||null;attachInput(port);});
  window.addEventListener('pagehide',()=>{if(recording?.recording)stopRecord();stopSounds();});
  refreshPiano();pendingView();stats();clock();
  return {getState:()=>({recording:!!recording?.recording,events:finished.length,pending:[...pending],midiConnected:!!selectedInput}),testMidi:(bytes)=>{const m=C.parseMidiMessage(bytes);if(m){if(m.type==='on')noteOn(m.pitch,'test',m.channel,m.velocity);else noteOff(m.pitch,'test',m.channel);}return m;}};
 }
 return {mount};
});
