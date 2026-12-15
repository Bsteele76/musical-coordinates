(function(root,factory){const n=typeof module==='object'&&module.exports;const api=factory(n?require('../v092/curriculum-core.js'):root.MCCurriculum,n?require('../v093/studio-core.js'):root.MCStudio,n?require('../v098/identity-core.js'):root.MCIdentity);if(n)module.exports=api;else root.MCFoundation=api;})(globalThis,function(C,S,I){
'use strict';
const initial=()=>({a:0,b:0,h:0,pentHome:0,foreground:'seven',p:0,phrase:[]});
const name=p=>I.identity(p).name;
function midi(p,s){return C.registered(p,s.a,s.b);}
function events(clip){const {notes,a,band,beat,home,kind}=clip,s={a,b:band};let ev=notes.flatMap((p,i)=>p===null?[]:[{m:midi(p,s),start:.15+i*beat,duration:beat*.78,gain:.035}]);let end=.15+notes.length*beat;if(kind==='triad'){ev.push(...notes.filter(p=>p!==null).map(p=>({m:midi(p,s),start:end+.15,duration:.85,gain:.023})));end+=1;}if(home!==null)ev.unshift({m:midi(home,s),start:0,duration:end+.1,gain:.018});return ev;}
function activeHome(s){return I.home(s,s);}
function scaleClip(s){return {notes:I.scale(s,s),a:s.a,band:s.b,home:activeHome(s),beat:.38,kind:'sequence'};}
function phraseClip(s){return {notes:s.phrase,a:s.a,band:s.b,home:null,beat:.5,kind:'sequence'};}
function cells(index){if(index===0)return [0,4].map(p=>({p}));if(index===1)return [0,4,7].map(p=>({p}));if(index===3)return Array.from({length:25},(_,i)=>({p:i-12}));if(index>=7)return Array.from({length:48},(_,i)=>({x:i%12,y:Math.floor(i/12),p:i%12+5*Math.floor(i/12)}));return Array.from({length:12},(_,p)=>({p}));}
function grade(m,answers){return m.questions.reduce((n,q,i)=>n+(answers[i]===q.answer?1:0),0);}
function instrument(s){return S.matches(midi(s.p,s)).map(x=>`${S.stringNames[x.s]} fret ${x.f}`);}
return {initial,name,midi,events,activeHome,scaleClip,phraseClip,cells,grade,instrument,cue:(p,s)=>I.cue(p,s),clock:C.clock,hz:C.hz,orders:I.orders,mod:C.mod};});
