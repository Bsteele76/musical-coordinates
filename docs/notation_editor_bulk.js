/* Musical Coordinates notation editor: lossless-for-modeled-fields rectangular grid operations.
   Clipboard TSV represents fret cells only. Internal copies also preserve durations and note frames.
   All changes are atomic: validate a new document before returning it; never mutate the source.
*/
(function(root,factory){
 const api=factory(typeof module==='object'&&module.exports?require('./notation_editor_core.js'):root.CoordinateEditor);
 if(typeof module==='object'&&module.exports)module.exports=api;
 if(root)root.CoordinateBulk=api;
})(typeof globalThis!=='undefined'?globalThis:this,function(E){'use strict';
 if(!E)throw Error('notation_editor_core.js must load before notation_editor_bulk.js');
 const copy=x=>JSON.parse(JSON.stringify(x));
 const cloneDoc=doc=>copy(E.validate(doc));
 const range=(c1,s1,c2,s2)=>({left:Math.min(c1,c2),right:Math.max(c1,c2),top:Math.min(s1,s2),bottom:Math.max(s1,s2)});
 const position=(doc,r)=>{if(!r||![r.left,r.right,r.top,r.bottom].every(Number.isInteger)||r.left<0||r.right>=doc.columns.length||r.left>r.right||r.top<0||r.bottom>5||r.top>r.bottom)throw Error('Select a valid rectangular range of guitar cells.');};
 function copyCells(doc,r){E.validate(doc);position(doc,r);const rows=[];
  for(let s=r.top;s<=r.bottom;s++){const row=[];for(let c=r.left;c<=r.right;c++){
   const n=doc.columns[c].notes.find(n=>n.string===s);
   row.push(n?{fret:n.fret,duration:n.duration,frame:n.frame?copy(n.frame):null}:null);
  }rows.push(row);}
  const tsv=rows.map(row=>row.map(n=>n?String(n.fret):'').join('\t')).join('\n');
  return {kind:'musical-coordinates.tab-block.v1',rows,tsv,height:rows.length,width:rows[0].length};
 }
 function fromTSV(raw){if(typeof raw!=='string'||raw.length>30000)throw Error('Paste text is too large (30,000 characters maximum).');
  const lines=raw.replace(/\r\n?/g,'\n').replace(/\n+$/,'').split('\n');
  if(!lines.length||!lines[0].length&&lines.length===1)throw Error('Paste some fret numbers first.');
  const cells=lines.map(line=>line.split('\t'));const width=Math.max(...cells.map(x=>x.length));
  if(!width||width>128||cells.length>6)throw Error('A pasted block must have up to 6 strings and 128 moments.');
  const rows=cells.map((line,r)=>Array.from({length:width},(_,c)=>{
    const rawVal=(line[c]||'').trim();if(rawVal===''||rawVal==='—'||rawVal==='-'||rawVal==='·'||rawVal==='.')return null;
    if(!/^(?:[0-9]|1[0-9]|2[0-4])$/.test(rawVal))throw Error(`Invalid fret “${rawVal}” at pasted row ${r+1}, column ${c+1}. Use 0–24 or blank for an empty cell.`);
    return {fret:Number(rawVal),duration:1,frame:null};
  }));
  return {kind:'musical-coordinates.tab-block.v1',rows,tsv:raw,height:rows.length,width};
 }
 function checkBlock(b){if(!b||b.kind!=='musical-coordinates.tab-block.v1'||!Array.isArray(b.rows)||!b.rows.length||b.rows.length>6||!Array.isArray(b.rows[0])||!b.rows[0].length||b.rows[0].length>128)throw Error('Clipboard contains no valid rectangular fret block.');
  const width=b.rows[0].length;for(const row of b.rows){if(!Array.isArray(row)||row.length!==width)throw Error('The clipboard rectangle has inconsistent row widths.');for(const n of row)if(n!==null){if(!n||!Number.isInteger(n.fret)||n.fret<0||n.fret>24||!(Number.isFinite(n.duration)&&n.duration>0&&n.duration<=128)||!(n.frame===null||n.frame===undefined||Number.isInteger(n.frame.collection)&&Number.isInteger(n.frame.home)&&n.frame.collection>=1&&n.frame.collection<=12&&n.frame.home>=1&&n.frame.home<=7))throw Error('The clipboard block includes an invalid note.');}}
  return width;
 }
 function pasteCells(doc,startCol,startString,block){const out=cloneDoc(doc),width=checkBlock(block);
  if(!Number.isInteger(startCol)||startCol<0||startCol>=out.columns.length||!Number.isInteger(startString)||startString<0||startString>5)throw Error('Choose an existing destination cell.');
  if(startString+block.rows.length>6)throw Error('This block extends below the Soprano string. Paste closer to Bass 1.');
  if(startCol+width>128)throw Error('This paste would exceed the editor’s 128-moment limit. Nothing changed.');
  while(out.columns.length<startCol+width){const last=out.columns[out.columns.length-1],c=E.makeColumn(last.beat+1);c.section=last.section;c.frame=last.frame?copy(last.frame):null;out.columns.push(c);}
  for(let r=0;r<block.rows.length;r++)for(let c=0;c<width;c++){
   const str=startString+r,col=out.columns[startCol+c],src=block.rows[r][c];
   col.notes=col.notes.filter(n=>n.string!==str);
   if(src){col.notes.push({string:str,fret:src.fret,duration:src.duration,frame:src.frame?copy(src.frame):null});col.notes.sort((a,b)=>a.string-b.string);}
  }
  out.history.push({kind:'paste-fret-block',startCol,startString,width,height:block.rows.length});
  return E.validate(out);
 }
 function clearCells(doc,r){const out=cloneDoc(doc);position(out,r);for(let c=r.left;c<=r.right;c++)out.columns[c].notes=out.columns[c].notes.filter(n=>n.string<r.top||n.string>r.bottom);
  out.history.push({kind:'clear-cell-block',range:r});return E.validate(out);
 }
 function insertBlank(doc,afterIndex,count){const out=cloneDoc(doc);
  if(!Number.isInteger(afterIndex)||afterIndex<0||afterIndex>=out.columns.length)throw Error('Choose an existing moment first.');
  if(!Number.isInteger(count)||count<1||count>32)throw Error('Insert 1–32 moments at a time.');
  if(out.columns.length+count>E.MAX_COLS)throw Error('Cannot insert beyond 128 moments. Nothing changed.');
  const prev=out.columns[afterIndex];
  const fresh=Array.from({length:count},(_,i)=>{const c=E.makeColumn(prev.beat+i+1);c.section=prev.section;c.frame=prev.frame?copy(prev.frame):null;return c;});
  for(const c of out.columns.slice(afterIndex+1))c.beat+=count;
  out.columns.splice(afterIndex+1,0,...fresh);
  out.history.push({kind:'insert-blank-moments',afterIndex,count});return E.validate(out);
 }
 function duplicateMoments(doc,left,right,afterIndex=right){const out=cloneDoc(doc);
  if(![left,right,afterIndex].every(Number.isInteger)||left<0||right<left||right>=out.columns.length||afterIndex<0||afterIndex>=out.columns.length)throw Error('Choose a valid range of moments.');
  const count=right-left+1;if(out.columns.length+count>E.MAX_COLS)throw Error('Duplication would exceed 128 moments. Nothing changed.');
  const anchor=out.columns[afterIndex].beat,source=out.columns.slice(left,right+1),sourceBeat=source[0].beat;
  const clones=source.map((col,i)=>{const c=copy(col);c.id=`dup-${Date.now().toString(36)}-${i}-${Math.floor(Math.random()*999999)}`;c.beat=anchor+1+col.beat-sourceBeat;
    c.notes=c.notes.map(n=>{const x=copy(n);delete x.source;delete x.sourceEdited;return x;});return c;});
  const tail=out.columns.slice(afterIndex+1),last=clones[clones.length-1].beat;
  const delta=tail.length?Math.max(0,last+1-tail[0].beat):0;
  tail.forEach(col=>{col.beat+=delta;});out.columns.splice(afterIndex+1,0,...clones);
  out.history.push({kind:'duplicate-moments',from:[left,right],afterIndex,count});return E.validate(out);
 }
 return {range,copyCells,fromTSV,pasteCells,clearCells,insertBlank,duplicateMoments};
});
