(function(root,factory){const n=typeof module==='object'&&module.exports;const api=factory(n?require('../v092/curriculum-core.js'):root.MCCurriculum,n?require('../v098/identity-core.js'):root.MCIdentity);if(n)module.exports=api;else root.MCEar=api;})(globalThis,function(C,I){
'use strict';
const stages=[
['direction','Hear direction','01, 03','Hear two pitches. Choose the signed movement, not the circular destination. Echo both at a comfortable octave.'],
['landmark','Locate a landmark','02, 06','Hear the named home, then the target. Identify its permanent identity in this collection.'],
['distance','Measure from home','03, 10, 11','Hear the home and target. Choose the ascending cyclic semitone distance (0–11). The target may sound below home.'],
['modal7','Seven diatonic perspectives','06, 11','Listen to a complete scale and sustained reference. Identify its home/pattern. All seven are taught directly.'],
['modal5','Five pentatonic perspectives','06, 11','Listen to the five-note pattern and reference. Identify the permanent pentatonic home.'],
['rotation','Hear transposition','09, 10, 14','Hear two phrases. Decide whether the second retains every signed step, not whether it uses the same absolute pitches.'],
['path','Registered melodic paths','04, 05, 14','Hear three notes beginning at Do. Identify the exact registered path in semitones relative to the first note.'],
['harmony','Hear diatonic structures','13','Hear a named home, then a root-position diatonic triad arpeggiated and sounded together. Identify its permanent root.']
].map(([id,title,modules,description])=>({id,title,modules,description}));
const mod=x=>C.mod(x),name=p=>I.identity(p).name,orders=I.orders;
function pick(a,rng){return a[Math.floor(rng()*a.length)];}
function shuffle(a,rng){a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(rng()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function block(f,rng=Math.random){return shuffle(orders[f].map((_,i)=>i),rng);}
function pattern(f,h){const order=orders[f],r=order[h];return order.map(p=>mod(p-r)).sort((a,b)=>a-b).concat(12);}
function modeLabel(f,h){return f==='seven'?`${h+1} · ${C.modes[h]} / ${name(orders[f][h])}`:`${h+1} · ${name(orders[f][h])}`;}
const midi=(p,s)=>C.registered(p,s.a,s.b),evt=(m,start,duration,gain=.035)=>({m,start,duration,gain});
function seq(notes,start=.35,beat=.48){return notes.map((m,i)=>evt(m,start+i*beat,beat*.79));}
function reference(home,notes,drone=true){const end=.85+notes.length*.48;return [evt(home,0,drone?end:.38,drone?.017:.035),...seq(notes,.60)];}
function scaleEvents(f,h,s,comparison='fixed'){const r=orders[f][h],base=comparison==='parallel'?midi(0,s):midi(r,s);return reference(base,pattern(f,h).map(p=>base+p),s.drone);}
function create(id,s,rng=Math.random,forcedHome){const f=s.foreground==='five'?'five':'seven',ord=orders[f],homeIndex=f==='five'?s.pentHome:s.h,r=ord[homeIndex],base=midi(0,s),hm=midi(r,s);let answer,options,events,why,context,scoreF=f,scoreHome=homeIndex,mapHome=r,visualF=f;
const choices=(values,label=String)=>values.map(v=>({value:String(v),label:label(v)}));
if(id==='direction'){const d=pick([-12,-7,-5,-2,-1,0,1,2,5,7,12],rng);answer=String(d);options=choices([-12,-7,-5,-2,-1,0,1,2,5,7,12],v=>v>0?'+'+v:String(v));events=seq([hm,hm+d]);why=`Registered displacement: ${d} semitones.`;context='First note is the selected home. No drone for this exercise.';}
else if(id==='landmark'||id==='distance'){const p=pick(s.all?Array.from({length:12},(_,i)=>i):ord,rng);answer=String(id==='landmark'?p:mod(p-r));options=id==='landmark'?choices(s.all?Array.from({length:12},(_,i)=>i):ord,v=>name(v)):choices(Array.from({length:12},(_,i)=>i));events=reference(hm,[midi(p,s)],s.drone);why=`${name(p)} is permanent; from ${name(r)} its ascending cyclic distance is ${mod(p-r)} and its base-band signed displacement is ${p-r} semitones.`;context=`Known home: ${name(r)}. ${s.all?'All 12 targets':'Foreground targets only'}.`;}
else if(id==='modal7'||id==='modal5'){scoreF=visualF=id==='modal7'?'seven':'five';const o=orders[scoreF],h=forcedHome===undefined?pick(o.map((_,i)=>i),rng):forcedHome;scoreHome=h;mapHome=null;answer=String(h);options=choices(o.map((_,i)=>i),v=>modeLabel(scoreF,v));events=scaleEvents(scoreF,h,s,s.comparison);why=`${modeLabel(scoreF,h)}. Ascending pattern: ${pattern(scoreF,h).join(', ')} semitones. ${s.comparison==='parallel'?'The reference pitch was fixed; collection alignment was adjusted.':'Collection held fixed; home changed.'}`;context=s.comparison==='parallel'?'Same reference pitch: collection rotates to support each possible pattern. Home identity withheld.':'Same collection: home changes. Home identity withheld.';}
else if(id==='rotation'){const p=[0,pick([2,4,5,7],rng),pick([4,7,9,11],rng),0],delta=pick([-5,-3,2,5],rng),same=rng()<.5,q=p.map(n=>n+delta);if(!same)q[2]+=pick([-2,-1,1,2],rng);answer=same?'same':'changed';options=choices(['same','changed'],v=>v==='same'?'Same signed path, transposed':'A signed step changed');events=[...seq(p.map(n=>base+n),.2),...seq(q.map(n=>base+n),2.65)];why=`First path: ${p.join(', ')}; second relative to its start: ${q.map(n=>n-q[0]).join(', ')}. ${same?'All signed steps match.':'At least one step differs.'}`;context='Two phrases, no drone. Compare paths rather than absolute pitches.';}
else if(id==='path'){const paths=[[0,4,7],[0,4,-5],[0,-8,-5],[0,7,4],[0,12,4],[0,-12,4],[0,5,12],[0,-7,0]];const p=pick(paths,rng);answer=p.join(',');options=choices(paths.map(x=>x.join(',')),v=>v.split(',').join(' → '));events=seq(p.map(n=>base+n));why=`Registered coordinates relative to start: ${p.join(', ')}. Permanent identities: ${p.map(name).join('–')}.`;context='First pitch is Do. Octave and direction matter.';}
else if(id==='harmony'){scoreF=visualF='seven';scoreHome=s.h;mapHome=orders.seven[s.h];const root=pick(orders.seven.map((_,i)=>i),rng),p=C.triadRegistered(root);answer=String(root);options=choices(orders.seven.map((_,i)=>i),v=>name(orders.seven[v]));events=[...reference(midi(mapHome,s),p.map(n=>midi(n,s)),s.drone),...p.map(n=>evt(midi(n,s),2.55,.85,.022))];why=`Root ${name(p[0])}: ${p.map(name).join('–')}; root distances ${p.map(n=>n-p[0]).join(', ')}. Root and modal home are independent.`;context=`Diatonic exercise. Known home ${name(mapHome)}. Listen to root-position arpeggio then chord.`;}
else throw Error('Unknown stage');
return {id,answer,options,events,why,context,scoreF,scoreHome,mapHome,visualF};}
function grade(q,value){if(!q.options.some(o=>o.value===value))throw Error('Invalid answer');return value===q.answer;}
function record(scores,q,assistance,correct){const key=[q.id,q.scoreF,q.scoreHome,assistance].join('|'),old=scores[key]||{n:0,correct:0};return {...scores,[key]:{n:old.n+1,correct:old.correct+Number(correct)}};}
return {stages,orders,name,block,pattern,modeLabel,midi,scaleEvents,create,grade,record,identity:I.identity,cue:I.cue,clock:C.clock,hz:C.hz};});
