"""Stateful numerical interface audit; not a complete notation or human model.
Actual codecs from v0.57; seed musical objects from v0.58. All profiles retain
ordered registered voices. Oracle validation is outside the charged execution.
"""
from collections import Counter,defaultdict
from dataclasses import dataclass
from itertools import product
from pathlib import Path
import csv,json
import remedy_knowledge_v0_57 as k
import cumulative_reconciliation_v0_58 as old

LOCAL=('collection','signed')
AS=('absolute','signed'); AI=('absolute','inclusive')
TS=('tonic','signed'); TI=('tonic','inclusive'); CI=('collection','inclusive')
# Models of numerical conventions, not mandatory choices in actual disciplines.
# Menus grant shared signed templates / alternate numbering. A native common
# core is separately granted to both architectures, not forbidden by tradition.
TASKS=('staff','chords','roman','nashville','solfege','fretboard','figures','modal_map')
FIXED=dict(zip(TASKS,(AS,AI,TI,LOCAL,TS,AS,CI,LOCAL)))
MENUS=dict(zip(TASKS,((AS,),(AI,AS),(TI,TS),(LOCAL,TS),(TS,LOCAL),(AS,),(CI,LOCAL),(LOCAL,))))
ORDERS={'blocked':tuple(t for t in TASKS for _ in range(2)),
        'interleaved':TASKS*2,
        'reverse':tuple(reversed(TASKS))*2,
        'harmony_only':('roman',)*16}
PROFILES=('forced','cached','component_cached','optimized_menu','native','native_component_cached','retained_conventional')
CONTRACTS=('local','required_views')
# Domain labels specify a common operation at the task, independent of display.
# Changes preserve the root-relative representation and update a single object.
OPS={'staff':'relay','chords':'alter','roman':'rehome','nashville':'transpose',
     'solfege':'move_root','fretboard':'relay','figures':'alter','modal_map':'rehome'}

@dataclass(frozen=True)
class State:
    a:int; h:int; p:int; ds:tuple
@dataclass(frozen=True)
class Encoded:
    a:int; h:int; p:int; ds:tuple; code:tuple

def encode(s,code,c):
    v,b=code
    return Encoded(s.a,s.h,k.encode_point(s.p,s.a,s.h,v,c),tuple(k.encode_distance(d,b,c) for d in s.ds),code)
def decode(e,c):
    v,b=e.code
    return State(e.a,e.h,k.decode_point(e.p,e.a,e.h,v,c),tuple(k.decode_distance(d,b,c) for d in e.ds))

def convert(e,target,c):
    """Do not decode unchanged fields. Direct conversion only on changed axes."""
    if target==e.code:return e
    v,b=e.code; w,z=target
    if v!=w:
        c['point_code_changes']+=1
        p=k.encode_point(k.decode_point(e.p,e.a,e.h,v,c),e.a,e.h,w,c)
    else:p=e.p
    if b!=z:
        c['distance_code_changes']+=1
        ds=tuple(k.encode_distance(k.decode_distance(d,b,c),z,c) for d in e.ds)
    else:ds=e.ds
    return Encoded(e.a,e.h,p,ds,target)

def oracle_step(s,op):
    if op=='relay':return s
    if op=='alter':return State(s.a,s.h,s.p,s.ds[:-1]+(s.ds[-1]+1,))
    if op=='rehome':return State(s.a,k.LAND[(k.LAND.index(s.h)+1)%7],s.p,s.ds)
    if op=='transpose':return State(s.a+1,s.h,s.p,s.ds)
    if op=='move_root':return State(s.a,s.h,s.p+2,s.ds)
    raise ValueError(op)

def step(e,op,c):
    """Operate directly on resident codes where possible; no reset to core."""
    v,b=e.code;a,h,p,ds=e.a,e.h,e.p,e.ds
    if op=='relay':return e
    c['common_edit_operations']+=1
    if op=='alter':
        d=k.decode_distance(ds[-1],b,c)+1
        ds=ds[:-1]+(k.encode_distance(d,b,c),)
    elif op=='rehome':
        new=k.LAND[(k.LAND.index(h)+1)%7]
        if v=='tonic':p+=h-new;c['home_additions']+=2
        h=new
    elif op=='transpose':
        a+=1
        if v=='absolute':p+=1;c['frame_additions']+=1
    elif op=='move_root':p+=2
    else:raise ValueError(op)
    return Encoded(a,h,p,ds,e.code)

PRIMITIVES=('frame_additions','home_additions','ordinal_additions','ordinal_predicates')
def arithmetic(c):return sum(c[x] for x in PRIMITIVES)
def charge(total,part,category):
    for p in PRIMITIVES:total[category+'_'+p]+=part[p]
    total[category+'_arithmetic']+=arithmetic(part)
    total['point_code_changes']+=part['point_code_changes']
    total['distance_code_changes']+=part['distance_code_changes']
    total['common_edit_operations']+=part['common_edit_operations']

def schedule_cost(s,order,edits,path,contract):
    return run(s,order,edits,'forced',contract,path)['arithmetic_total']

def optimal_path(s,order,edits,contract):
    """DP minimizing arithmetic only, including required view renders and exit.
    Code/state at each layer determines all future costs; state semantics are
    path-independent. Search visits counted separately, not charged at runtime.
    No cache in this policy; cache competitor is separate.
    """
    costs={LOCAL:(0,())}; cur=s; explored=0
    for task in order:
        op=OPS[task] if edits else 'relay'; nxt={}
        for src,(prior,path) in costs.items():
            start=encode(cur,src,Counter()) # oracle initialization for candidate search
            for dst in MENUS[task]:
                c=Counter(); e=step(convert(start,dst,c),op,c)
                if contract=='required_views':convert(e,FIXED[task],c)
                score=prior+arithmetic(c);explored+=1
                cand=(score,path+(dst,))
                if dst not in nxt or cand<nxt[dst]:nxt[dst]=cand
        costs=nxt;cur=oracle_step(cur,op)
    final=[]
    for src,(score,path) in costs.items():
        c=Counter();convert(encode(cur,src,Counter()),LOCAL,c);explored+=1
        final.append((score+arithmetic(c),path))
    score,path=min(final)
    return path,score,explored

def run(s,order,edits,profile,contract,path=None):
    c=Counter(); e=encode(s,LOCAL,Counter()); oracle=s
    cache={LOCAL:e}; component=profile in ('component_cached','native_component_cached')
    pc={LOCAL[0]:e.p}; dc={LOCAL[1]:e.ds}
    c['peak_cached_fields']=1+len(s.ds) if profile=='cached' or component else 0
    def peak():
        c['peak_cached_fields']=max(c['peak_cached_fields'],len(pc)+sum(len(x) for x in dc.values()))
    c['tasks']=len(order)
    def transition(target,category,retain=True):
        nonlocal e
        if target==e.code:return e
        part=Counter()
        if retain:c['resident_switches']+=1
        else:c['requested_view_changes']+=1
        if profile=='cached':
            c['cache_lookups']+=1
            if target in cache:
                result=cache[target];c['cache_hits']+=1
            else:
                result=convert(e,target,part);cache[target]=result;c['cache_writes']+=1
                c['peak_cached_fields']=max(c['peak_cached_fields'],len(cache)*(1+len(s.ds)))
        elif component:
            v,b=e.code;w,z=target;p=e.p;ds=e.ds
            if v!=w:
                c['cache_lookups']+=1
                if w in pc:p=pc[w];c['cache_hits']+=1
                else:
                    p=k.encode_point(k.decode_point(p,e.a,e.h,v,part),e.a,e.h,w,part);pc[w]=p;c['cache_writes']+=1;part['point_code_changes']+=1
            if b!=z:
                c['cache_lookups']+=1
                if z in dc:ds=dc[z];c['cache_hits']+=1
                else:
                    ds=tuple(k.encode_distance(k.decode_distance(d,b,part),z,part) for d in ds);dc[z]=ds;c['cache_writes']+=1;part['distance_code_changes']+=1
            peak();result=Encoded(e.a,e.h,p,ds,target)
        else:result=convert(e,target,part)
        charge(c,part,category)
        if retain:e=result
        return result
    for i,task in enumerate(order):
        target=path[i] if path is not None else LOCAL if profile in ('native','native_component_cached','retained_conventional') else FIXED[task]
        transition(target,'entry' if i==0 else 'between')
        op=OPS[task] if edits else 'relay'; part=Counter();e=step(e,op,part);charge(c,part,'within')
        oracle=oracle_step(oracle,op)
        if profile=='cached' and op!='relay':
            c['cache_invalidated_entries']+=len(cache);cache={e.code:e};c['cache_writes']+=1
        if component and op!='relay':
            if op=='alter':
                c['cache_invalidated_entries']+=len(dc);dc.clear();dc[e.code[1]]=e.ds;c['cache_writes']+=1
            elif op=='move_root':
                c['cache_invalidated_entries']+=len(pc);pc.clear();pc[e.code[0]]=e.p;c['cache_writes']+=1
            elif op in ('rehome','transpose'):
                affected='tonic' if op=='rehome' else 'absolute'
                if affected in pc:del pc[affected];c['cache_invalidated_entries']+=1
                if e.code[0]==affected:pc[affected]=e.p;c['cache_writes']+=1
            peak()
        assert decode(e,Counter())==oracle
        if contract=='required_views':
            output=transition(FIXED[task],'output',False)
            assert output==encode(oracle,FIXED[task],Counter());c['required_outputs']+=1
    transition(LOCAL,'exit')
    assert decode(e,Counter())==oracle
    c['arithmetic_total']=sum(c[x+'_arithmetic'] for x in ('entry','between','within','output','exit'))
    c['sessions']=1
    return c

def seeds():
    # Same registered objects as v0.58; select three roots / two modes / four
    # anchors, and four distinct shape families including negative/doubled offsets.
    for a,h,r,events in old.sessions():
        if a not in (0,3,6,9) or h not in (0,5) or r not in (0,1,9):continue
        for j in (0,2,4,5):
            _,p,ds=events[j];yield State(a,old.g.P[h],p,ds)

def census():
    rows=[]; sums=defaultdict(Counter)
    for s,(order_name,order),edits,contract in product(list(seeds()),ORDERS.items(),(False,True),CONTRACTS):
        path,score,search=optimal_path(s,order,edits,contract)
        for profile in PROFILES:
            c=run(s,order,edits,profile,contract,path if profile=='optimized_menu' else None)
            if profile=='optimized_menu':
                assert c['arithmetic_total']==score;c['offline_candidate_edges']=search
            # cache peak is reported as per-session peak, summed separately below
            row=dict(anchor=s.a,home=s.h,root=s.p,offsets=';'.join(map(str,s.ds)),order=order_name,edits=edits,contract=contract,profile=profile,**c)
            rows.append(row)
            key=(order_name,edits,contract,profile);sums[key].update(c)
    totals=[dict(order=o,edits=e,contract=c,profile=p,**v) for (o,e,c,p),v in sums.items()]
    return rows,totals

def integration_inventory():
    # Distinct directed numerical convention edges (not independent algorithms).
    # A shared hub needs two adapters per nonnative convention at most;
    # axis factoring can share the same six primitive encoder/decoder rules.
    codes=set(FIXED.values());return dict(task_families=len(TASKS),distinct_codes=len(codes),
        ordered_pair_routes=len(codes)*(len(codes)-1),hub_routes=2*len(codes-{LOCAL}),
        factored_nonidentity_codec_rules=6,local_only_native_adapter_rules=0,
        menu_intersection=sorted(set.intersection(*(set(x) for x in MENUS.values()))))

def write_csv(path,rows):
    fields=list(dict.fromkeys(k for r in rows for k in r))
    with path.open('w',newline='') as out:
        w=csv.DictWriter(out,fieldnames=fields);w.writeheader();w.writerows(rows)
def main():
    rows,totals=census();out=Path(__file__).resolve().parents[1]/'results';out.mkdir(exist_ok=True)
    write_csv(out/'workflow_sessions_v0_60.csv',rows);write_csv(out/'workflow_totals_v0_60.csv',totals)
    summary=dict(seeds=len(list(seeds())),workflow_executions=len(rows),tasks=sum(r['tasks'] for r in rows),inventory=integration_inventory(),totals=totals)
    (out/'workflow_integration_v0_60.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k!='totals'},indent=2))
if __name__=='__main__':main()
