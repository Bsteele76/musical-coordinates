(function(root,factory){const node=typeof module==='object'&&module.exports;const api=factory(node?require('../v092/curriculum-core.js'):root.MCCurriculum,node?require('../v094/practice-core.js'):root.MCPractice);if(node)module.exports=api;else root.MCIdentity=api;})(globalThis,function(C,P){
'use strict';
// User-supplied Excel table, 2026-12-15. Strings are addresses, not measurements.
const table=Object.freeze([
 ['Do','▲','1.0','3.2','#80FF00'],['Da','✚','1.5','4.0','#00FF00'],['Re','◖','2.0','4.1','#00FF80'],['Ri','★','2.5','5.0','#00FFFF'],['Mi','◆','3.0','5.1','#0080FF'],['Fa','◀','4.0','5.2','#0000FF'],['Fo','♠','4.5','1.0','#8000FF'],['Sol','●','5.0','1.1','#FF00FF'],['Sa','♥','5.5','2.0','#FF0080'],['La','■','6.0','2.1','#FF0000'],['Li','♣','6.5','3.0','#FF8000'],['Ti','▼','7.0','3.1','#FFFF00']
].map(([name,symbol,seven,five,color],r)=>Object.freeze({r,name,symbol,seven,five,color,legacy:C.names[r]})));
const orders=Object.freeze({seven:Object.freeze([...C.land]),five:Object.freeze([6,8,10,1,3]),neutral:Object.freeze([])}),muted='#737984';
function initial(){return {foreground:'seven',pentHome:0};}
function update(v,k,x){if(k==='foreground'&&Object.hasOwn(orders,x)||k==='pentHome'&&Number.isInteger(x)&&x>=0&&x<5)return {...v,[k]:x};throw Error('Invalid foreground control');}
function identity(p){if(!Number.isInteger(p))throw Error('Expected integer');return table[C.mod(p)];}
function ink(color){const rgb=color.slice(1).match(/../g).map(x=>parseInt(x,16)/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4);const L=.2126*rgb[0]+.7152*rgb[1]+.0722*rgb[2];return (L+.05)/.05>=1.05/(L+.05)?'#000000':'#FFFFFF';}
function cue(p,v){const d=identity(p),active=orders[v.foreground].includes(d.r),color=active?d.color:muted;return {...d,active,displayColor:color,ink:ink(color),address:v.foreground==='neutral'?'':d[v.foreground]};}
function home(s,v){return v.foreground==='five'?orders.five[v.pentHome]:C.land[s.h];}
function scale(s,v){const order=v.foreground==='five'?orders.five:orders.seven,r=home(s,v);return [...order.map(p=>r+C.mod(p-r)).sort((a,b)=>a-b),r+12];}
function inspect(s,v,p=s.p){const r=home(s,v);return {r,home:identity(r).name,cyclic:C.mod(p-r),signed:p-r};}
function events(s,v,kind){const m=p=>C.registered(p,s.a,s.b),e=P.evt,r=home(s,v);if(kind==='home')return [e(m(r),0,1.2)];if(kind==='target')return [e(m(r),0,2.6,.021),e(m(s.p),.6,.8)];if(kind==='scale')return [e(m(r),0,4,.018),...scale(s,v).map((p,i)=>e(m(p),.35+i*.37,.29)),e(m(r),3.45,.45)];if(kind==='motif'||kind==='phrase'){const ps=kind==='motif'?[4,7,4]:s.phrase,drone=kind==='motif'||s.drone;const es=ps.map((p,i)=>e(m(p),.25+i*.42,.35));if(drone&&ps.length)es.unshift(e(m(r),0,.7+ps.length*.42,.018));return es;}return null;}
return {table,orders,muted,initial,update,identity,ink,cue,home,scale,inspect,events};});
