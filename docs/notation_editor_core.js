/* Musical Coordinates — Coordinate Notation Editor core v1.
   One registered physical/sounding event store. Views are derived, never stored as pitch.
   This is a first editor, not an engraver or a formal implementation of user-authored chord grammar. */
(function(root,factory){const api=factory(typeof require==='function'&&typeof module==='object'?require('./translation_reader.js'):root.MusicalTranslate);if(typeof module==='object'&&module.exports)module.exports=api;if(root)root.CoordinateEditor=api;})(typeof globalThis!=='undefined'?globalThis:this,function(T){'use strict';
 if(!T)throw Error('translation_reader.js must load before notation_editor_core.js');
 const SCHEMA='musical-coordinates.notation-editor.v1',MAX_COLS=128,MAX_FRET=24;
 const copy=x=>JSON.parse(JSON.stringify(x));
 const mod=(x,n)=>((x%n)+n)%n;
 const frame=(collection,home)=>({collection,home});
 function checkedFrame(f){if(!f||!Number.isInteger(f.collection)||f.collection<1||f.collection>12||!Number.isInteger(f.home)||f.home<1||f.home>7)throw Error('A frame needs collection 1–12 and modal home 1–7.');return f;}
 function checkedNote(n){if(!n||!Number.isInteger(n.string)||n.string<0||n.string>5||!Number.isInteger(n.fret)||n.fret<0||n.fret>MAX_FRET||!(typeof n.duration==='number'&&Number.isFinite(n.duration)&&n.duration>0&&n.duration<=128))throw Error('Each note needs a string (0–5), fret (0–24), and positive duration (≤128 beats).');if(n.frame!==null&&n.frame!==undefined)checkedFrame(n.frame);return n;}
 function validate(doc){if(!doc||doc.schema!==SCHEMA)throw Error('Not a Musical Coordinates Notation Editor v1 document.');checkedFrame(doc.globalFrame);if(doc.sectionFrames!==undefined){if(!doc.sectionFrames||typeof doc.sectionFrames!=='object'||Array.isArray(doc.sectionFrames)||Object.keys(doc.sectionFrames).length>128)throw Error('Section frame map is invalid.');for(const [k,v] of Object.entries(doc.sectionFrames)){if(!k||k.length>80)throw Error('Section frame labels must be 1–80 characters.');checkedFrame(v);}}if(!Array.isArray(doc.columns)||!doc.columns.length||doc.columns.length>MAX_COLS)throw Error('A score needs 1–128 columns.');const ids=new Set();let previous=-Infinity;
  for(const [i,c] of doc.columns.entries()){
   if(!c||typeof c.id!=='string'||!c.id||ids.has(c.id))throw Error('Every column needs a unique ID.');ids.add(c.id);
   if(typeof c.beat!=='number'||!Number.isFinite(c.beat)||c.beat<0||c.beat<previous)throw Error('Column beats must be finite, nonnegative and nondecreasing.');previous=c.beat;
   if(typeof c.section!=='string'||c.section.length>80||typeof c.standardChord!=='string'||c.standardChord.length>80||typeof c.constructionCode!=='string'||c.constructionCode.length>100)throw Error(`Column ${i+1} has invalid labels.`);
   if(c.frame!==null&&c.frame!==undefined)checkedFrame(c.frame);
   if(!Array.isArray(c.notes)||c.notes.length>6)throw Error('A column contains at most six physical guitar-string notes.');const used=new Set();
   for(const n of c.notes){checkedNote(n);if(used.has(n.string))throw Error('One string cannot sound two distinct fret positions at the same instant.');used.add(n.string);}
  }
  if(doc.sourceTab!==null&&doc.sourceTab!==undefined&&(typeof doc.sourceTab!=='string'||doc.sourceTab.length>12000))throw Error('Source tablature is too large.');
  return doc;
 }
 const newId=()=>`c${Date.now().toString(36)}_${Math.floor(Math.random()*1e6).toString(36)}`;
 function makeColumn(beat,id){return {id:id||newId(),section:'',beat,frame:null,standardChord:'',constructionCode:'',notes:[]};}
 function createExample(){const c=[
  {...makeColumn(0,'intro-1'),section:'Intro',frame:frame(4,4),standardChord:'F',constructionCode:'y034',notes:[{string:1,fret:8,duration:1,frame:null},{string:2,fret:9,duration:1,frame:null},{string:3,fret:5,duration:1,frame:null}]},
  {...makeColumn(1,'intro-2'),frame:frame(9,4),standardChord:'Bb',constructionCode:'a#/y034',notes:[{string:2,fret:8,duration:1,frame:null},{string:3,fret:9,duration:1,frame:null},{string:4,fret:6,duration:1,frame:null}]},
  {...makeColumn(2,'intro-3'),frame:frame(4,4),standardChord:'C',constructionCode:'y034',notes:[{string:2,fret:8,duration:1,frame:null},{string:3,fret:9,duration:1,frame:null},{string:4,fret:6,duration:1,frame:null}]},
  {...makeColumn(3,'intro-4'),section:'Turn',frame:frame(11,4),standardChord:'G',constructionCode:'i/y034',notes:[{string:2,fret:10,duration:1,frame:null},{string:3,fret:11,duration:1,frame:null},{string:4,fret:8,duration:1,frame:null}]},
  {...makeColumn(4,'intro-5'),frame:frame(11,4),standardChord:'G',constructionCode:'y034',notes:[{string:2,fret:10,duration:1,frame:null},{string:3,fret:11,duration:1,frame:null},{string:4,fret:8,duration:1,frame:null}]}
 ];return validate({schema:SCHEMA,title:'Five-column guitar example (editable)',globalFrame:frame(4,4),sectionFrames:{},columns:c,sourceTab:null,sourceChordText:null,timingBasis:'symbolic beats (example)',history:[]});}
 function effectiveFrame(doc,col,note){return checkedFrame(note?.frame||col.frame||(col.section&&doc.sectionFrames&&Object.prototype.hasOwnProperty.call(doc.sectionFrames,col.section)?doc.sectionFrames[col.section]:null)||doc.globalFrame);}
 const midi=n=>T.stringPitches[n.string]+n.fret;
 function describeNote(doc,col,note){const f=effectiveFrame(doc,col,note),p=midi(note),loc=T.location(p,f.collection);return {frame:f,midi:p,string:T.stringNames[note.string],stringShort:['B1','B2','B3','T','A','S'][note.string],fret:note.fret,pitch:T.midiName(p),point:loc.number,solfa:loc.sol,isOcean:loc.isOcean,frameOrigin:note.frame?'note':col.frame?'column':col.section&&doc.sectionFrames?.[col.section]?'section':'global'};}
 function describeChord(doc,col){const f=effectiveFrame(doc,col),pcs=[...new Set(col.notes.map(n=>mod(midi(n),12)))].sort((a,b)=>a-b);const candidate=[];
  for(let root=0;root<12;root++)for(const [quality,ints] of [['major',[0,4,7]],['minor',[0,3,7]],['diminished',[0,3,6]],['augmented',[0,4,8]]]){
   const pattern=ints.map(x=>mod(root+x,12)).sort((a,b)=>a-b);
   if(pcs.length===3&&pcs.every((x,i)=>x===pattern[i]))candidate.push({symbol:`${T.toName(root)}${quality==='major'?'':quality==='minor'?'m':quality==='diminished'?'dim':'aug'}`,root,quality});
  }
  let parsed=null,unsupported=false,stack=null,match=null;
  if(col.standardChord.trim())try{parsed=T.parseChordSymbol(col.standardChord.trim());stack=T.regularStack(parsed.root,parsed.intervals,f.collection);
   const chordPcs=[...new Set(parsed.intervals.map(n=>mod(parsed.root+n,12)))].sort((a,b)=>a-b);match=pcs.length===chordPcs.length&&pcs.every((x,i)=>x===chordPcs[i]);
  }catch(e){unsupported=true;}
  return {frame:f,candidate,parsed,unsupported,stack,match,pcs};
 }
 function reframeGlobal(doc,newFrame){const out=copy(validate(doc));out.globalFrame=copy(checkedFrame(newFrame));out.history.push({kind:'reframe-global',frame:out.globalFrame});return validate(out);}
 function setSectionFrame(doc,sectionLabel,newFrame){const out=copy(validate(doc));if(typeof sectionLabel!=='string'||!sectionLabel.trim()||sectionLabel.length>80||['__proto__','constructor','prototype'].includes(sectionLabel))throw Error('Enter a valid nonempty section label before setting its frame.');out.sectionFrames=out.sectionFrames||{};if(newFrame)out.sectionFrames[sectionLabel]=copy(checkedFrame(newFrame));else delete out.sectionFrames[sectionLabel];out.history.push({kind:'reframe-section',section:sectionLabel,frame:newFrame});return validate(out);}
 function setColumnFrame(doc,columnIndex,newFrame){const out=copy(validate(doc));const col=out.columns[columnIndex];if(!col)throw Error('Unknown column.');col.frame=newFrame?copy(checkedFrame(newFrame)):null;return validate(out);}
 function setNoteFrame(doc,columnIndex,stringIndex,newFrame){const out=copy(validate(doc));const n=out.columns[columnIndex]?.notes.find(n=>n.string===stringIndex);if(!n)throw Error('Select an existing note to set its frame.');n.frame=newFrame?copy(checkedFrame(newFrame)):null;return validate(out);}
 function setFret(doc,columnIndex,stringIndex,fret,duration=1){const out=copy(validate(doc)),col=out.columns[columnIndex];if(!col||!Number.isInteger(stringIndex)||stringIndex<0||stringIndex>5)throw Error('Choose an existing column and guitar string.');const existing=col.notes.find(n=>n.string===stringIndex);
  if(fret===null||fret===''){col.notes=col.notes.filter(n=>n.string!==stringIndex);return validate(out);}
  if(!Number.isInteger(fret)||fret<0||fret>MAX_FRET)throw Error('Fret must be an integer from 0 to 24.');if(!(typeof duration==='number'&&Number.isFinite(duration)&&duration>0&&duration<=128))throw Error('Duration must be greater than zero and no more than 128 beats.');
  if(existing){if(existing.source&&(existing.fret!==fret||existing.duration!==duration))existing.sourceEdited=true;existing.fret=fret;existing.duration=duration;}else col.notes.push({string:stringIndex,fret,duration,frame:null});col.notes.sort((a,b)=>a.string-b.string);return validate(out);
 }
 function addColumn(doc,afterIndex){const out=copy(validate(doc));if(out.columns.length>=MAX_COLS)throw Error('The editor is limited to 128 columns.');const prev=out.columns[afterIndex];if(!prev)throw Error('Select a column first.');const next=out.columns[afterIndex+1];let beat=prev.beat+1;if(next&&next.beat<beat)beat=(prev.beat+next.beat)/2;const c=makeColumn(beat);c.section=prev.section;c.frame=copy(prev.frame);out.columns.splice(afterIndex+1,0,c);return validate(out);}
 function removeColumn(doc,index){const out=copy(validate(doc));if(out.columns.length===1)throw Error('At least one column must remain.');if(index<0||index>=out.columns.length)throw Error('Unknown column.');out.columns.splice(index,1);return validate(out);}
 function cloneColumn(doc,index){const out=copy(validate(doc));if(out.columns.length>=MAX_COLS)throw Error('The editor is limited to 128 columns.');const original=out.columns[index];if(!original)throw Error('Unknown column.');const c=copy(original);c.id=newId();const next=out.columns[index+1];c.beat=next?(original.beat+next.beat)/2:original.beat+1;out.columns.splice(index+1,0,c);return validate(out);}
 function placeVoicing(notes){const choices=notes.map(n=>{const arr=[];for(let s=0;s<6;s++){const fret=n.targetMidi-T.stringPitches[s];if(fret<0||fret>MAX_FRET)continue;const cost=(s===n.string?0:30+8*Math.abs(s-n.string))+Math.abs(fret-n.fret)*0.4+(fret>12?(fret-12)*0.6:0);arr.push({string:s,fret,cost});}if(!arr.length)throw Error(`${T.midiName(n.targetMidi)} is outside the playable standard-tuned guitar range (frets 0–24).`);return arr.sort((a,b)=>a.cost-b.cost);});
  let best=null,bestCost=Infinity;function search(i,mask,cost,used){if(cost>=bestCost)return;if(i===notes.length){best=used.slice();bestCost=cost;return;}for(const pos of choices[i]){const flag=1<<pos.string;if(mask&flag)continue;used.push(pos);search(i+1,mask|flag,cost+pos.cost,used);used.pop();}}
  search(0,0,0,[]);if(!best)throw Error('The transposed chord cannot fit on six distinct standard-tuning guitar strings within frets 0–24. No notes were altered.');return best;
 }
 function rotateCollection(f,shift){if(!f)return null;return {...f,collection:1+mod(f.collection-1+shift,12)};}
 function transpose(doc,shift,rotateFrames){if(!Number.isInteger(shift)||Math.abs(shift)>24)throw Error('Transpose by a whole number of semitones between −24 and +24.');const out=copy(validate(doc));
  for(const col of out.columns){const targets=col.notes.map(n=>({...n,targetMidi:midi(n)+shift}));for(const x of targets)if(x.targetMidi<0||x.targetMidi>127)throw Error('Transposition exceeds the MIDI note range 0–127.');const placed=placeVoicing(targets);
   col.notes=targets.map((n,i)=>({string:placed[i].string,fret:placed[i].fret,duration:n.duration,frame:rotateFrames?rotateCollection(n.frame,shift):n.frame,...(n.source?{source:n.source,sourceEdited:true}:{})})).sort((a,b)=>a.string-b.string);
   if(rotateFrames&&col.frame)col.frame=rotateCollection(col.frame,shift);
   if(col.standardChord.trim())try{const c=T.parseChordSymbol(col.standardChord.trim());const newRoot=T.toName(c.root+shift);const newBass=c.bass===null?'':'/'+T.toName(c.bass+shift);col.standardChord=newRoot+c.quality+newBass;}catch(e){out.history.push({kind:'unsupported-chord-transposition',column:col.id,symbol:col.standardChord});}
   if(col.constructionCode.trim()&&shift)out.history.push({kind:'manual-construction-requires-review',column:col.id,code:col.constructionCode});
  }
  if(rotateFrames){out.globalFrame=rotateCollection(out.globalFrame,shift);if(out.sectionFrames)for(const section of Object.keys(out.sectionFrames))out.sectionFrames[section]=rotateCollection(out.sectionFrames[section],shift);}
  out.history.push({kind:'transpose',semitones:shift,rotateFrames:!!rotateFrames});return validate(out);
 }
 function importTab(raw,f=frame(4,6)){checkedFrame(f);const parsed=T.parseTab(raw);if(parsed.columns.length>MAX_COLS)throw Error('This tab has more than 128 symbol columns. Import a shorter excerpt.');const columns=parsed.columns.map((column,i)=>{const c=makeColumn(i,`tab-${i+1}`);c.notes=parsed.events.filter(n=>n.column===column).map(n=>({string:n.sourceString,fret:n.sourceFret,duration:1,frame:null})).sort((a,b)=>a.string-b.string);return c;});return validate({schema:SCHEMA,title:'Imported six-line guitar tab',globalFrame:copy(f),sectionFrames:{},columns,sourceTab:raw,sourceChordText:null,timingBasis:'symbol order only — the original tab does not specify reliable durations',history:[{kind:'import-tab',sourceOrder:parsed.sourceOrder}]});}
 function attachChordLine(doc,raw){if(typeof raw!=='string'||raw.length>5000)throw Error('Enter at most 5,000 characters of chord text.');const bracketed=/\[[^\]\r\n]+\]/.test(raw);const symbols=bracketed?[...raw.matchAll(/\[([^\]\r\n]+)\]/g)].map(x=>x[1]):raw.replace(/\|/g,' ').trim().split(/\s+/).filter(Boolean);if(!symbols.length)throw Error('Enter a chord line or [C]bracketed chord lyrics.');if(symbols.length>MAX_COLS)throw Error('At most 128 chord symbols can be placed in a score.');const out=copy(validate(doc));while(out.columns.length<symbols.length)out.columns.push(makeColumn(out.columns[out.columns.length-1].beat+1));for(const [i,s] of symbols.entries())out.columns[i].standardChord=s;out.sourceChordText=raw;out.history.push({kind:'import-chord-text',bracketed,chords:symbols.length});return validate(out);}
 function exportJSON(doc){return JSON.stringify(validate(doc),null,2)+'\n';}
 function importJSON(str){if(typeof str!=='string'||str.length>250000)throw Error('The JSON file is too large for this editor (250 KB limit).');let p;try{p=JSON.parse(str);}catch(e){throw Error('The file is not valid JSON.');}if(!p.sectionFrames)p.sectionFrames={};return validate(copy(p));}
 const csvCell=v=>{let s=String(v??'');if(/^[\s]*[=+@-]/.test(s)&&typeof v==='string')s="'"+s;return '"'+s.replaceAll('"','""')+'"';};
 function exportCSV(doc){validate(doc);const headers=['column_id','section','beat','duration_beats','string','string_name','open_midi','fret','sounding_midi','sounding_pitch','frame_collection','frame_home','frame_source','permanent_point','solfa_or_ocean','is_ocean','conventional_chord','construction_code'];const rows=[headers];for(const c of doc.columns)for(const n of c.notes){const d=describeNote(doc,c,n);rows.push([c.id,c.section,c.beat,n.duration,d.stringShort,d.string,T.stringPitches[n.string],n.fret,d.midi,d.pitch,d.frame.collection,d.frame.home,d.frameOrigin,d.point,d.solfa,d.isOcean,c.standardChord,c.constructionCode]);}return rows.map(row=>row.map(csvCell).join(',')).join('\r\n')+'\r\n';}
 function exportText(doc,view){validate(doc);const opts={showFrets:!!view.showFrets,showLocations:!!view.showLocations,showAbsolute:!!view.showAbsolute,labels:view.labels||'number',strings:view.strings||'coordinate',showConventional:view.showConventional!==false,showConstruction:view.showConstruction!==false,showFrames:view.showFrames!==false};
  const modeNames={Do:'Ionian',Re:'Dorian',Mi:'Phrygian',Fa:'Lydian',Sol:'Mixolydian',La:'Aeolian',Ti:'Locrian'}, symbols={Do:'D',De:'cd',Re:'R',Ri:'de',Mi:'M',Fa:'F',Fo:'fg',Sol:'S',Sa:'ga',La:'L',Li:'ab',Ti:'T'};
   const nameFor=d=>opts.labels==='solfa'?d.solfa:opts.labels==='mode'?(modeNames[d.solfa]||d.solfa):opts.labels==='symbol'?(symbols[d.solfa]||d.solfa):opts.labels==='absolute'?T.toName(d.midi):d.point;
  const form=d=>{const p=[];if(opts.showFrets)p.push(String(d.fret));if(opts.showLocations)p.push('('+nameFor(d)+')');if(opts.showAbsolute&&opts.labels!=='absolute')p.push('['+d.pitch+']');return p.join('')||'●';};
  const cells=doc.columns.map(c=>Array.from({length:6},(_,s)=>{const n=c.notes.find(n=>n.string===s);return n?form(describeNote(doc,c,n)):'—';}));const w=Math.max(8,...cells.flat().map(x=>x.length+2));const pad=v=>String(v??'').padEnd(w);
  const lines=[`Musical Coordinates notation: ${doc.title}`,`Physical strings low E → high E. Timing: ${doc.timingBasis}.`,`Global frame ${doc.globalFrame.collection}:${doc.globalFrame.home}`,''];
  if(opts.showFrames)lines.push('Frame      |'+doc.columns.map(c=>pad(effectiveFrame(doc,c).collection+':'+effectiveFrame(doc,c).home)).join('|')+'|');
  if(opts.showConventional)lines.push('Chord      |'+doc.columns.map(c=>pad(c.standardChord)).join('|')+'|');
  for(let s=0;s<6;s++){const str=opts.strings==='coordinate'?['B1','B2','B3','T','A','S'][s]:T.stringTuning[s];lines.push(str.padEnd(11)+'|'+doc.columns.map((c,i)=>pad(cells[i][s])).join('|')+'|');}
  if(opts.showConstruction)lines.push('Construction|'+doc.columns.map(c=>pad(c.constructionCode)).join('|')+'|');
  return lines.join('\n')+'\n';}
 return {SCHEMA,MAX_FRET,MAX_COLS,frame,createExample,makeColumn,validate,effectiveFrame,describeNote,describeChord,reframeGlobal,setSectionFrame,setColumnFrame,setNoteFrame,setFret,addColumn,removeColumn,cloneColumn,transpose,importTab,attachChordLine,importJSON,exportJSON,exportCSV,exportText,placeVoicing};
});
