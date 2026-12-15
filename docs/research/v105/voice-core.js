(function(root,factory){const n=typeof module==='object'&&module.exports;const api=factory(n?require('../v092/curriculum-core.js'):root.MCCurriculum,n?require('../v098/identity-core.js'):root.MCIdentity);if(n)module.exports=api;else root.MCVoice=api;})(globalThis,function(C,I){
'use strict';
const minHz=65,maxHz=1200,minRms=.008,threshold=.15;
const modes=[['free','Free singing'],['match','Match a target'],['recall','See a point, imagine and sing'],['home','Home reference then target'],['direction','Signed movement from home'],['octave','Same identity, different octave'],['melody','Reproduce a short phrase'],['modal','Practice a selected modal pattern']];
// YIN-style cumulative mean normalized difference; fixed overlap for all lags.
function detect(samples,sr){
 if(!Number.isFinite(sr)||sr<8000||!samples||samples.length<1024)return null;
 const lo=Math.max(2,Math.floor(sr/maxHz)),hi=Math.ceil(sr/minHz),n=samples.length-hi-1;
 if(n<hi||lo>=hi)return null;
 let mean=0;for(const x of samples){if(!Number.isFinite(x))return null;mean+=x;}mean/=samples.length;
 let power=0;for(const x of samples)power+=(x-mean)**2;const rms=Math.sqrt(power/samples.length);if(rms<minRms)return null;
 const d=new Float64Array(hi+1);d[0]=1;let sum=0;
 for(let t=1;t<=hi;t++){let v=0;for(let j=0;j<n;j++){const z=samples[j]-samples[j+t];v+=z*z;}sum+=v;d[t]=sum>0?v*t/sum:1;}
 let t=lo;while(t<hi&&d[t]>=threshold)t++;if(t>=hi)return null;while(t<hi&&d[t+1]<d[t])t++;
 if(t>=hi)return null;const l=d[t-1],m=d[t],r=d[t+1],den=l-2*m+r;const delta=den>0?Math.max(-.5,Math.min(.5,.5*(l-r)/den)):0;
 const hz=sr/(t+delta);if(hz<minHz||hz>maxHz)return null;
 return {hz,confidence:1-m,rms};
}
const midiFloat=hz=>69+12*Math.log2(hz/440);
function locate(hz,s){if(!(hz>0)||!Number.isFinite(hz))return null;const m=midiFloat(hz),nearest=Math.round(m),relative=nearest-C.registered(0,s.a,s.b),id=I.identity(relative);return {hz,m,nearest,relative,id,nearestCents:100*(m-nearest),band:Math.floor(relative/12),absolute:C.pitches[C.mod(nearest)]+' '+(Math.floor(nearest/12)-1),cyclic:C.mod(relative-home(s)),signed:relative-home(s)};}
function home(s){return I.orders[s.foreground][s.foreground==='five'?s.h5:s.h7];}
function targets(s){const h=home(s),p=s.target;switch(s.mode){case 'free':return [];case 'direction':return [h+s.step];case 'octave':return [p+12*s.octave];case 'melody':return I.orders[s.foreground].slice(0,4).map(x=>h+C.mod(x-h));case 'modal':return I.orders[s.foreground].map(x=>h+C.mod(x-h)).sort((a,b)=>a-b).concat(h+12);default:return [p];}}
function targetMidi(s,p){return C.registered(p,s.a,s.b);}
function assess(hz,s,p,tolerance=25){const x=locate(hz,s);if(!x||!Number.isFinite(p))return null;const error=100*(x.m-targetMidi(s,p)),classMatch=x.id.r===C.mod(p),registeredMatch=x.relative===p;return {...x,error,classMatch,registeredMatch,inTune:Math.abs(error)<=tolerance,octaveEquivalent:classMatch&&!registeredMatch};}
// Four consecutive reliable observations; not a validated vocal-stability measure.
function stable(history){if(history.length<4)return null;const a=history.slice(-4);if(a.some(v=>!v||!Number.isFinite(v.hz)||v.confidence<.85))return null;const ms=a.map(v=>midiFloat(v.hz));if((Math.max(...ms)-Math.min(...ms))*100>25)return null;return 440*2**((ms.reduce((x,y)=>x+y,0)/4-69)/12);}
return {minHz,maxHz,minRms,modes,detect,midiFloat,locate,home,targets,targetMidi,assess,stable,identity:I.identity,cue:I.cue,orders:I.orders,clock:C.clock,hz:C.hz,mod:C.mod,pitches:C.pitches,modes7:C.modes};});
