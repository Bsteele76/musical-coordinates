(function(root,factory){const n=typeof module==='object'&&module.exports;const api=factory(n?require('../v092/curriculum-core.js'):root.MCCurriculum,n?require('../v098/identity-core.js'):root.MCIdentity,n?require('../v108/harmony-core.js'):root.MCHarmony);if(n)module.exports=api;else root.MCInterdisciplinary=api;})(globalThis,function(C,I,H){'use strict';
const mod=C.mod, name=p=>I.identity(p).name;
const controls=[
 [['Start',-12,12,4],['Signed movement',-12,12,-7]],
 [['Start',-24,24,11],['Signed movement',-24,24,4]],
 [['Alignment (semitones from C)',0,11,0],['Foreground (0=seven, 1=five)',0,1,0]],
 [['Horizontal x',-5,5,2],['Downward y',-5,5,1]],
 [['First leg',-12,12,7],['Second leg',-12,12,-5]],
 [['Alignment (semitones from C)',0,11,0],['Home index (1–7)',1,7,6]],
 [['MIDI reference note',45,81,69],['Octave change',-2,2,1]],
 [['Translation',-12,12,2],['Reflection pivot',-6,12,4]],
 [['Starting BCE year',1,20,3],['Ending CE year',1,20,2]],
 [['Alignment (semitones from C)',0,11,0],['Home index (1–7)',1,7,6]],
 [['Root index (1–7)',1,7,1],['Stacking jumps',0,6,3]],
 [['Destination inversion',0,2,2],['Destination octave offset',-1,1,0]]
];
function evaluate(id,a,b){const spec=controls[id-1];if(!spec||![a,b].every((v,i)=>Number.isInteger(v)&&v>=spec[i][1]&&v<=spec[i][2]))throw Error('Select integer values within the lesson range.');let values,lines,notes,comparison=null,kind='path',foreground='seven',alignment=0,home=0;
switch(id){
case 1:values=[a+b,b,Math.abs(b)];notes=[a,a+b];lines=[`${a} + (${b}) = ${a+b}`,`Signed displacement ${b}; distance ${Math.abs(b)} semitones.`,`Landmarks ${name(a)} → ${name(a+b)}.`];break;
case 2:{const p=a+b,r=mod(p),q=Math.floor(p/12);values=[p,q,r];notes=[a,p];kind='cycle';lines=[`${p} = 12 × ${q} + ${r}`,`Destination ${name(p)}; octave quotient ${q} relative to zero.`,`Wrapped index ${r} is not the registered coordinate ${p}.`];break;}
case 3:{alignment=a;foreground=b?'five':'seven';const s=I.orders.seven.map(p=>mod(p+a)).sort((x,y)=>x-y),f=I.orders.five.map(p=>mod(p+a)).sort((x,y)=>x-y);values=[s,f,s.filter(p=>f.includes(p)).length,new Set([...s,...f]).size];notes=[...I.orders[foreground]].sort((x,y)=>x-y);kind='cycle';lines=[`Seven absolute classes: ${s.join(', ')}.`,`Five absolute classes: ${f.join(', ')}.`,`Intersection 0; union 12. Only ${foreground} receives color.`];break;}
case 4:{const p=a+5*b;values=[p,mod(p),p+12];notes=[0,p,p+12];kind='lattice';lines=[`${a} + 5 × ${b} = ${p}`,`Relative class ${mod(p)} (${name(p)}).`,`Translation by 12 horizontally preserves class, not register.`];break;}
case 5:{const p=a+b,total=Math.abs(a)+Math.abs(b);values=[p,total,Math.abs(p)];notes=[0,a,p];lines=[`Route 0 → ${a} → ${p}.`,`Total distance ${total}; signed displacement ${p}.`,`Direct distance ${Math.abs(p)}; a journey need not follow a shortest route.`];break;}
case 6:{alignment=a;home=I.orders.seven[b-1];values=[mod(4+a),mod(7+a),3,mod(home+a),mod(7-home)];notes=[4,7];kind='cycle';lines=[`Clock collection ${C.clock(a)}; home ${name(home)}.`,`Mi and Sol map to absolute classes ${values[0]} and ${values[1]}.`,`Mi → Sol remains +3; ascending home → Sol = ${values[4]}.`];break;}
case 7:{const n=a+12*b;values=[C.hz(a),C.hz(n),2**b];notes=[a-60,n-60];lines=[`${C.hz(a).toFixed(2)} Hz → ${C.hz(n).toFixed(2)} Hz.`,`Octave change ${b}; frequency multiplier ${2**b}.`,`A4=440 Hz; 12-tone equal temperament.`];break;}
case 8:{const src=[0,4,7],t=src.map(p=>p+a),r=src.map(p=>2*b-p);values=[t,r];notes=t;comparison=r;lines=[`Original ${src.join(', ')}; translation ${t.join(', ')}.`,`Reflection about ${b}: ${r.join(', ')}.`,`Translation preserves signed differences; reflection reverses their signs.`];break;}
case 9:{const u=1-a,v=b;values=[u,v,v-u];notes=[u,v];lines=[`${a} BCE → index ${u}; ${b} CE → index ${v}.`,`Elapsed year boundaries between corresponding year starts: ${v-u}.`,`Historical BCE/CE labels have no year zero; this arithmetic indexing is a chosen bridge, not a claim that year zero existed.`];break;}
case 10:{alignment=a;home=I.orders.seven[b-1];const r=4,s=mod(r+a),degree=C.degree(r,b-1);values=[r,s,degree,mod(r-home)];notes=[home,r];kind='cycle';lines=[`Mi remains point 3 (relative class 4).`,`Absolute class ${s} (${C.pitches[s]}); derived scale degree ${degree}.`,`Ascending home → Mi = ${values[3]}. Enharmonic spellings can share pitch class in 12-EDO without identical notational meaning.`];break;}
case 11:{const root='idpyxan'[a-1],token=root+b;notes=H.pitches(token);values=[token,notes,notes.map(p=>mod(p))];lines=[`Token ${token}: ${b} jumps, ${b+1} occurrences.`,`Registered output: ${notes.join(', ')}.`,`Algorithm: move two continental steps per jump; preserve root identity.`];break;}
case 12:{const src=[0,4,7],voicings=[[5,9,12],[9,12,17],[0,5,9]],dest=voicings[a].map(p=>p+12*b),result=H.compare(src,dest,'minimum'),best=H.nearby(src,dest);values=[dest,result.total,result.stationary,best.total,best.count];notes=dest;comparison=src;lines=[`Do ${src.join(', ')} → Fa ${dest.join(', ')}.`,`Sorted-pair movement ${result.total} semitones; ${result.stationary} stationary.`,`Bounded ±1-octave search: ${best.total} semitones among ${best.count} candidates; not a global artistic optimum.`];break;}
}return {id,a,b,values,lines,notes,comparison,kind,foreground,alignment,home};}
return {controls,evaluate,name,mod,identity:I.identity,cue:I.cue,orders:I.orders,hz:C.hz,clock:C.clock};});
