/* Browser controller for Coordinate Notation Editor. Source data stays in memory until explicit file download. */
(()=>{'use strict';const E=globalThis.CoordinateEditor,T=globalThis.MusicalTranslate;if(!E||!T)throw Error('Required coordinate editor modules are missing.');
const G=globalThis.ScoreToTab,B=globalThis.CoordinateBulk;if(!B)throw Error("notation_editor_bulk.js must load before the editor UI.");
const $=id=>document.getElementById(id),sName=['B1','B2','B3','T','A','S'],active={doc:E.createExample(),col:0,string:1};
const assert=Boolean;let lastMessage='';
let performanceDock=null,captureDock=null;
let selection=null,rangeClick=false,internalClipboard=null;
const undoStack=[],redoStack=[],MAX_UNDO=30;
function selectedRect(){return selection?B.range(selection.anchor.col,selection.anchor.string,selection.focus.col,selection.focus.string):B.range(active.col,active.string,active.col,active.string);}
function selectionSize(){const r=selectedRect();return {r,rows:r.bottom-r.top+1,cols:r.right-r.left+1};}
function updateSelectionUI(){const {rows,cols}=selectionSize();const title=`Selected ${rows} string${rows===1?'':'s'} × ${cols} moment${cols===1?'':'s'} (B1 is the top string)`;
 const s=document.getElementById('bulk-selection-status');if(s)s.textContent=title;
 for(const b of [document.getElementById('bulk-undo'),document.getElementById('bulk-redo')])if(b)b.disabled=(b.id==='bulk-undo'?undoStack.length===0:redoStack.length===0);
 const btn=document.getElementById('bulk-range');if(btn)btn.setAttribute('aria-pressed',String(rangeClick));}
function setSelection(anchor,focus){selection={anchor:{...anchor},focus:{...focus}};active.col=focus.col;active.string=focus.string;grid();inspectors();}
function markUndo(prev){undoStack.push(prev);if(undoStack.length>MAX_UNDO)undoStack.shift();redoStack.length=0;}
function undoRedo(which){const from=which==='undo'?undoStack:redoStack,to=which==='undo'?redoStack:undoStack;if(!from.length)return;
 const current=E.exportJSON(active.doc),snap=from.pop();to.push(current);if(to.length>MAX_UNDO)to.shift();active.doc=E.importJSON(snap);active.col=Math.min(active.col,active.doc.columns.length-1);selection=null;rangeClick=false;render();flash(which==='undo'?'Undid the last edit.':'Restored the next edit.','success');}

const POINT_MODES={Do:'Ionian',Re:'Dorian',Mi:'Phrygian',Fa:'Lydian',Sol:'Mixolydian',La:'Aeolian',Ti:'Locrian'};
const POINT_SYMBOLS={Do:'D',De:'cd',Re:'R',Ri:'de',Mi:'M',Fa:'F',Fo:'fg',Sol:'S',Sa:'ga',La:'L',Li:'ab',Ti:'T'};
function labelFor(d,style){if(style==='solfa')return d.solfa;if(style==='absolute')return T.toName(d.midi);if(style==='mode')return POINT_MODES[d.solfa]||d.solfa;if(style==='symbol')return POINT_SYMBOLS[d.solfa]||d.solfa;return d.point;}
function updateQuickButtons(){for(const b of document.querySelectorAll('[data-point-view]'))b.setAttribute('aria-pressed',String(b.dataset.pointView===$('point-style').value));}
const node=(tag,text,cls)=>{const v=document.createElement(tag);if(text!==undefined&&text!==null)v.textContent=String(text);if(cls)v.className=cls;return v;};
function flash(msg,type=''){lastMessage=msg;const el=$('status');el.className='notebox '+type;el.textContent=msg;}
function populate(){for(const id of ['global-collection','col-collection','note-collection','section-collection']){const sel=$(id);T.chromatic.forEach((name,i)=>{const o=node('option',`${i+1} · ${name}`);o.value=String(i+1);sel.append(o);});}
 const modes=['Ionian · Do','Dorian · Re','Phrygian · Mi','Lydian · Fa','Mixolydian · Sol','Aeolian · La','Locrian · Ti'];
 for(const id of ['global-home','col-home','note-home','section-home']){const sel=$(id);modes.forEach((name,i)=>{const o=node('option',`${i+1} · ${name}`);o.value=String(i+1);sel.append(o);});}
 for(let i=-24;i<=24;i++){const o=node('option',`${i>0?'+':''}${i} semitones`);o.value=String(i);$('transpose-semitones').append(o);}
}
function view(){return {showFrets:$('show-frets').checked,showLocations:$('show-locations').checked,showAbsolute:$('show-absolute').checked,labels:$('point-style').value,strings:$('string-style').value,showConventional:$('show-conventional').checked,showConstruction:$('show-construction').checked,showFrames:$('show-frames').checked};}
function clearRows(el){el.replaceChildren();}
function grid(){const doc=active.doc,v=view(),table=$('score-grid'),head=table.tHead,body=table.tBodies[0];clearRows(head);clearRows(body);
 const hrow=head.insertRow();const corner=node('th','Moment / string','rowlabel');hrow.append(corner);
 doc.columns.forEach((col,i)=>{const th=node('th');const button=node('button',null,'col-head'+(i===active.col?' active':''));button.type='button';button.dataset.col=String(i);button.append(node('span',col.section||`Moment ${i+1}`));button.append(node('small',`Beat ${col.beat}`));button.addEventListener('click',()=>choose(i,active.string));th.append(button);hrow.append(th);});
 const appendMeta=(label,className,show,formatter)=>{if(!show)return;const tr=body.insertRow();tr.append(node('th',label,'rowlabel'));for(const col of doc.columns){const td=tr.insertCell();const wrapper=node('div',null,'meta '+className);formatter(wrapper,col);td.append(wrapper);}};
 if(v.showFrames){const tr=body.insertRow();tr.className='frame-direct-row';tr.append(node('th','Frame','rowlabel'));
  doc.columns.forEach((col,i)=>{const td=tr.insertCell(),f=E.effectiveFrame(doc,col),wrap=node('div',null,'frame-editor'),pair=node('div',null,'pair');
    const clock=node('strong',`${f.collection}:${f.home}`,'frame-code');wrap.append(clock);
    const collection=node('select'),home=node('select');collection.setAttribute('aria-label',`Moment ${i+1} collection`);home.setAttribute('aria-label',`Moment ${i+1} modal home`);
    T.chromatic.forEach((name,j)=>{const o=node('option',`${j+1} · ${name}`);o.value=String(j+1);collection.append(o);});
    ['Ionian','Dorian','Phrygian','Lydian','Mixolydian','Aeolian','Locrian'].forEach((name,j)=>{const o=node('option',`${j+1} · ${name}`);o.value=String(j+1);home.append(o);});
    collection.value=String(f.collection);home.value=String(f.home);pair.append(collection,home);wrap.append(pair);
    const source=node('span',col.frame?'Local override':'Inherited','source');wrap.append(source);
    const inherit=node('button','↶ Inherit','inherit-btn');inherit.type='button';inherit.disabled=!col.frame;
    inherit.title=`Remove the explicit frame on moment ${i+1}`;
    inherit.addEventListener('click',()=>{active.col=i;transaction(()=>E.setColumnFrame(active.doc,i,null),`Moment ${i+1} inherits its section/global frame. Pitches and frets did not change.`);});
    const change=()=>{active.col=i;transaction(()=>E.setColumnFrame(active.doc,i,E.frame(Number(collection.value),Number(home.value))),`Moment ${i+1} reframed to ${collection.value}:${home.value}. All fret positions and pitches remain unchanged.`);};
    collection.addEventListener('change',change);home.addEventListener('change',change);wrap.append(inherit);td.append(wrap);
  });
 }
 appendMeta('Chord','chord',v.showConventional,(e,col)=>{e.textContent=col.standardChord||'—';e.title='An explicit chord label, not an automatically established harmonic interpretation.';});
 const labels=v.strings==='coordinate'?sName:T.stringTuning;
 for(let str=0;str<6;str++){
  const tr=body.insertRow(),rlabel=node('th',`${labels[str]} · ${T.stringTuning[str]}`,'rowlabel'+(str<3?' bass':''));rlabel.title=`${T.stringNames[str]} in standard tuning`;tr.append(rlabel);
  doc.columns.forEach((col,i)=>{const td=tr.insertCell(),note=col.notes.find(n=>n.string===str),btn=node('button',null,'tabcell'+(note?'':' empty')+(active.col===i&&active.string===str?' active':''));btn.type='button';btn.dataset.col=String(i);btn.dataset.string=String(str);
   if(note){const d=E.describeNote(doc,col,note);btn.className+=' '+(d.isOcean?'ocean':'continent');const val=labelFor(d,v.labels);const parts=[];if(v.showFrets)parts.push(String(d.fret));if(v.showLocations)parts.push('('+val+')');btn.append(node('span',parts.join('')||'●','main'));if(v.showAbsolute)btn.append(node('span',d.pitch,'midi'));if(note.frame)btn.append(node('span',`note frame ${d.frame.collection}:${d.frame.home}`,'smallframe'));btn.title=`${d.pitch}; string ${str+1}, fret ${d.fret}; ${d.solfa} [${d.point}] in ${d.frame.collection}:${d.frame.home} (${d.frameOrigin})`;
   }else {btn.append(node('span','·','main'));btn.title=`Add note on ${T.stringNames[str]} in moment ${i+1}`;}
   const sel=selectedRect();if(i>=sel.left&&i<=sel.right&&str>=sel.top&&str<=sel.bottom){btn.className+=' range-selected';btn.setAttribute('aria-selected','true');}
   if(selection&&i===selection.anchor.col&&str===selection.anchor.string)btn.className+=' range-anchor';
   btn.addEventListener('click',event=>{if(event.shiftKey||rangeClick){const anchor=selection?.anchor||{col:active.col,string:active.string};rangeClick=false;setSelection(anchor,{col:i,string:str});return;}selection=null;beginInlineEdit(i,str);});td.append(btn);});
 }
 appendMeta('Construct.','code',v.showConstruction,(e,col)=>{e.textContent=col.constructionCode||'—';e.title='User-authored construction code retained literally.';});
 const stats=$('score-stats');stats.replaceChildren();const noteCount=doc.columns.reduce((a,c)=>a+c.notes.length,0);for(const stat of [`${doc.columns.length} moments`,`${noteCount} registered notes`,`Global ${doc.globalFrame.collection}:${doc.globalFrame.home}`,`${doc.timingBasis}`])stats.append(node('span',stat));
 $('export-preview').textContent=E.exportText(doc,v);updateQuickButtons();updateSelectionUI();
}
function explain(){const doc=active.doc,col=doc.columns[active.col],note=col.notes.find(n=>n.string===active.string);if(!note){$('selected-description').textContent=`Moment ${active.col+1}: ${T.stringNames[active.string]} (${T.stringTuning[active.string]}) is empty. Enter a fret to add a sounding note.`;return;}
 const d=E.describeNote(doc,col,note);$('selected-description').textContent=`Physical ${d.string}, fret ${d.fret} = sounding ${d.pitch} (MIDI ${d.midi}). Frame ${d.frame.collection}:${d.frame.home} (${d.frameOrigin}) names that pitch ${d.solfa}, address ${d.point}${d.isOcean?', an ocean location':', a continent location'}. Duration ${note.duration} beat(s).`;
}
function inspectors(){const d=active.doc,c=d.columns[active.col],n=c.notes.find(n=>n.string===active.string),sf=c.section&&d.sectionFrames&&Object.prototype.hasOwnProperty.call(d.sectionFrames,c.section)?d.sectionFrames[c.section]:null,cf=c.frame||sf||d.globalFrame;
 $('column-selection').textContent=`Moment ${active.col+1} · ${c.section||'unlabeled'} · beat ${c.beat}`;
 $('col-beat').value=String(c.beat);$('col-section').value=c.section;$('col-standard').value=c.standardChord;$('col-code').value=c.constructionCode;$('col-frame-mode').value=c.frame?'explicit':'inherit';$('col-collection').value=String(cf.collection);$('col-home').value=String(cf.home);$('section-frame-mode').value=sf?'explicit':'inherit';$('section-collection').value=String((sf||d.globalFrame).collection);$('section-home').value=String((sf||d.globalFrame).home);
 $('note-selection').textContent=`${T.stringNames[active.string]} · ${T.stringTuning[active.string]}${n?' · fret '+n.fret:' · empty'}`;
 $('note-fret').value=n?String(n.fret):'';$('note-duration').value=n?String(n.duration):'1';$('note-frame-mode').value=n&&n.frame?'explicit':'inherit';const nf=n?.frame||cf;$('note-collection').value=String(nf.collection);$('note-home').value=String(nf.home);
 $('delete-note').disabled=!n;
 const ch=E.describeChord(d,c),el=$('chord-detail');el.replaceChildren();if(c.standardChord){const line=node('div',ch.unsupported?`Conventional text “${c.standardChord}” is kept but outside the supported chord parser.`:`Chord “${c.standardChord}”: intervals ${ch.parsed.intervals.map(x=>'+'+x).join(', ')} semitones.`);el.append(line);
  if(ch.parsed){el.append(node('div',`Root: ${T.location(ch.parsed.root,ch.frame.collection).sol} · ${T.location(ch.parsed.root,ch.frame.collection).number}; regular-stack candidate: ${ch.stack||'not applicable'}.`));if(c.notes.length)el.append(node('div',ch.match?'Pitch-class set matches the labeled chord.':'Played notes do not equal the full chord pitch-class set; possible omission, extension, or mismatch.'));}
 }else el.append(node('div','No conventional chord declared.'));
 if(!c.standardChord&&ch.candidate.length)el.append(node('div',`Pitch-class candidate only: ${ch.candidate.map(x=>x.symbol).join(', ')}. Not asserted as musical intent.`));
 if(c.constructionCode)el.append(node('div',`Your construction text: ${c.constructionCode} (literal; not automatically decoded).`));
 if(c.frame)el.append(node('div',`Column frame overrides inherited context to ${c.frame.collection}:${c.frame.home}.`));else if(sf)el.append(node('div',`Section “${c.section}” provides inherited frame ${sf.collection}:${sf.home}.`));
 fingeringChoices();
 explain();
}
function render(){const doc=active.doc;$('score-title').value=doc.title;$('global-collection').value=String(doc.globalFrame.collection);$('global-home').value=String(doc.globalFrame.home);grid();inspectors();if(performanceDock)performanceDock.refresh();}
function choose(i,str){active.col=i;active.string=str;grid();inspectors();if(performanceDock)performanceDock.focusColumn(i);}
function transaction(fn,success){try{const previous=E.exportJSON(active.doc);const result=fn();if(result)active.doc=result;active.col=Math.min(active.col,active.doc.columns.length-1);
  if(E.exportJSON(active.doc)!==previous)markUndo(previous);if(selection&&selectedRect().right>=active.doc.columns.length)selection=null;
  render();flash(success||'Changes saved.','success');return true;
 }catch(e){flash(e.message,'error');return false;}}
function saveColumn(){transaction(()=>{const d=E.importJSON(E.exportJSON(active.doc)),c=d.columns[active.col];const beat=Number($('col-beat').value);if($('col-beat').value.trim()===''||!Number.isFinite(beat))throw Error('Enter a valid beat onset.');c.beat=beat;c.section=$('col-section').value;c.standardChord=$('col-standard').value;c.constructionCode=$('col-code').value;c.frame=$('col-frame-mode').value==='explicit'?E.frame(Number($('col-collection').value),Number($('col-home').value)):null;return E.validate(d);},'Column, chord labels, and local frame saved. Sounding notes unchanged.');}
function saveSection(){transaction(()=>{const section=active.doc.columns[active.col].section;if(!section)throw Error('Save a nonempty section label in the selected column first.');const f=$('section-frame-mode').value==='explicit'?E.frame(Number($('section-collection').value),Number($('section-home').value)):null;return E.setSectionFrame(active.doc,section,f);},'Shared section frame updated. All matching moments without local overrides inherit it; sounding pitches remain unchanged.');}
function saveNote(){transaction(()=>{const raw=$('note-fret').value.trim();const fret=raw===''?null:Number(raw);const duration=Number($('note-duration').value);let d=E.setFret(active.doc,active.col,active.string,fret,duration);if(fret!==null&&$('note-frame-mode').value==='explicit')d=E.setNoteFrame(d,active.col,active.string,E.frame(Number($('note-collection').value),Number($('note-home').value)));else if(fret!==null)d=E.setNoteFrame(d,active.col,active.string,null);return d;},'Note edited. Derived fret, pitch, point, and solfa displays recomputed.');}
function download(name,blobtype,text){const b=new Blob([text],{type:blobtype}),url=URL.createObjectURL(b),a=document.createElement('a');a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),30000);}
function safeTitle(){return (active.doc.title||'musical-coordinates').replace(/[^a-z0-9_-]+/gi,'_').slice(0,60)||'musical-coordinates';}
let importedPerformance=null;
function beginInlineEdit(colIndex,stringIndex){
 selection=null;choose(colIndex,stringIndex);
 const btn=document.querySelector(`.tabcell[data-col="${colIndex}"][data-string="${stringIndex}"]`);
 if(!btn)return;
 const c=active.doc.columns[colIndex],n=c.notes.find(x=>x.string===stringIndex);
 const wrap=node('div',null,'inline-edit-wrap'),input=node('input');input.className='cell-fret-input';input.type='text';input.inputMode='numeric';input.maxLength=2;
 input.value=n?String(n.fret):'';input.setAttribute('aria-label',`Type fret 0 through 24 for ${T.stringNames[stringIndex]}, moment ${colIndex+1}`);input.placeholder='—';
 wrap.append(input,node('small','Enter ↵ to save'));btn.replaceChildren(wrap);input.focus();input.select();
 let settled=false;
 const restore=()=>{if(settled)return;settled=true;render();};
 const save=next=>{
  if(settled)return;settled=true;
  const value=input.value.trim();if(value!==''&&(!/^(?:[0-9]|1[0-9]|2[0-4])$/.test(value))){render();flash('Enter a whole fret number 0–24, or blank to clear. Nothing changed.','error');return;}
  const duration=n?.duration||1;
  transaction(()=>E.setFret(active.doc,colIndex,stringIndex,value===''?null:Number(value),duration),`Moment ${colIndex+1}, ${T.stringNames[stringIndex]}: ${value===''?'cleared':`fret ${value} saved`}. Point labels updated.`);
  if(next){let c2=colIndex,s2=stringIndex;
   if(next==='down')s2=Math.min(5,stringIndex+1);
   if(next==='up')s2=Math.max(0,stringIndex-1);
   if(next==='right'||next==='tab'){if(stringIndex===5){s2=0;c2=Math.min(active.doc.columns.length-1,colIndex+1);}else s2=stringIndex+1;}
   if(next==='left'){if(stringIndex===0){s2=5;c2=Math.max(0,colIndex-1);}else s2=stringIndex-1;}
   beginInlineEdit(c2,s2);
  }
 };
 input.addEventListener('keydown',e=>{
   if(e.key==='Escape'){e.preventDefault();restore();return;}
   if(e.key==='Enter'){e.preventDefault();save(null);return;}
   if(e.key==='Tab'){e.preventDefault();save('tab');return;}
   const motion={ArrowDown:'down',ArrowUp:'up',ArrowRight:'right',ArrowLeft:'left'}[e.key];
   if(motion){e.preventDefault();save(motion);return;}
 });
 input.addEventListener('blur',()=>{setTimeout(()=>{if(!settled)save(null);},0);});
}
// Spreadsheet-style block selection; the source document is never changed until a validated transaction succeeds.
function applySelection(){selection=null;rangeClick=false;render();}
function copySelected(){
 const {r,rows,cols}=selectionSize();internalClipboard=B.copyCells(active.doc,r);
 const textarea=$('bulk-tsv-data');textarea.value=internalClipboard.tsv;
 if(navigator.clipboard?.writeText)navigator.clipboard.writeText(internalClipboard.tsv).catch(()=>{});
 flash(`Copied ${rows} strings × ${cols} moments. Internal copy keeps durations and note frames; the Excel text contains fret numbers only.`,'success');
 return internalClipboard;
}
function cutSelected(){copySelected();const {r}=selectionSize();const ok=transaction(()=>B.clearCells(active.doc,r),'Cut selected fret cells. Copy remains available to paste.');if(ok)applySelection();}
function pasteSelected(fromText=false,raw=null){
 try{const b=fromText?B.fromTSV(raw===null?$('bulk-tsv-data').value:raw):internalClipboard;
  if(!b)throw Error('Copy a chord or block first, or open “Paste an Excel/TSV fret grid” to enter fret numbers.');
  const {r}=selectionSize(),startCol=r.left,startString=r.top;
  const ok=transaction(()=>B.pasteCells(active.doc,startCol,startString,b),`Pasted ${b.height} guitar strings × ${b.width} moments. Fret labels recalculated; the original unchanged cells were preserved.`);
  if(ok){selection={anchor:{col:startCol,string:startString},focus:{col:startCol+b.width-1,string:startString+b.height-1}};active.col=startCol;active.string=startString;render();}
 }catch(e){flash(e.message,'error');}
}
function installBulkEditor(){
 $('bulk-range').addEventListener('click',()=>{rangeClick=!rangeClick;if(rangeClick){selection={anchor:selection?.anchor||{col:active.col,string:active.string},focus:selection?.focus||{col:active.col,string:active.string}};flash('Range selection on: click the opposite corner of your desired rectangle.','success');}grid();});
 $('bulk-chord').addEventListener('click',()=>setSelection({col:active.col,string:0},{col:active.col,string:5}));
 $('bulk-all').addEventListener('click',()=>setSelection({col:0,string:0},{col:active.doc.columns.length-1,string:5}));
 $('bulk-copy').addEventListener('click',copySelected);
 $('bulk-cut').addEventListener('click',cutSelected);
 $('bulk-paste').addEventListener('click',()=>pasteSelected(false));
 $('bulk-paste-tsv').addEventListener('click',()=>pasteSelected(true));
 $('bulk-clear').addEventListener('click',()=>{const {r}=selectionSize();transaction(()=>B.clearCells(active.doc,r),'Cleared selected notes; column annotations and frames remain unchanged.');});
 $('bulk-duplicate').addEventListener('click',()=>{const {r}=selectionSize();const ok=transaction(()=>B.duplicateMoments(active.doc,r.left,r.right,r.right),`Duplicated ${r.right-r.left+1} whole moment(s), including notes, chords, frame overrides, and durations.`);
  if(ok)setSelection({col:r.right+1,string:0},{col:r.right+1+r.right-r.left,string:5});});
 $('bulk-insert').addEventListener('click',()=>{const {r}=selectionSize(),count=Number($('bulk-insert-count').value);
  const ok=transaction(()=>B.insertBlank(active.doc,r.right,count),`Inserted ${count} blank moments after moment ${r.right+1}. Later beat positions were shifted.`);
  if(ok)setSelection({col:r.right+1,string:0},{col:r.right+count,string:5});});
 $('bulk-undo').addEventListener('click',()=>undoRedo('undo'));
 $('bulk-redo').addEventListener('click',()=>undoRedo('redo'));
 document.addEventListener('keydown',ev=>{const input=ev.target.closest?.('input,textarea,select,[contenteditable=true]');if(input)return;
  const modifier=ev.ctrlKey||ev.metaKey,key=ev.key.toLowerCase();
  if(modifier&&key==='z'){ev.preventDefault();undoRedo(ev.shiftKey?'redo':'undo');return;}
  if(modifier&&(key==='y')){ev.preventDefault();undoRedo('redo');return;}
  if(!selection&&!ev.target.closest?.('#score-grid'))return;
  if(modifier&&key==='a'){ev.preventDefault();setSelection({col:0,string:0},{col:active.doc.columns.length-1,string:5});return;}
  if(modifier&&key==='c'){ev.preventDefault();copySelected();return;}
  if(modifier&&key==='x'){ev.preventDefault();cutSelected();return;}
  if((key==='delete'||key==='backspace')&&!modifier){ev.preventDefault();const {r}=selectionSize();transaction(()=>B.clearCells(active.doc,r),'Cleared selected notes.');return;}
  const move={ArrowRight:[1,0],ArrowLeft:[-1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[ev.key];
  if(ev.shiftKey&&move){ev.preventDefault();const anchor=selection?.anchor||{col:active.col,string:active.string},focus=selection?.focus||anchor;
   setSelection(anchor,{col:Math.max(0,Math.min(active.doc.columns.length-1,focus.col+move[0])),string:Math.max(0,Math.min(5,focus.string+move[1]))});return;}
 });
 document.addEventListener('paste',ev=>{if(ev.target.closest?.('input,textarea,select,[contenteditable=true]'))return;
  if(!selection&&!ev.target.closest?.('#score-grid'))return;
  const txt=ev.clipboardData?.getData('text/plain');if(typeof txt==='string'&&txt.trim()){ev.preventDefault();pasteSelected(true,txt);}
 });
}
function fingeringChoices(){
 const panel=$('fingering-choices');if(!panel)return;panel.replaceChildren();const c=active.doc.columns[active.col],n=c.notes.find(x=>x.string===active.string);
 if(!n||!G)return;
 const pitch=T.stringPitches[n.string]+n.fret;
 for(const p of G.availablePositions(pitch)){
  const occupied=c.notes.some(q=>q.string===p.string&&q!==n);
  const button=node('button',`${T.stringNames[p.string]} · fret ${p.fret}${p.string===n.string?' ✓':''}`,'btn small secondary fingering-chip');button.type='button';button.disabled=p.string===n.string||occupied;
  if(occupied)button.title='Another note occupies this string at this moment.';
  button.addEventListener('click',()=>transaction(()=>{const result=G.moveFingering(active.doc,active.col,active.string,p.string);active.string=p.string;return result;},`Alternate guitar position chosen. Sounding ${T.midiName(pitch)} remains unchanged.`));
  panel.append(button);
 }
}
function showPerformanceGroups(parsed,filename){
 const panel=$('performance-import-panel'),groups=$('performance-groups');groups.replaceChildren();
 const entries=parsed.groups||[];
 const selected=new Set(entries.map(g=>g.id));
 const info=G.preview(parsed,selected);
 $('performance-summary').textContent=`${filename} · ${info.noteCount} notes · ${info.onsetCount} note-onset moments · ${entries.length} source part/voice groups`;
 for(const group of entries){const label=node('label',null,'inline-checkbox'),check=node('input');check.type='checkbox';check.value=group.id;check.checked=true;check.className='performance-group';
   label.append(check,document.createTextNode(` ${group.name} (${group.count} notes)`));groups.append(label);}
 $('performance-start').value='1';$('performance-start').max=String(Math.max(info.onsetCount,1));
 $('performance-count').value=String(Math.min(32,info.onsetCount));panel.hidden=false;
}
function installPerformanceImport(){
 if(!G||!globalThis.MusicalMusicXML||!globalThis.MusicalMIDI){flash('MusicXML/MIDI importer modules did not load.','error');return;}
 $('performance-file').addEventListener('change',async()=>{
   const file=$('performance-file').files?.[0];importedPerformance=null;$('performance-import-panel').hidden=true;
   if(!file)return;
   try{if(file.size>3*1024*1024)throw Error('Choose a source file no larger than 3 MB.');
     const name=file.name.toLowerCase();let parsed;
     if(/\.(musicxml|xml)$/.test(name))parsed=globalThis.MusicalMusicXML.parse(await file.text());
     else if(/\.(mid|midi)$/.test(name))parsed=globalThis.MusicalMIDI.parse(await file.arrayBuffer());
     else throw Error('Choose a .musicxml, .xml, .mid, or .midi file.');
     importedPerformance={parsed,filename:file.name};showPerformanceGroups(parsed,file.name);
     flash('Score read locally. Select parts/tracks and an excerpt, then click Import selected score events. Your current tab is not replaced until that succeeds.','success');
   }catch(e){flash(`Import preview failed: ${e.message}`,'error');}
 });
 $('performance-import').addEventListener('click',()=>{
   if(!importedPerformance){flash('Choose a MusicXML or MIDI file first.','error');return;}
   const ids=Array.from(document.querySelectorAll('.performance-group:checked'),x=>x.value),start=Number($('performance-start').value)-1,count=Number($('performance-count').value);
   transaction(()=>{
     const {parsed,filename}=importedPerformance;
     const converted=G.convert(parsed,ids,start,count,active.doc.globalFrame,filename);
     active.col=0;active.string=0;
     const clashes=converted.clashes.length;
     const message=`Imported ${converted.totalNotes} sounding events in ${converted.onsets} onset moments. ${converted.totalOnsets-converted.onsets} source onset moments remain outside this excerpt.${clashes?` WARNING: ${clashes} potential overlapping notes on the same guitar string; review durations and fingerings.`:''}`;
     setTimeout(()=>flash(message,clashes?'warning':'success'),0);
     return converted.doc;
   },'Source excerpt placed into editable tablature. Review suggested fingerings.');
 });
}
function install(){populate();installPerformanceImport();installBulkEditor();
 $('run-score-integrity').addEventListener('click',()=>{
  const target=$('score-integrity-result');
  try {const r=globalThis.CoordinateIntegrity.verify(active.doc);
   target.textContent=(r.ok?'Model check passed':'Model check failed')+` · ${r.modeledEvents} notes · ${r.moments} moments · ${r.warnings.length} possible string overlap(s). `+(r.warnings.length?r.warnings.slice(0,2).join(' '):'')+' Source-score transcription not audited.';
   target.style.color=r.ok&&!r.warnings.length?'#91eabb':'#ffe2a1';
  } catch(e) {target.textContent='Model check failed: '+e.message;target.style.color='#ffaaaa';}
 });$('global-home').value='4';$('transpose-semitones').value='0';
 $('apply-frame').addEventListener('click',()=>transaction(()=>E.reframeGlobal(active.doc,E.frame(Number($('global-collection').value),Number($('global-home').value))),'Global frame changed; note pitches and string/fret locations did not change. Local overrides are preserved.'));
 $('apply-transpose').addEventListener('click',()=>transaction(()=>{const shift=Number($('transpose-semitones').value);if(shift===0)throw Error('Select a nonzero transposition.');const d=E.transpose(active.doc,shift,$('rotate-frames').checked);$('transpose-semitones').value='0';return d;},'All playable pitches transposed; string/fret assignments recomputed. Manual construction codes remain literal and may need review.'));
 for(const id of ['show-frets','show-locations','show-absolute','show-frames','show-conventional','show-construction','point-style','string-style'])$(id).addEventListener('change',()=>{grid();explain();});
 for(const b of document.querySelectorAll('[data-point-view]'))b.addEventListener('click',()=>{$('point-style').value=b.dataset.pointView;grid();explain();flash(`Point labels now display ${b.textContent.trim()}. Frets and sounding notes are unchanged.`,'success');});
 $('score-title').addEventListener('change',()=>{active.doc.title=$('score-title').value;flash('Score title updated.','success');grid();});
 $('save-column').addEventListener('click',saveColumn);$('save-section-frame').addEventListener('click',saveSection);$('save-note').addEventListener('click',saveNote);
 $('delete-note').addEventListener('click',()=>transaction(()=>E.setFret(active.doc,active.col,active.string,null),'String cell cleared.'));
 $('add-column').addEventListener('click',()=>transaction(()=>{const d=E.addColumn(active.doc,active.col);active.col++;return d;},'Inserted a new moment.'));
 $('duplicate-column').addEventListener('click',()=>transaction(()=>{const d=E.cloneColumn(active.doc,active.col);active.col++;return d;},'Duplicated the selected moment.'));
 $('remove-column').addEventListener('click',()=>transaction(()=>E.removeColumn(active.doc,active.col),'Removed the selected moment.'));
 $('load-example').addEventListener('click',()=>transaction(()=>{active.col=0;active.string=1;return E.createExample();},'Loaded the editable five-column example.'));
 $('import-tab').addEventListener('click',()=>transaction(()=>{active.col=0;active.string=0;return E.importTab($('tab-source').value,active.doc.globalFrame);},'Tab imported into editable, bass-first note columns. Durations are symbolic, not inferred from spacing.'));
 $('apply-chord-line').addEventListener('click',()=>transaction(()=>E.attachChordLine(active.doc,$('chord-line').value),'Chord labels assigned by order; the source chord text is preserved in JSON.'));
 $('import-json').addEventListener('change',async()=>{const file=$('import-json').files?.[0];if(!file)return;try{if(file.size>250000)throw Error('Editor JSON exceeds 250 KB.');const text=await file.text();active.doc=E.importJSON(text);active.col=0;active.string=0;render();flash(`Opened ${file.name}; registered notes and declared frames restored.`,'success');}catch(e){flash(e.message,'error');}finally{$('import-json').value='';}});
 $('save-json').addEventListener('click',()=>{download(safeTitle()+'.coordinates.json','application/json',E.exportJSON(active.doc));flash('Downloaded editable JSON.','success');});
 $('save-csv').addEventListener('click',()=>{download(safeTitle()+'.coordinates.csv','text/csv;charset=utf-8','\ufeff'+E.exportCSV(active.doc));flash('Downloaded event-level CSV for Excel.','success');});
 $('save-text').addEventListener('click',()=>{download(safeTitle()+'.coordinate-tab.txt','text/plain;charset=utf-8',E.exportText(active.doc,view()));flash('Downloaded the selected notation view. This rendering is not a complete editable project format.','success');});
 $('copy-preview').addEventListener('click',async()=>{const value=$('export-preview').textContent;try{await navigator.clipboard.writeText(value);flash('Copied the current text view.','success');}catch(e){flash('Clipboard not available here. Select the text preview to copy manually.','error');}});
 $('download-example').addEventListener('click',()=>{const example='e|--0-----1--\nB|--1-----1--\nG|--0-----2--\nD|--2-----3--\nA|--3--------\nE|-----------\n';download('standard_guitar_tab_example.txt','text/plain;charset=utf-8',example);});
 $('tab-source').value='e|--0-----1--\nB|--1-----1--\nG|--0-----2--\nD|--2-----3--\nA|--3--------\nE|-----------';$('chord-line').value='[C]Amazing [G]grace [Am]how sweet [F]the sound';
 if(!globalThis.CoordinatePerformanceDock)throw Error('Synchronized performance dock script missing.');
 performanceDock=globalThis.CoordinatePerformanceDock.mount({
   getDoc:()=>active.doc,
   getSelection:()=>({col:active.col,string:active.string}),
   onFocusColumn:(col)=>{if(col!==active.col){active.col=col;grid();inspectors();}}
 });
 if(!globalThis.CoordinateCaptureDock)throw Error('Note capture module did not load.');
 captureDock=globalThis.CoordinateCaptureDock.mount({
   getDoc:()=>active.doc,
   getSelection:()=>({col:active.col,string:active.string}),
   applyChange:(factory,message)=>transaction(()=>factory(active.doc),message),
   focusColumn:(col)=>choose(col,active.string),
   pausePlayback:(message)=>performanceDock.pause(message)
 });
 render();flash('Ready: type a fret, edit a chord, or import MIDI/MusicXML. Use section 5 to record/step-enter notes and section 6 to hear the updated score and watch synchronized views.','success');
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',install);else install();
})();
