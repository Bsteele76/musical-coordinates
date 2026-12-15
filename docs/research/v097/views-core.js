(function(root,factory){const node=typeof module==='object'&&module.exports;const api=factory(node?require('../v092/curriculum-core.js'):root.MCCurriculum,node?require('../v095/workspace-core.js'):root.MCWorkspace,node?require('../v096/journey-core.js'):root.MCJourney);if(node)module.exports=api;else root.MCViews=api;})(globalThis,function(C,W,J){
'use strict';
const views=Object.freeze([
 ['house','House','An analogy for familiar knowledge, not a pitch-coordinate system.'],
 ['planet','Planet and stars','An analogy for two independent frames. Rotate the relative frame against fixed absolute stars; changing home alone does not rotate it.'],
 ['line','Registered line','An exact signed chromatic coordinate window. Each gap is one semitone; octave-equivalent identities repeat.'],
 ['equator','Chromatic equator','An exact cyclic projection. Clockwise +1, counterclockwise −1; the circle alone does not encode octave or distance traveled.'],
 ['fourths','Fourth/fifth cycle','The same twelve classes in +5 order. Clockwise +5, counterclockwise −5 (equivalent to +7 modulo 12).'],
 ['lattice','Mathematical lattice','The actual weighted coordinate map: p = x + 5y. Different cells may share a pitch class or registered pitch.'],
 ['instrument','Instrument','Physical realization: exact registered pitches map to keys or string/fret positions; an instrument is not the foundation of the geography.']
].map(([id,title,description])=>Object.freeze({id,title,description})));
function ring(step){if(![1,5].includes(step))throw Error('Unknown axis');return Array.from({length:12},(_,i)=>J.identity(step*i));}
function planet(s){return {stars:Array.from({length:12},(_,i)=>({absolute:i,clock:C.clock(i),name:C.pitches[i]})),points:ring(1).map(d=>({...d,absolute:C.absolute(d.r,s.a),clock:C.clock(C.absolute(d.r,s.a)),home:d.r===C.land[s.h],selected:d.r===C.mod(s.p)}))};}
function chooseClass(s,r){if(!Number.isInteger(r)||r<0||r>11)throw Error('Expected pitch class');const p=12*Math.floor(s.p/12)+r;if(p< -120||p>120)throw Error('Outside workspace bounds; choose another register');return W.update(s,'p',p);}
function line(s){const base=12*Math.floor(s.p/12);return Array.from({length:13},(_,i)=>base+i).map(p=>({...J.identity(p),p,registered:p+12*s.b,selected:p===s.p}));}
function move(s,n){if(![-12,-5,-1,1,5,12].includes(n))throw Error('Unknown move');return W.update(s,'p',s.p+n);}
return {views,ring,planet,chooseClass,line,move};});
