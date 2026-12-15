(function(root,factory){const node=typeof module==='object'&&module.exports;const api=factory(node?require('../v092/curriculum-core.js'):root.MCCurriculum,node?require('../v093/studio-core.js'):root.MCStudio,node?require('../v094/practice-core.js'):root.MCPractice);if(node)module.exports=api;else root.MCWorkspace=api;})(globalThis,function(C,S,P){
'use strict';
const tabs=['learn','listen','play','build','practice','explore'];
function initial(){return {a:0,h:5,b:0,p:4,root:4,phrase:[4,7,4],tab:'learn',lesson:1,path:'coordinate',rows:5,x:0,y:0,stars:false,drone:true,instrument:'guitar',task:'landmark',format:'visual',pool:'land'};}
const range=(n,lo,hi)=>Number.isInteger(n)&&n>=lo&&n<=hi;
function update(s,k,v){const valid={a:()=>range(v,0,11),h:()=>range(v,0,6),b:()=>range(v,-2,2),p:()=>range(v,-120,120),root:()=>range(v,-120,120)&&C.land.includes(C.mod(v)),phrase:()=>Array.isArray(v)&&v.length<=8&&v.every(p=>range(p,-120,120)),tab:()=>tabs.includes(v),lesson:()=>range(v,1,12),path:()=>['coordinate','conventional'].includes(v),rows:()=>[1,5,12].includes(v),x:()=>range(v,-12,12),y:()=>range(v,-6,6),stars:()=>typeof v==='boolean',drone:()=>typeof v==='boolean',instrument:()=>['piano','guitar'].includes(v),task:()=>P.tasks.includes(v),format:()=>['audio','visual'].includes(v),pool:()=>['land','all'].includes(v)};if(!Object.hasOwn(valid,k)||!valid[k]())throw Error('Invalid '+k);return {...s,[k]:k==='phrase'?[...v]:v};}
function selectMidi(s,m){return update(s,'p',S.fromMidi(m,s.a,s.b));}
function append(s,ps=[s.p]){if(s.phrase.length+ps.length>8)throw Error('Phrase holds at most eight notes');return update(s,'phrase',[...s.phrase,...ps]);}
function inspect(s,p=s.p){return S.describe(p,s.a,s.h,s.b);}
function cells(s){return Array.from({length:s.rows},(_,j)=>Array.from({length:12},(_,i)=>{const x=s.x+i,y=s.y+j,p=x+5*y;return {x,y,...inspect(s,p)};}));}
function chord(s){return S.triadAt(s.root);}
function noteText(s,p){const d=inspect(s,p);return `${d.name} (${d.relativeRegister})${s.stars?' · '+d.absolute+' / MIDI '+d.m:''}`;}
function events(s,kind){const m=p=>C.registered(p,s.a,s.b),e=P.evt,r=C.land[s.h];if(kind==='note')return [e(m(s.p))];if(kind==='home')return [e(m(r),0,1.2)];if(kind==='target')return [e(m(r),0,2.6,.021),e(m(s.p),.6,.8)];if(kind==='motif')return P.motifEvents(s.a,s.h,s.b);if(kind==='scale')return P.modeEvents(s.a,s.h,s.b,s.h,false);if(kind==='phrase')return P.phraseEvents(s.phrase,s.a,s.h,s.b,s.drone);if(kind==='chord')return [...chord(s).map((p,i)=>e(m(p),i*.42,.35)),...chord(s).map(p=>e(m(p),1.5,.8,.022))];throw Error('Invalid sound');}
function quizSettings(s,seed){return {a:s.a,h:s.h,b:s.b,chromatic:s.pool==='all',seed};}
function quizKey(s){return [s.a,s.h,s.b,s.task,s.format,s.pool].join(':');}
function category(s){return ['harmony','rotation'].includes(s.task)?'symbolic':s.format;}
function audioSafe(es){return es.every(e=>Number.isFinite(e.m)&&e.m>=24&&e.m<=108&&e.start>=0&&e.duration>=.1&&e.start+e.duration<=4.1&&e.gain>=0&&e.gain<=.04);}
return {tabs,initial,update,selectMidi,append,inspect,cells,chord,noteText,events,quizSettings,quizKey,category,audioSafe};});
