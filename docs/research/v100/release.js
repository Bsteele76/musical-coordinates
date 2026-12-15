'use strict';
// Release demonstration uses the existing mathematical core and master registry.
(()=>{
const C=globalThis.MCCurriculum,I=globalThis.MCIdentity,$=id=>document.getElementById(id),NS='http://www.w3.org/2000/svg';
const add=(svg,tag,attrs,text)=>{const e=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,String(v));if(text!==undefined)e.textContent=text;svg.append(e);return e;};
const options=(el,values)=>{for(const [v,t] of values){const o=document.createElement('option');o.value=v;o.textContent=t;el.append(o);}};
options($('alignment'),Array.from({length:12},(_,i)=>[C.mod(i-3),`${i+1} — ${C.pitches[C.mod(i-3)]}`]));$('alignment').value='0';
options($('home7'),I.orders.seven.map((p,i)=>[i,`${i+1} — ${I.identity(p).name} / ${C.modes[i]}`]));$('home7').value='5';
options($('home5'),I.orders.five.map((p,i)=>[i,`${i+1} — ${I.identity(p).name}`]));
options($('selected'),I.table.map(d=>[d.r,`${d.name} ${d.symbol}`]));$('selected').value='4';
const polar=(p,r)=>[170+r*Math.sin(p*Math.PI/6),170-r*Math.cos(p*Math.PI/6)];
function render(){const s={a:+$('alignment').value,h:+$('home7').value,b:+$('band').value,p:+$('selected').value},v={foreground:$('foreground').value,pentHome:+$('home5').value},home=I.home(s,v),stars=$('stars').checked,order=I.orders[v.foreground],planet=$('planet'),grid=$('grid');
$('home7').parentElement.hidden=v.foreground==='five';$('home5').parentElement.hidden=v.foreground!=='five'; // native hidden enforced in CSS
planet.replaceChildren();grid.replaceChildren();
add(planet,'circle',{cx:170,cy:170,r:103,fill:'#e7eff3',stroke:'#8195a1'});
// Absolute star ring uses C-based slots in the model; G# is 12 o'clock.
if(stars)for(let i=0;i<12;i++){const [x,y]=polar(C.mod(i+4),144);add(planet,'text',{x,y:y-4,'text-anchor':'middle',fill:'#835c14','font-size':14},'✦');add(planet,'text',{x,y:y+10,'text-anchor':'middle',fill:'#183b50','font-size':9},C.pitches[i]);}
const slot=r=>C.mod(r+s.a+4);
if(order.length)add(planet,'polygon',{points:order.map(r=>polar(slot(r),103).join(',')).join(' '),fill:'none',stroke:'#8195a1','stroke-width':1});
for(const d of I.table){const cue=I.cue(d.r,v),[x,y]=polar(slot(d.r),103);const g=add(planet,'g',{'data-class':d.r,'data-active':cue.active,'data-slot':slot(d.r)});add(g,'circle',{cx:x,cy:y,r:cue.active?21:17,fill:cue.displayColor,stroke:'#183b50','stroke-width':d.r===home?3:0});if(d.r===s.p)add(g,'circle',{cx:x,cy:y,r:25,fill:'none',stroke:'#183b50','stroke-dasharray':'3 2','stroke-width':2});add(g,'text',{x,y:y-2,fill:cue.ink,'font-size':10,'text-anchor':'middle','font-weight':700},d.name);add(g,'text',{x,y:y+12,fill:cue.ink,'font-size':13,'text-anchor':'middle'},d.symbol);}
add(planet,'text',{x:170,y:159,'text-anchor':'middle','font-size':24,'font-weight':700,fill:'#183b50'},`${C.clock(s.a)}:${v.foreground==='five'?'P'+(v.pentHome+1):s.h+1}`);add(planet,'text',{x:170,y:180,'text-anchor':'middle','font-size':12,fill:'#183b50'},`Home: ${I.identity(home).name}`);add(planet,'text',{x:170,y:197,'text-anchor':'middle','font-size':11,fill:'#183b50'},`${order.length} colored classes`);
for(let y=0;y<12;y++)for(let x=0;x<12;x++){const p=x+5*y,cue=I.cue(p,v),g=add(grid,'g',{'data-class':cue.r,'data-active':cue.active,'data-coordinate':p});add(g,'rect',{x:4+x*27,y:4+y*27,width:25,height:25,rx:2,fill:cue.displayColor,stroke:p===s.p?'#183b50':'none','stroke-width':2});add(g,'text',{x:16.5+x*27,y:21+y*27,fill:cue.ink,'text-anchor':'middle','font-size':14},cue.symbol);}
const d=I.cue(s.p,v),m=C.registered(s.p,s.a,s.b);$('readout').textContent=`${d.name} ${d.symbol} · chromatic coordinate ${s.p} · ${v.foreground==='neutral'?'neutral':('address '+d.address)} · home ${I.identity(home).name} · signed displacement ${s.p-home} · ascending cyclic distance ${C.mod(s.p-home)} semitones · registered relative coordinate ${s.p+12*s.b}${stars?' · absolute '+C.pitches[C.mod(m)]+' · MIDI '+m:''}.`;
$('active-list').textContent=order.length?order.map(p=>I.identity(p).name).join(' – '):'No class is emphasized. Neutral retains the diatonic home.';
}
for(const id of ['alignment','home7','home5','band','foreground','selected','stars'])$(id).addEventListener('change',render);render();
})();
