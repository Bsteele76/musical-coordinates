(function(root,factory){const n=typeof module==='object'&&module.exports;const api=factory(n?require('../v092/curriculum-core.js'):root.MCCurriculum,n?require('../v098/identity-core.js'):root.MCIdentity);if(n)module.exports=api;else root.MCMidi=api;})(globalThis,function(C,I){
'use strict';
const modes=[['free','Free performance'],['landmark','Landmark matching'],['direction','Signed movement from home'],['octave','Octave navigation'],['chord','Diatonic chord construction'],['inversion','Diatonic chord inversion'],['melody','Registered melodic reproduction'],['rotation','Collection rotation']];
const openStrings=[40,45,50,55,59,64],stringNames=['B1','B2','B3','Tenor','Alto','Soprano'];
const midiOK=n=>Number.isInteger(n)&&n>=0&&n<=127;
function tracker(){const channels=Array.from({length:16},()=>({pedal:false,notes:new Map()}));return {channels};}
function apply(t,data,time=0){if(!data||data.length!==3||!Number.isInteger(data[0])||data[0]<128||data[0]>=240||!midiOK(data[1])||!midiOK(data[2]))return null;const [status,n,v]=data,c=status&15,type=status&240,s=t.channels[c];let kind;
 if(type===144&&v>0){s.notes.set(n,{note:n,velocity:v,down:true,time});kind='on';}
 else if(type===128||type===144){const x=s.notes.get(n);if(x){if(s.pedal)x.down=false;else s.notes.delete(n);}kind='off';}
 else if(type===176&&n===64){s.pedal=v>=64;if(!s.pedal)for(const [p,x] of s.notes)if(!x.down)s.notes.delete(p);kind=s.pedal?'pedal down':'pedal up';}
 else if(type===176&&n===120){s.notes.clear();kind='all sound off';}
 else if(type===176&&n===123){for(const [p,x] of s.notes){if(s.pedal)x.down=false;else s.notes.delete(p);}kind='all notes off';}
 else if(type===176&&n===121){s.pedal=false;for(const [p,x] of s.notes)if(!x.down)s.notes.delete(p);kind='reset controllers';}
 else return null;
 return {kind,channel:c+1,n,v,time};
}
function sounding(t){return t.channels.flatMap((s,c)=>[...s.notes.values()].map(x=>({...x,channel:c+1}))).sort((a,b)=>a.note-b.note||a.channel-b.channel);}
function unique(xs){return [...new Set(xs)].sort((a,b)=>a-b);}
function home(s){return I.orders[s.foreground==='five'?'five':'seven'][s.foreground==='five'?s.h5:s.h7];}
function locate(m,s){if(!midiOK(m))throw Error('MIDI note outside 0–127');const p=m-C.registered(0,s.a,s.b),id=I.identity(p);return {m,p,id,band:Math.floor(p/12),signed:p-home(s),cyclic:C.mod(p-home(s)),absolute:C.pitches[C.mod(m)]+' '+(Math.floor(m/12)-1)};}
function midi(p,s){return C.registered(p,s.a,s.b);}
function targets(s){const p=s.target,h=home(s);switch(s.mode){case 'free':return [];case 'direction':return [[h],[h+s.step]];case 'octave':return [[p],[p+12*s.octave]];case 'chord':return [C.triadRegistered(s.root)];case 'inversion':{const a=C.triadRegistered(s.root);for(let i=0;i<s.inversion;i++)a.push(a.shift()+12);return [a];}case 'melody':case 'rotation':return (s.foreground==='five'?[6,10,13,10]:[0,4,7,4]).map(p=>[p]);default:return [[p]];}}
function grade(notes,expected,s){const actual=unique(notes),want=unique(expected.map(p=>midi(p,s))),classes=xs=>unique(xs.map(n=>C.mod(n))),eq=(a,b)=>a.length===b.length&&a.every((n,i)=>n===b[i]);return {actual,want,registered: eq(actual,want),classMatch:eq(classes(actual),classes(want)),missing:want.filter(n=>!actual.includes(n)),extra:actual.filter(n=>!want.includes(n))};}
function guitar(m){return openStrings.flatMap((n,i)=>m>=n&&m<=n+24?[{string:i,fret:m-n}]:[]);}
return {modes,tracker,apply,sounding,unique,locate,midi,home,targets,grade,guitar,openStrings,stringNames,midiOK,clock:C.clock,mod:C.mod,hz:C.hz,pitches:C.pitches,identity:I.identity,cue:I.cue,orders:I.orders};});
