/* v0.89 prototype, no participant data bundled. MIT software. */
(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.MCLab=api;})(globalThis,function(){
'use strict';
const mod=(x,n=12)=>((x%n)+n)%n;
const land=[0,2,4,5,7,9,11];
const names=['Do','De','Re','Ri','Mi','Fa','Fo','Sol','Sa','La','Li','Ti'];
const pitches=['C','C♯/D♭','D','D♯/E♭','E','F','F♯/G♭','G','G♯/A♭','A','A♯/B♭','B'];
const arms={A:'Optimized conventional instruction',B:'Conventional labels + integrated mathematical map',C:'Permanent identities + rules and tables',D:'Permanent identities + visual geography'};
function score(item){const s=item.stimulus;switch(item.task){
case 'interval': return mod(s.second-s.first);
case 'degree': return [...s.collection].sort((a,b)=>mod(a-s.home)-mod(b-s.home)).indexOf(s.first)+1;
case 'triad': {const c=[...s.collection].sort((a,b)=>mod(a-s.first)-mod(b-s.first));return [c[0],c[2],c[4]];}
case 'transpose':return mod(s.first+s.increment);
case 'line':return s.to-s.from;
case 'cycle':return mod(s.start+s.step,s.size);
case 'frame':return mod(s.local+s.offset,s.size);
case 'grid':return mod(s.x+s.weight*s.y,s.size);
default:throw Error('Unknown task');}}
function equal(a,b){return JSON.stringify(a)===JSON.stringify(b);}
function transfer(form){if(!['A','B'].includes(form))throw Error('Invalid form');const d=form==='A'?0:2;const examples=[
['line',{from:3+d,to:-2-d},'A lift moves from floor {from} to floor {to}. What is the signed change?'],
['cycle',{start:8+d,step:5,size:12},'A circular buffer of size {size} starts at index {start}. Move {step} places. What index results (0 to size−1)?'],
['frame',{local:7+d,offset:4,size:12},'A circular map uses local location {local} and alignment offset {offset}. What is the global index modulo {size}?'],
['grid',{x:2+d,y:3,weight:5,size:12},'A robot grid uses index = x + {weight} × y modulo {size}. What index is at x={x}, y={y}?'],
['line',{from:-4-d,to:3+d},'A timeline goes from coordinate {from} to coordinate {to}. What is the signed change?'],
['cycle',{start:2+d,step:-5,size:12},'A circular display of size {size} starts at {start}. Move {step} places. What index results (0 to size−1)?'],
['frame',{local:1+d,offset:-5,size:12},'A local ring coordinate is {local}. The global offset is {offset}. Find the global index modulo {size}.'],
['grid',{x:-2-d,y:1,weight:5,size:12},'A grid uses index = x + {weight} × y modulo {size}. Find the index at x={x}, y={y}.']];
return examples.map(([task,stimulus,template],i)=>{const item={item_id:`V89-T${form}-${i+1}`,task,stimulus,role:'transfer',prompt:template.replace(/\{(\w+)\}/g,(_,k)=>stimulus[k])};return {...item,answer:score(item)};});}
function assessment(bank,form){if(!['A','B'].includes(form))throw Error('Invalid form');return bank.forms[form].flatMap(b=>b.trials);}
function summarize(rows){const scored=rows.filter(r=>r.role==='scored'), held=scored.filter(r=>r.novelty==='held_both'), t=rows.filter(r=>r.role==='transfer');const group=rs=>({n:rs.length,correct:rs.filter(r=>r.correct).length,skipped:rs.filter(r=>r.response===null).length});return {assessment:group(scored),held_both:group(held),transfer:group(t),practice:group(rows.filter(r=>r.role==='practice'))};}
function record(item,response,meta){return {item_id:item.item_id,task:item.task,role:item.role,novelty:item.novelty??null,previous_task:item.previous_task??null,transition:item.transition??null,stimulus:item.stimulus,response,correct:equal(response,score(item)),elapsed_ms:Math.max(0,Math.round(meta.elapsed_ms)),hints:meta.hints,edits:meta.edits,visibility_changes:meta.visibility_changes};}
return {mod,land,names,pitches,arms,score,equal,transfer,assessment,summarize,record};});
