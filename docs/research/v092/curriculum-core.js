(function(root,factory){const api=factory();if(typeof module==='object'&&module.exports)module.exports=api;else root.MCCurriculum=api;})(globalThis,function(){
'use strict';
const mod=(n,m=12)=>((n%m)+m)%m, names=['Do','De','Re','Ri','Mi','Fa','Fo','Sol','Sa','La','Li','Ti'], pitches=['C','C♯/D♭','D','D♯/E♭','E','F','F♯/G♭','G','G♯/A♭','A','A♯/B♭','B'], land=[0,2,4,5,7,9,11], modes=['Ionian','Dorian','Phrygian','Lydian','Mixolydian','Aeolian','Locrian'];
const clock=a=>mod(a+3)+1, relative=(x,y)=>mod(x+5*y), absolute=(r,a)=>mod(r+a), registered=(r,a,band)=>60+a+r+12*band, band=p=>Math.floor(p/12), degree=(r,h)=>land.includes(r)?mod(land.indexOf(r)-h,7)+1:null, distance=(p,q)=>q-p;
function triad(i){if(!Number.isInteger(i)||i<0||i>6)throw Error('Invalid diatonic root');return [0,2,4].map(d=>land[mod(i+d,7)]);}
function triadRegistered(i){const t=triad(i);return t.map((r,j)=>j===0?r:r<t[0]?r+12:r);}
function quality(i){const [r,t,f]=triadRegistered(i);return t-r===4&&f-r===7?'major':t-r===3&&f-r===7?'minor':t-r===3&&f-r===6?'diminished':'other';}
const roman=['I','II','III','IV','V','VI','VII'];function numeral(i,h){const q=quality(i),n=roman[mod(i-h,7)];return q==='major'?n:q==='minor'?n.toLowerCase():n.toLowerCase()+'°';}
const hz=m=>440*2**((m-69)/12);
return {mod,names,pitches,land,modes,clock,relative,absolute,registered,band,degree,distance,triad,triadRegistered,quality,numeral,hz};});
