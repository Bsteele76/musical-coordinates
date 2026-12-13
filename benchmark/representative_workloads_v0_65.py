"""Passage-derived, not a score parser or a human-performance benchmark.
All profiles use identical ordered registered pitch groups and timing metadata.
Separate arithmetic, cache operations, musical work, and output field counts.
Only exact declared numerical views, not full conventional notation grammars.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import csv,json

LAND=(0,2,4,5,7,9,11)
TUNING=(40,45,50,55,59,64)
VIEWS=('absolute','collection','tonic')
PROFILES=('forced','forced_signed','absolute_core','local_core','local_cached','absolute_cached','retained_conventional')
CONTRACTS=('local','external')
ORDERS=('analysis','performance','mixed')
# Stage schedules have the same multiset. The edit timing is held fixed:
# six analysis/communication stages, edit, then the same six stages.
SCHEDULES={'analysis':('melody','harmony','construction','guitar','staff','modal'),
           'performance':('guitar','staff','construction','harmony','melody','modal'),
           'mixed':('melody','guitar','harmony','staff','construction','modal')}
FIXED={'melody':'tonic','harmony':'tonic','construction':'absolute','guitar':'absolute','staff':'absolute','modal':'collection'}
# Pitch groups are ordered; singleton is a note; Bach groups are arpeggio
# pitch reductions, not simultaneous events. All lengths in declared ticks.
def mono(pitches,durations=None):
    return tuple((d,(p,)) for p,d in zip(pitches,durations or [1]*len(pitches)))

def corpus():
    pieces=[
      dict(id='ode',kind='published_reduction',anchor=60,home=0,unit='eighth-note',
           source='https://www.playezpiano.com/songs/ode-to-joy/sheet/',
           note='Beethoven Ninth finale opening phrase, C transposition; rhythm 4/4 from ABC corroboration; not orchestral score.',
           events=mono([64,64,65,67,67,65,64,62,60,60,62,64,64,62,62],[2]*12+[3,1,4])),
      dict(id='frere',kind='published_reduction',anchor=60,home=0,unit='eighth-note',
           source='https://abcnotation.com/tunePage?a=back.numachi.com%3A8000%2Fdtrad%2Fabc_dtrad.tar.gz%2Fabc_dtrad%2FFRERJACQ%2F0000',
           note='Traditional round, one voice, source ABC octave c=72; all eight bars.',
           events=mono([72,74,76,72]*2+[76,77,79]*2+[79,81,79,77,76,72]*2+[72,67,72]*2,[2]*8+[2,2,4]*2+[1,1,1,1,2,2]*2+[2,2,4]*2)),
      dict(id='bach',kind='published_reduction',anchor=60,home=0,unit='sixteenth-note per reduced group',
           source='https://melodymakers.ae/blog/bach-prelude-in-c-piano-notes',
           note='BWV 846 bars 1–4, five registered pitches per half-bar, duplicated half-bars; analyst-declared roots on ordered arpeggio reduction; register chosen C4 bass; no claim of full attack timing.',
           events=tuple((8,p) for p in [(60,64,67,72,76),(60,62,69,74,77),(59,62,67,74,77),(60,64,67,72,76)] for _ in range(2))),
      dict(id='greensleeves',kind='published_reduction',anchor=60,home=9,unit='eighth-note',
           source='https://abcnotation.com/tunePage?a=trillian.mit.edu%2F~jc%2Fmusic%2Fabc%2Fmirror%2Ffolkinfo.org%2FAll%2FGreen_Sleeves_1%2F0000',
           note='Traditional O’Neill 1907 no. 209 jig variant, bars 5–8 excluding pickup; G-sharp retained as ocean pitch; c=72.',
           events=mono([72,72,72,74,76,74,71,67,67,69,71,72,71,69,67,64,68,69,69],[2,1,1,1,1]+[1]*12+[3,2])),
      dict(id='scarborough',kind='published_reduction',anchor=65,home=2,unit='sixteenth-note',
           source='https://abcnotation.com/tunePage?a=trillian.mit.edu%2F~jc%2Fmusic%2Fabc%2Fsong%2FScarborough_Fair_1%2F0000',
           note='Traditional Cecil Sharp collected G Dorian variant, first phrase before rest; Bb from key signature, dotted pair represented at double tick resolution.',
           events=mono([67,69,67,65,67,69,70,72,70,69],[2]*6+[3,1,2,4])),
      dict(id='guitar',kind='constructed',anchor=60,home=0,unit='quarter-note',source='',note='Original open guitar voicing progression C Am F G, ordered low-to-high, includes doubling.',events=((4,(48,52,55,60,64)),(4,(45,52,57,60,64)),(4,(41,48,53,57,60,65)),(4,(43,47,50,55,59,67)))),
      dict(id='chromatic',kind='constructed',anchor=60,home=9,unit='quarter-note',source='',note='Original A minor exercise with E7, altered tones, inversion and doubling; declared C collection, not inferred.',events=((2,(57,60,64,69)),(2,(56,59,62,64)),(2,(57,60,64,69)),(2,(53,57,60,65)),(2,(54,60,63,69)),(2,(55,59,62,67)))),
      dict(id='riff',kind='constructed',anchor=60,home=7,unit='eighth-note',source='',note='Original G Mixolydian riff, low guitar register with chromatic passing tone.',events=mono([43,43,45,46,47,50,53,50,47,45,43,43]))]

    # Declared root indices: analyst labels, not inferred chord names.
    roots={'bach':(0,0,1,1,2,2,0,0),'guitar':(0,0,0,0),'chromatic':(0,3,0,0,0,0)}
    for piece in pieces:
        piece['roots']=roots.get(piece['id'],())
    return pieces

RESOURCES=('conversion_adds','origin_adds','ordinal_adds','ordinal_tests','edit_adds','cache_reads','cache_writes','peak_cached_fields','common_adds','membership_tests','candidate_tests','output_fields')
def overhead(c):return sum(c[k] for k in ('conversion_adds','origin_adds','ordinal_adds','ordinal_tests','edit_adds'))
def flatten(events):return tuple(p for _,ps in events for p in ps)
def unpack(flat,events):
    j=0;out=[]
    for d,ps in events:out.append((d,flat[j:j+len(ps)]));j+=len(ps)
    assert j==len(flat);return tuple(out)

def origin(v,a,h):return 0 if v=='absolute' else a if v=='collection' else a+h

def convert(ps,src,dst,a,h,c):
    if src==dst:return ps
    # Offset setup computed once per whole passage. a+h and/or subtraction
    # counted only when used. A direct one-add transform per pitch.
    if 'tonic' in (src,dst) and 'absolute' in (src,dst):c['origin_adds']+=1
    if src!='absolute' and dst!='absolute': delta=h if src=='tonic' else -h
    else:delta=origin(src,a,h)-origin(dst,a,h)
    c['origin_adds']+=1 # model signed origin difference incl unary negation
    c['conversion_adds']+=len(ps)
    return tuple(p+delta for p in ps)

class Engine:
    def __init__(self,events,a,h,profile,roots=()):
        self.roots=roots;self.events=events;self.a=a;self.h=h;self.profile=profile;self.c=Counter()
        self.cached=profile.endswith('_cached');self.v='absolute';self.ps=flatten(events);self.cache={}
        if self.cached:self.store(self.v,self.ps)
        if profile in ('local_core','local_cached','retained_conventional'):self.switch('collection')
    def store(self,v,ps):
        self.cache[v]=ps;self.c['cache_writes']+=1
        self.c['peak_cached_fields']=max(self.c['peak_cached_fields'],sum(map(len,self.cache.values())))
    def view(self,v):
        if v==self.v:return self.ps
        if self.cached:
            self.c['cache_reads']+=1
            if v in self.cache:return self.cache[v]
        ps=convert(self.ps,self.v,v,self.a,self.h,self.c)
        if self.cached:self.store(v,ps)
        return ps
    def switch(self,v):
        if v!=self.v:
            self.ps=self.view(v);self.v=v;self.c['resident_switches']+=1
    def edit(self,op,d):
        # Transposition changes sounding pitch and anchor; reframe changes only
        # anchor; rehome changes only home; last-note edit changes one pitch.
        affected={'transpose':('absolute',),'reframe':('collection','tonic'),'rehome':('tonic',),'octave':VIEWS}[op]
        delta=d if op in ('transpose','octave') else -d
        if self.v in affected:
            if op=='octave':self.ps=self.ps[:-1]+(self.ps[-1]+delta,);self.c['common_adds']+=1
            else:self.ps=tuple(p+delta for p in self.ps);self.c['edit_adds']+=len(self.ps)
        if op=='octave' and self.v not in affected:raise AssertionError
        if op=='transpose' or op=='reframe':self.a+=d;self.c['common_adds']+=1
        if op=='rehome':self.h+=d;self.c['common_adds']+=1
        if self.cached:
            for v in affected:self.cache.pop(v,None)
            if self.v in affected:self.store(self.v,self.ps)
    def query(self,task,contract):
        if self.profile.startswith('forced'):self.switch(FIXED[task])
        c=self.c;ps=self.ps;groups=unpack(ps,self.events);extra=None
        if task=='melody':
            heads=tuple(g[0] for _,g in groups);out=tuple(b-a for a,b in zip(heads,heads[1:]));c['common_adds']+=len(out)
        elif task=='construction':
            out=tuple(tuple(p-g[self.roots[i] if self.roots else 0] for j,p in enumerate(g) if j!=(self.roots[i] if self.roots else 0)) for i,(_,g) in enumerate(groups));c['common_adds']+=sum(map(len,out))
        elif task in ('harmony','modal'):
            # Home-relative and collection-relative views are genuinely needed
            # respectively for these particular descriptor queries.
            v='tonic' if task=='harmony' else 'collection';q=self.view(v)
            out=tuple(p%12 for p in q);c['membership_tests']+=len(q)
            if task=='modal':out=tuple((p,p in LAND) for p in out)
            elif self.roots:
                # A classroom function default only when a chord is diatonic
                # and the declared home is Ionian. Not an inference engine.
                roles=[]
                for i,(_,g) in enumerate(unpack(q,self.events)):
                    root=g[self.roots[i]]%12
                    c['membership_tests']+=len(g)+1
                    role=DEFAULT_ROLE.get(root) if self.h==0 and all(p%12 in LAND for p in g) else None
                    roles.append((root,role))
                out=(out,tuple(roles))
        elif task=='guitar':
            q=self.view('absolute');out=tuple(tuple((i,f) for i,f in enumerate(tuple(p-t for t in TUNING)) if 0<=f<=24) for p in q)
            c['candidate_tests']+=len(q)*6;c['common_adds']+=len(q)*6
        elif task=='staff':
            # Local contract asks only for rhythm and ordered group sizes.
            out=tuple((d,len(g)) for d,g in groups)
        else:raise ValueError(task)
        # The forced-inclusive interface encodes a distance message then decodes
        # to the same signed result. For requested views only encode is needed
        # by an optimized retained core, while forced still decodes for analysis.
        if task in ('melody','construction'):
            ds=out if task=='melody' else tuple(x for g in out for x in g)
            if self.profile=='forced' or contract=='external':
                encoded=tuple(x+1 if x>=0 else x-1 for x in ds);c['ordinal_adds']+=len(ds);c['ordinal_tests']+=len(ds)
                if self.profile=='forced':
                    recovered=tuple(x-1 if x>0 else x+1 for x in encoded);c['ordinal_adds']+=len(ds);c['ordinal_tests']+=len(ds);assert recovered==ds
                if contract=='external':extra=encoded
        if contract=='external' and task=='staff':extra=self.view('absolute')
        if contract=='external' and task=='harmony':extra=self.view('tonic')
        if extra is not None:c['output_fields']+=len(extra)
        return out,extra

DEFAULT_ROLE={0:'T',2:'P',4:'L',5:'P',7:'D',9:'L',11:'D'}

def oracle(events,a,h,task,contract,roots=()):
    ps=flatten(events);extra=None
    if task=='melody':out=tuple(y[1][0]-x[1][0] for x,y in zip(events,events[1:]))
    elif task=='construction':out=tuple(tuple(x-g[roots[i] if roots else 0] for j,x in enumerate(g) if j!=(roots[i] if roots else 0)) for i,(_,g) in enumerate(events))
    elif task=='harmony':
        out=tuple((p-a-h)%12 for p in ps)
        if roots:
            roles=[]
            for i,(_,g) in enumerate(events):
                root=(g[roots[i]]-a-h)%12
                role=DEFAULT_ROLE.get(root) if h==0 and set((p-a)%12 for p in g).issubset(LAND) else None
                roles.append((root,role))
            out=(out,tuple(roles))
    elif task=='modal':out=tuple(((p-a)%12,(p-a)%12 in LAND) for p in ps)
    elif task=='guitar':out=tuple(tuple((i,p-t) for i,t in enumerate(TUNING) if t<=p<=t+24) for p in ps)
    elif task=='staff':out=tuple((d,len(g)) for d,g in events)
    else:raise ValueError(task)
    if contract=='external':
        if task in ('melody','construction'):
            ds=out if task=='melody' else tuple(x for g in out for x in g);extra=tuple(x+1 if x>=0 else x-1 for x in ds)
        elif task=='staff':extra=ps
        elif task=='harmony':extra=tuple(p-a-h for p in ps)
    return out,extra

def shifted(events,d):return tuple((t,tuple(p+d for p in g)) for t,g in events)
def run(piece,shift,order,exercise,profile,contract):
    events=shifted(piece['events'],shift);a=piece['anchor']+shift;h=piece['home'];e=Engine(events,a,h,profile,piece['roots']);observations=[]
    for phase in range(2):
        for task in SCHEDULES[order]:
            got=e.query(task,contract);want=oracle(events,a,h,task,contract,piece['roots']);assert got==want,(piece['id'],task,got,want);observations.append(got)
        if phase==0 and exercise!='relay':
            if exercise=='transpose':d=2;events=shifted(events,d);a+=d
            elif exercise=='reframe':d=5;a+=d # declared frame changes; no claim of tonal modulation
            elif exercise=='rehome':d=LAND[(LAND.index(h)+1)%7]-h;h+=d
            elif exercise=='octave':d=12;t,g=events[-1];events=events[:-1]+((t,g[:-1]+(g[-1]+d,)),)
            e.edit(exercise,d)
    # Required exact final state in collection view (plus absolute for external).
    local=e.view('collection');assert local==tuple(p-a for p in flatten(events))
    if contract=='external':assert e.view('absolute')==flatten(events);e.c['output_fields']+=len(local)
    e.c['output_fields']+=len(local);assert e.a==a and e.h==h
    assert tuple(d for d,_ in e.events)==tuple(d for d,_ in events)
    return e.c,tuple(observations)

def census():
    rows=[]
    for piece,shift,order,exercise,contract in product(corpus(),(0,2,-5),ORDERS,('relay','transpose','reframe','rehome','octave'),CONTRACTS):
        for profile in PROFILES:
            c,_=run(piece,shift,order,exercise,profile,contract)
            rows.append(dict(piece=piece['id'],kind=piece['kind'],shift=shift,order=order,exercise=exercise,contract=contract,profile=profile,notes=len(flatten(piece['events'])),**{k:c[k] for k in RESOURCES},resident_switches=c['resident_switches'],overhead=overhead(c),tasks=12))
    return rows

def summarize(rows):
    groups={}
    for kind in ('published_reduction','constructed','all'):
        for contract in CONTRACTS:
            for profile in PROFILES:
                rr=[r for r in rows if (kind=='all' or r['kind']==kind) and r['contract']==contract and r['profile']==profile]
                groups[f'{kind}/{contract}/{profile}']={k:sum(r[k] for r in rr) for k in (*RESOURCES,'resident_switches','overhead','tasks') if k!='peak_cached_fields'}|{'peak_cached_fields':max(r['peak_cached_fields'] for r in rr),'sessions':len(rr)}
    return groups

def write_csv(path,rows):
    with path.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def main():
    out=Path(__file__).resolve().parents[1]/'results';out.mkdir(exist_ok=True)
    rows=census();summary=summarize(rows);write_csv(out/'representative_workflows_v0_65.csv',rows)
    (out/'representative_corpus_v0_65.json').write_text(json.dumps(corpus(),indent=2)+'\n')
    (out/'representative_workloads_v0_65.json').write_text(json.dumps(dict(sessions=len(rows),tasks=len(rows)*12,summary=summary),indent=2)+'\n')
    # Match identical per-case cost weights; best static policy chosen offline
    # (no optimization-search cost included). Compare common-core choices and
    # forced baselines separately; never claim a universal optimum.
    weights={'arithmetic':(1,1,1,1,1,0,0,0),'equal_runtime':(1,1,1,1,1,1,1,0),'storage_sensitive':(1,1,1,1,1,1,1,4),'predicate_expensive':(1,1,1,4,1,1,1,0)}
    keys=RESOURCES[:8];sensitivity=[]
    for kind,contract,(name,w) in product(('published_reduction','constructed','all'),CONTRACTS,weights.items()):
        for p in PROFILES:
            s=summary[f'{kind}/{contract}/{p}'];cost=sum(s[k]*v for k,v in zip(keys,w));sensitivity.append(dict(kind=kind,contract=contract,weight=name,profile=p,score=cost))
    write_csv(out/'representative_sensitivity_v0_65.csv',sensitivity)
    print('sessions',len(rows),'tasks',len(rows)*12)
    for k,v in summary.items():
        if k.startswith('all/'):print(k,v['overhead'],v['cache_reads'],v['cache_writes'],v['peak_cached_fields'])
if __name__=='__main__':main()
