(function(root,factory){const api=factory(typeof module==='object'&&module.exports?require('../v092/curriculum-core.js'):root.MCCurriculum);if(typeof module==='object'&&module.exports)module.exports=api;else root.MCStudio=api;})(globalThis,function(C){
'use strict';
const tuning=[40,45,50,55,59,64], stringNames=['B1','B2','B3','Tenor','Alto','Soprano'];
function describe(p,a,h,b){const r=C.mod(p),m=C.registered(p,a,b);return {p,r,m,name:C.names[r],foreground:C.land.indexOf(r)+1||null,absolute:C.pitches[C.mod(m)],home:C.names[C.land[h]],cyclic:C.mod(r-C.land[h]),signed:p-C.land[h],band:Math.floor((p+12*b)/12),relativeRegister:p+12*b};}
function fromMidi(m,a,b){return m-60-a-12*b;}
function fretboard(){return tuning.flatMap((open,s)=>Array.from({length:13},(_,f)=>({s,f,m:open+f})));}
function matches(m){return fretboard().filter(c=>c.m===m);}
function triadAt(p){const r=C.mod(p),i=C.land.indexOf(r);return i<0?null:C.triadRegistered(i).map(n=>n+p-r);}
function voiceLeading(a,b){if(a.length!==b.length)throw Error('Matched voices required');const movements=a.map((p,i)=>b[i]-p);return {movements,cost:movements.reduce((s,x)=>s+Math.abs(x),0)};}
function listeningExample(a,h,b,p){return {home:C.registered(C.land[h],a,b),target:C.registered(p,a,b),name:C.names[C.mod(p)],cyclic:C.mod(p-C.land[h])};}
return {tuning,stringNames,describe,fromMidi,fretboard,matches,triadAt,voiceLeading,listeningExample};});
