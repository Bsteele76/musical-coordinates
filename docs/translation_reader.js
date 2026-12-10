/* Musical Coordinates: explicitly scoped numeric-tab + common chord translator.
   Deterministic, browser-local, no network or dependencies.
   Original input stays available; no silent loss of unsupported notation. */
(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;if(root)root.MusicalTranslate=api;})(typeof globalThis!=='undefined'?globalThis:this,function(){'use strict';
 const names=['Do','De','Re','Ri','Mi','Fa','Fo','Sol','Sa','La','Li','Ti'];
 const pointNumbers=['1','1.5','2','2.5','3','4','4.5','5','5.5','6','6.5','7'];
 const homeOffsets=[0,2,4,5,7,9,11];
 const chromatic=['A','A♯','B','C','C♯','D','D♯','E','F','F♯','G','G♯'];
 const standard=['C','C♯','D','D♯','E','F','F♯','G','G♯','A','A♯','B'];
 const stringNames=['Bass 1','Bass 2','Bass 3','Tenor','Alto','Soprano'];
 const stringPitches=[40,45,50,55,59,64]; // E2,A2,D3,G3,B3,E4
 const stringTuning=['E2','A2','D3','G3','B3','E4'];
 const mod=(x,n)=>((x%n)+n)%n;
 function targetCollection(o){return o.follow?1+mod(o.collection-1+o.shift,12):o.collection;}
 function origin(collection){return mod(9+collection-1,12);}
 function pitchForSlot(i,collection){return mod(origin(collection)+i,12);}
 function location(pitch,collection){const i=mod(pitch-origin(collection),12);return {slot:i,sol:names[i],number:pointNumbers[i],isOcean:!homeOffsets.includes(i)};}
 function toName(pc){return standard[mod(pc,12)];}
 function midiName(midi){return toName(midi)+' '+(Math.floor(midi/12)-1);}
 function withChecks(o){if(!o||!Number.isInteger(o.collection)||o.collection<1||o.collection>12||!Number.isInteger(o.home)||o.home<1||o.home>7||!Number.isInteger(o.shift)||Math.abs(o.shift)>12)throw Error('Choose valid collection, home and transposition settings.');return o;}
 function parseTab(raw){if(typeof raw!=='string'||raw.length>12000)throw Error('Paste at most 12,000 characters of numeric guitar tab.');
  const lines=raw.split(/\r?\n/).filter(s=>s.trim());if(lines.length!==6)throw Error('The pilot accepts exactly six guitar tab lines from one system.');
  const rows=lines.map((line,i)=>{const match=line.match(/^\s*([A-Ga-g])\s*\|([^\r\n]*)$/);if(!match)throw Error(`Line ${i+1} must start with a conventional tuning label and | (e.g. e|--0--).`);
   const body=match[2];if(/[^0-9\s.\-|]/.test(body))throw Error(`Line ${i+1} has tablature technique or text outside numeric frets. This pilot does not silently drop bends, slides, hammer-ons or lyrics.`);
   if(/\d{3,}/.test(body))throw Error(`Line ${i+1} has a fret number longer than two digits.`);
   const frets=[...body.matchAll(/\d{1,2}/g)].map(m=>({column:m.index,fret:Number(m[0])}));
   for(const f of frets)if(f.fret>24)throw Error('Fret numbers above 24 are outside this pilot.');
   return {letter:match[1].toUpperCase(),frets,body};
  });
  const letters=rows.map(x=>x.letter).join('');
  const high='EBGDAE',low='EADGBE';
  if(letters!==high&&letters!==low)throw Error('Expected standard tuning: e B G D A E (traditional) or E A D G B e (low E on top). Alternate tunings are not inferred.');
  const events=[];
  rows.forEach((row,index)=>{const sourceString=letters===high?5-index:index;
   for(const f of row.frets){const originalMidi=stringPitches[sourceString]+f.fret;events.push({column:f.column,sourceString,sourceFret:f.fret,originalMidi});}
  });
  if(!events.length)throw Error('No numeric frets were found.');
  if(events.length>1000)throw Error('This tab excerpt has more than 1,000 notes.');
  const columns=[...new Set(events.map(e=>e.column))].sort((a,b)=>a-b);
  return {events,columns,sourceOrder:letters===high?'traditional':'bass-first',sourceWidth:Math.max(...rows.map(r=>r.body.length))};
 }
 function placeChord(notes){
  if(notes.length>6)throw Error('More than six simultaneous notes cannot be placed on six guitar strings.');
  let best=null,bestCost=Infinity;
  const choices=notes.map(n=>{
   const arr=[];for(let s=0;s<6;s++){const fret=n.midi-stringPitches[s];if(fret<0||fret>24)continue;
    const cost=(s===n.sourceString?0:10+6*Math.abs(s-n.sourceString))+0.6*Math.abs(fret-n.sourceFret)+Math.max(0,fret-12)*0.2;
    arr.push({s,fret,cost});}
   if(!arr.length)throw Error(`The transposed note ${midiName(n.midi)} cannot be played in standard guitar tuning on frets 0–24. Try a smaller transposition or different register.`);
   return arr.sort((a,b)=>a.cost-b.cost);
  });
  function visit(i,occupied,cost,assigned){if(cost>=bestCost)return;if(i===notes.length){bestCost=cost;best=assigned.slice();return;}
   for(const c of choices[i]){if(occupied.has(c.s))continue;occupied.add(c.s);assigned.push(c);visit(i+1,occupied,cost+c.cost,assigned);assigned.pop();occupied.delete(c.s);}
  }
  visit(0,new Set(),0,[]);
  if(!best)throw Error('This transposition creates a chord that cannot be placed on six distinct strings within frets 0–24. No notes were removed.');
  notes.forEach((e,i)=>{e.targetString=best[i].s;e.targetFret=best[i].fret;});
 }
 function translateTab(raw,options){const o=withChecks(options),parsed=parseTab(raw),destination=targetCollection(o),events=parsed.events.map(e=>({...e,midi:e.originalMidi+o.shift}));
  for(const col of parsed.columns)placeChord(events.filter(e=>e.column===col));
  return {...parsed,events,targetCollection:destination,sourceCollection:o.collection,shift:o.shift,home:o.home,follow:o.follow};
 }
 function formatTab(result,mode='frets'){
  if(!['frets','solfa','numeric'].includes(mode))throw Error('Unknown tab label display.');
  const {events,columns,targetCollection:collection}=result;
  const vals=events.map(e=>mode==='frets'?String(e.targetFret):mode==='solfa'?location(e.midi,collection).sol:location(e.midi,collection).number);
  const w=Math.max(4,...vals.map(s=>s.length+2));
  const byCol=new Map();events.forEach((e,i)=>byCol.set(`${e.column}:${e.targetString}`,vals[i]));
  const rows=[];rows.push(`Frame ${result.sourceCollection}:${result.home} → ${result.targetCollection}:${result.home}  | transposition ${result.shift>=0?'+':''}${result.shift} semitones`);
  rows.push(`View: ${mode==='frets'?'frets on physical strings':mode==='solfa'?'permanent solfa / ocean names':'permanent point and ocean numbers'}`);
  rows.push(`Columns are symbol order, NOT measured note durations.`);rows.push('');
  for(let s=0;s<6;s++){
   const cells=columns.map(col=>{const txt=byCol.get(`${col}:${s}`);if(!txt)return '-'.repeat(w);
    const extra=w-txt.length;return '-'+txt+'-'.repeat(Math.max(0,extra-1));});
   rows.push(`${stringNames[s].padEnd(9)} ${stringTuning[s].padEnd(2)} |${cells.join('|')}|`);
  }
  return rows.join('\n');
 }
 const qualityMap={
  '':[0,4,7],'maj':[0,4,7],'M':[0,4,7],
  'm':[0,3,7],'min':[0,3,7],'-':[0,3,7],
  'dim':[0,3,6],'o':[0,3,6],'°':[0,3,6],
  'aug':[0,4,8],'+':[0,4,8],
  'sus2':[0,2,7],'sus4':[0,5,7],
  '5':[0,7], '6':[0,4,7,9],'m6':[0,3,7,9],
  '7':[0,4,7,10], 'maj7':[0,4,7,11],'M7':[0,4,7,11],'m7':[0,3,7,10],
  'mMaj7':[0,3,7,11],'m7b5':[0,3,6,10], 'dim7':[0,3,6,9],
  'add9':[0,4,7,14], 'madd9':[0,3,7,14], '9':[0,4,7,10,14],
  'maj9':[0,4,7,11,14], 'm9':[0,3,7,10,14],
  '11':[0,4,7,10,14,17], '13':[0,4,7,10,14,17,21]
 };
 const pitchByLetter={C:0,D:2,E:4,F:5,G:7,A:9,B:11};
 function chordRootPC(letter,alter){return mod(pitchByLetter[letter.toUpperCase()]+(alter==='#'?1:alter==='b'?-1:0),12);}
 function parseChordSymbol(str){const m=str.match(/^([A-Ga-g])([#b]?)([^/]*?)(?:\/([A-Ga-g])([#b]?))?$/);if(!m)throw Error(`Could not recognize the chord symbol “${str}”.`);
  const suffix=m[3];if(!Object.prototype.hasOwnProperty.call(qualityMap,suffix))throw Error(`The chord quality “${suffix}” in “${str}” is not supported yet. The original chord was not approximated.`);
  return {original:str,root:chordRootPC(m[1],m[2]),bass:m[4]?chordRootPC(m[4],m[5]):null,quality:suffix,intervals:qualityMap[suffix].slice()};
 }
 function regularStack(rootPC,intervals,collection){const r=location(rootPC,collection);if(r.isOcean||intervals.length<3||intervals.length>4)return null;
  const idx=homeOffsets.indexOf(r.slot),set=intervals.map(n=>mod(rootPC+n,12)).sort((a,b)=>a-b);
  const expected=Array.from({length:intervals.length},(_,i)=>pitchForSlot(homeOffsets[(idx+2*i)%7],collection)).sort((a,b)=>a-b);
  return set.every((v,i)=>v===expected[i])?`${idx+1}${intervals.length-1}`:null;
 }
 function translateChords(raw,options){const o=withChecks(options);if(typeof raw!=='string'||raw.length>5000)throw Error('Paste no more than 5,000 characters of chord symbols.');
  // Bracketed chord-over-lyrics input is reversible at the text level: all non-chord text is copied exactly.
  const bracketed=/\[[^\]\r\n]+\]/.test(raw);
  const symbols=bracketed?[...raw.matchAll(/\[([^\]\r\n]+)\]/g)].map(m=>m[1]):raw.replace(/\|/g,' ').trim().split(/\s+/).filter(Boolean);
  if(!symbols.length)throw Error('Enter chord symbols or bracketed chord-over-lyrics text such as [C]Amazing [G]grace.');
  if(symbols.length>100)throw Error('Translate up to 100 chord symbols at a time.');
  const dest=targetCollection(o),chords=symbols.map(parseChordSymbol),lines=[];
  const explain=chord=>{const root=mod(chord.root+o.shift,12),bass=chord.bass===null?null:mod(chord.bass+o.shift,12);
    const loc=location(root,dest),bLoc=bass===null?null:location(bass,dest);
    const symbol=`${toName(root)}${chord.quality}${bass===null?'':'/'+toName(bass)}`;
    const semitones=chord.intervals.map(i=>`${i>=0?'+':''}${i}`).join(', '),stack=regularStack(root,chord.intervals,dest);
    return {root,bass,loc,bLoc,symbol,semitones,stack};};
  lines.push(`Source ${o.collection}:${o.home} → Destination ${dest}:${o.home}; transpose ${o.shift>=0?'+':''}${o.shift} semitones`);
  lines.push('Root = permanent point/ocean. Construction = semitones above that root.');lines.push('');
  if(bracketed){
    let offset=0;const replaced=raw.replace(/\[([^\]\r\n]+)\]/g,(_,part)=>{const chord=chords[offset++],x=explain(chord);return '['+x.loc.sol+(x.stack?' '+x.stack:'')+']';});
    lines.push('CHORDS OVER LYRICS · unchanged lyric text outside brackets:');lines.push(replaced);lines.push('');lines.push('EXACT CONSTRUCTION OF EACH BRACKET:');
  }
  for(const chord of chords){const x=explain(chord);
   lines.push(`${chord.original.padEnd(9)} → ${x.symbol.padEnd(9)}  ${x.loc.sol} [${x.loc.number}]${x.bLoc?' / '+x.bLoc.sol+' ['+x.bLoc.number+']':''}`);
   lines.push(`            construction [${x.semitones}]${x.stack?' · regular diatonic stack '+x.stack:''}`);
  }
  lines.push('');lines.push('Stack shorthand is a defined pilot: root-address + number of +2 point jumps.');
  return {chords,lines,targetCollection:dest,bracketed};
 }
 return {names,pointNumbers,homeOffsets,chromatic,stringNames,stringTuning,stringPitches,location,toName,midiName,pitchForSlot,targetCollection,parseTab,translateTab,formatTab,parseChordSymbol,translateChords,regularStack};
});
