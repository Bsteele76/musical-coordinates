"""Matched executable command interfaces over one generic music engine.
Numeric ordinal/tonic interface is a proxy, not a complete notation grammar.
No timing, human learning, development hours or LLM accuracy claims.
"""
from dataclasses import dataclass, replace
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from fractions import Fraction as F
import ast, csv, json

@dataclass(frozen=True)
class Context:
    period: int
    land: tuple
    tuning: tuple
    anchor: int
    home: int
    root: int

@dataclass(frozen=True)
class Command:
    op: str
    args: tuple

@dataclass(frozen=True)
class Feature:
    name: str
    period: int
    land: tuple
    tuning: tuple
    homes: tuple
    offsets: tuple
    alterations: tuple

DIATONIC=(0,2,4,5,7,9,11)
STANDARD=(40,45,50,55,59,64)
FEATURES=(
    Feature('base_12edo_two_homes',12,DIATONIC,STANDARD,(0,5),(0,2,4),(0,0,0)),
    Feature('all_seven_homes',12,DIATONIC,STANDARD,tuple(range(7)),(0,2,4),(0,0,0)),
    Feature('pentatonic',12,(0,2,4,7,9),STANDARD,tuple(range(5)),(0,2,4),(0,0,0)),
    Feature('whole_tone',12,(0,2,4,6,8,10),STANDARD,tuple(range(6)),(0,2,4),(0,0,0)),
    Feature('31edo_diatonic',31,(0,5,10,13,18,23,28),(103,116,129,142,152,165),tuple(range(7)),(0,2,4),(0,0,0)),
    Feature('chromatic_grid',12,tuple(range(12)),STANDARD,tuple(range(12)),(0,4,7),(0,0,0)),
    Feature('extended_altered',12,DIATONIC,STANDARD,tuple(range(7)),(0,-2,-4,-6,2),(0,1,0,-1,0)),
    Feature('drop_d',12,DIATONIC,(38,45,50,55,59,64),tuple(range(7)),(0,2,4),(0,0,0)),
)
PROFILES=('native','ordinal_shared','conventional_direct')
CONTRACTS=('local','external')
OPS=('melody','construct','transpose','rehome','register','fret','membership')
# Each op is a typed command. These indices designate actual point or distance fields.
ROOT_FIELDS={'melody':(0,1),'construct':(0,),'fret':(0,)}
DISTANCE_FIELDS={'construct':(1,)}

def registered(ctx,k):
    q,r=divmod(k,len(ctx.land))
    return ctx.anchor+q*ctx.period+ctx.land[r]

def make_stack(ctx,root,offsets,alterations):
    if len(offsets)!=len(alterations):raise ValueError('length mismatch')
    return tuple(registered(ctx,root+d)+a for d,a in zip(offsets,alterations))

def fret_positions(ctx,pitch):
    return tuple((s,pitch-open_pitch) for s,open_pitch in enumerate(ctx.tuning) if 0<=pitch-open_pitch<=2*ctx.period)

def core(ctx,cmd):
    op,x=cmd.op,cmd.args
    if op=='melody':
        return ctx,(x[1]-x[0],registered(ctx,x[1])-registered(ctx,x[0]))
    if op=='construct':
        return ctx,make_stack(ctx,*x)
    if op=='transpose':
        new=replace(ctx,anchor=ctx.anchor+x[0]);return new,registered(new,new.root)
    if op=='rehome':
        if not 0<=x[0]<len(ctx.land):raise ValueError('home')
        new=replace(ctx,home=x[0]);return new,registered(new,new.root)
    if op=='register':
        new=replace(ctx,root=ctx.root+x[0]*len(ctx.land));return new,registered(new,new.root)
    if op=='fret':return ctx,fret_positions(ctx,registered(ctx,x[0])+x[1])
    if op=='membership':
        r=(x[0]-ctx.anchor)%ctx.period
        return ctx,(ctx.land.index(r) if r in ctx.land else None)
    raise ValueError(op)

def to_ordinal(d,c):
    c['ordinal_arithmetic']+=1;c['sign_predicates']+=1
    return d+1 if d>=0 else d-1

def from_ordinal(o,c):
    if o in (0,-1):raise ValueError('noncanonical signed inclusive distance')
    c['ordinal_arithmetic']+=1;c['sign_predicates']+=1
    return o-1 if o>0 else o+1

def encode_request(ctx,cmd):
    """Fixture generation only: supplied request in signed-inclusive/tonic-relative proxy."""
    x=list(cmd.args);c=Counter()
    for i in ROOT_FIELDS.get(cmd.op,()):x[i]=to_ordinal(x[i]-ctx.home,c)
    for i in DISTANCE_FIELDS.get(cmd.op,()):x[i]=tuple(to_ordinal(d,c) for d in x[i])
    if cmd.op=='rehome':x[0]=to_ordinal(x[0],c)
    return Command(cmd.op,tuple(x))

def decode_request(ctx,cmd,c,distance_fields=None):
    x=list(cmd.args)
    for i in ROOT_FIELDS.get(cmd.op,()):
        x[i]=from_ordinal(x[i],c)+ctx.home;c['frame_arithmetic']+=1
    for i in (DISTANCE_FIELDS if distance_fields is None else distance_fields).get(cmd.op,()):x[i]=tuple(from_ordinal(d,c) for d in x[i])
    if cmd.op=='rehome':x[0]=from_ordinal(x[0],c)
    return Command(cmd.op,tuple(x))

def render_external(ctx,op,payload,c):
    """Same additional ordinal view required of all profiles in external contract."""
    c['frame_arithmetic']+=1
    return (to_ordinal(ctx.root-ctx.home,c),to_ordinal(ctx.home,c),to_ordinal(payload[0],c) if op=='melody' else None)

def native_local(ctx,cmd,c):return core(ctx,cmd)
def ordinal_local(ctx,cmd,c):return core(ctx,decode_request(ctx,cmd,c))
def conventional_local(ctx,cmd,c):return core(ctx,cmd)

def native_external(ctx,cmd,c):
    new,payload=native_local(ctx,cmd,c);return new,payload,render_external(new,cmd.op,payload,c)
def ordinal_external(ctx,cmd,c):
    new,payload=ordinal_local(ctx,cmd,c);return new,payload,render_external(new,cmd.op,payload,c)
def conventional_external(ctx,cmd,c):
    new,payload=conventional_local(ctx,cmd,c);return new,payload,render_external(new,cmd.op,payload,c)

ENTRIES={('native','local'):native_local,('native','external'):native_external,
         ('ordinal_shared','local'):ordinal_local,('ordinal_shared','external'):ordinal_external,
         ('conventional_direct','local'):conventional_local,('conventional_direct','external'):conventional_external}

# Independent reference: walk each adjacent interval rather than use quotient/remainder.
def walk_pitch(ctx,k):
    p=ctx.anchor;n=len(ctx.land)
    gaps=tuple(b-a for a,b in zip(ctx.land,ctx.land[1:]+(ctx.period,)))
    if k>=0:
        for i in range(k):p+=gaps[i%n]
    else:
        for i in range(-1,k-1,-1):p-=gaps[i%n]
    return p

def oracle(ctx,cmd):
    op,x=cmd.op,cmd.args
    if op=='melody':return ctx,(x[1]-x[0],walk_pitch(ctx,x[1])-walk_pitch(ctx,x[0]))
    if op=='construct':return ctx,tuple(walk_pitch(ctx,x[0]+d)+a for d,a in zip(x[1],x[2]))
    if op=='transpose':return replace(ctx,anchor=ctx.anchor+x[0]),walk_pitch(ctx,ctx.root)+x[0]
    if op=='rehome':return replace(ctx,home=x[0]),walk_pitch(ctx,ctx.root)
    if op=='register':return replace(ctx,root=ctx.root+x[0]*len(ctx.land)),walk_pitch(ctx,ctx.root)+x[0]*ctx.period
    if op=='fret':return ctx,tuple((s,f) for s,p in enumerate(ctx.tuning) for f in range(2*ctx.period+1) if p+f==walk_pitch(ctx,x[0])+x[1])
    if op=='membership':return ctx,next((i for i,p in enumerate(ctx.land) if (x[0]-ctx.anchor-p)%ctx.period==0),None)
    raise ValueError(op)

def oracle_external(ctx,op,payload):
    def inc(d):return (abs(d)+1)*(1 if d>=0 else -1)
    return (inc(ctx.root-ctx.home),inc(ctx.home),inc(payload[0]) if op=='melody' else None)

def cases():
    for f in FEATURES:
        n=len(f.land)
        for home,root,anchor,variant in product(f.homes,range(-n,2*n),(4*f.period,5*f.period),(-1,1)):
            yield f,Context(f.period,f.land,f.tuning,anchor,home,root),variant

def commands(f,ctx,v):
    n=len(ctx.land)
    # A single coherent sequence: edits affect later requests.
    return (Command('melody',(ctx.root,ctx.root+v*(n+2))),
            Command('construct',(ctx.root,f.offsets,f.alterations)),
            Command('transpose',(v*3,)),Command('rehome',(f.homes[(f.homes.index(ctx.home)+v)%len(f.homes)],)),
            Command('register',(v,)),Command('fret',(ctx.root+v*n,v)),
            Command('membership',(ctx.anchor+v*3+f.land[ctx.root%n]+v,)))

def workflow_rows():
    for f,start,v in cases():
        seq=commands(f,start,v)
        for contract in CONTRACTS:
            states=[];ctx=start
            for cmd in seq:
                new,payload=oracle(ctx,cmd)
                want=(new,payload) if contract=='local' else (new,payload,oracle_external(new,cmd.op,payload))
                states.append((ctx,cmd,want));ctx=new
            for profile in PROFILES:
                cur=start;c=Counter()
                for before,cmd,want in states:
                    assert cur==before
                    supplied=encode_request(before,cmd) if profile=='ordinal_shared' else cmd
                    out=ENTRIES[profile,contract](cur,supplied,c)
                    assert out==want,(f.name,profile,contract,cmd,out,want)
                    cur=out[0]
                yield dict(feature=f.name,home=start.home,root=start.root,anchor=start.anchor,variant=v,contract=contract,profile=profile,stages=len(seq),exact=True,**{k:c[k] for k in ('ordinal_arithmetic','sign_predicates','frame_arithmetic')})

def chain_core(ctx,root,steps):
    """New operation: successive signed collection steps, retaining all points."""
    points=[root]
    for d in steps:points.append(points[-1]+d)
    return tuple(registered(ctx,k) for k in points)

def typed_decode_distances(values,c):
    """Generic decoder for a list declared to contain inclusive distance tokens."""
    return tuple(from_ordinal(d,c) for d in values)

def extension_rows():
    """New operation probe. Root is a retained canonical state field, not a new input.
    Named adapter gets a single new map entry; typed adapter reuses its distance-list
    decoder with a supplied field type. Both still perform exactly the same conversion.
    Native direct command requires no representation-specific map entry.
    """
    for f,ctx,v in cases():
        steps=(v*2,0,-v, v*len(ctx.land))
        expected=chain_core(ctx,ctx.root,steps)
        points=[ctx.root]
        for d in steps:points.append(points[-1]+d)
        assert expected==tuple(walk_pitch(ctx,k) for k in points)
        supplied=Command('interval_chain',(tuple(to_ordinal(d,Counter()) for d in steps),))
        c=Counter();untagged=decode_request(ctx,supplied,c)
        stale=chain_core(ctx,ctx.root,untagged.args[0])
        c_named=Counter();named=decode_request(ctx,supplied,c_named,{**DISTANCE_FIELDS,'interval_chain':(0,)})
        c_typed=Counter();typed=typed_decode_distances(supplied.args[0],c_typed)
        assert chain_core(ctx,ctx.root,named.args[0])==expected
        assert chain_core(ctx,ctx.root,typed)==expected
        assert c_named==c_typed
        yield dict(feature=f.name,home=ctx.home,root=ctx.root,anchor=ctx.anchor,variant=v,stale_matches=stale==expected,named_exact=True,typed_exact=True,ordinal_arithmetic=c_named['ordinal_arithmetic'],sign_predicates=c_named['sign_predicates'])

def dependency_rows():
    """AST direct call graph, limited to named top-level Python functions in this file.
    Builtins, methods, dynamic dispatch, interpreter and external libraries excluded.
    Data schema dependencies counted separately in docs, not conflated with graph edges.
    """
    tree=ast.parse(Path(__file__).read_text(encoding='utf-8'))
    funcs={n.name:n for n in tree.body if isinstance(n,ast.FunctionDef)}
    edges={n:{c.func.id for c in ast.walk(node) if isinstance(c,ast.Call) and isinstance(c.func,ast.Name) and c.func.id in funcs} for n,node in funcs.items()}
    for (profile,contract),fn in ENTRIES.items():
        seen=set();todo=[fn.__name__]
        while todo:
            name=todo.pop()
            if name in seen:continue
            seen.add(name);todo.extend(edges[name]-seen)
        for name in sorted(seen):
            yield dict(profile=profile,contract=contract,function=name,calls=';'.join(sorted(edges[name])),out_edges=len(edges[name]))

def innovation_rows():
    # Hypothetical engineering cost units. Both systems receive same reuse policy.
    # Unique initial implementation F, per-app unavoidable binding B, duplicated work D*(1-r).
    for n,reuse,old,new,setup in product((1,5,20,100),(F(0),F(1,2),F(1)),(0,4,12),(0,4,12),(0,10,40)):
        # Common per-app binding cost cancels. Allow zero, equal, and negative gains.
        a=F(old)*(1+(n-1)*(1-reuse));b=F(new)*(1+(n-1)*(1-reuse))+setup
        yield dict(apps=n,reuse=str(reuse),old_units=old,new_units=new,extra_setup=setup,stay=str(a),adopt=str(b),increment=str(a-b),outcome='adopt' if a>b else 'stay' if a<b else 'tie')

def write_csv(path,rows):
    rows=list(rows)
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    return rows

def main():
    target=Path(__file__).resolve().parents[1]/'results';target.mkdir(exist_ok=True)
    rows=write_csv(target/'technology_workflows_v0_73.csv',workflow_rows())
    dep=write_csv(target/'technology_dependencies_v0_73.csv',dependency_rows())
    econ=write_csv(target/'technology_economics_v0_73.csv',innovation_rows())
    extension=write_csv(target/'technology_extension_v0_73.csv',extension_rows())
    agg=defaultdict(Counter)
    for row in rows:
        for feature in (row['feature'],'ALL'):
            a=agg[feature,row['profile'],row['contract']];a['workflows']+=1
            for k in ('stages','ordinal_arithmetic','sign_predicates','frame_arithmetic'):a[k]+=row[k]
    totals=[dict(feature=f,profile=p,contract=c,**a) for (f,p,c),a in sorted(agg.items())]
    write_csv(target/'technology_summary_v0_73.csv',totals)
    graph=defaultdict(Counter)
    for row in dep:
        a=graph[row['profile'],row['contract']];a['functions']+=1;a['edges']+=row['out_edges']
    summary=dict(workflows=len(rows),stages=sum(r['stages'] for r in rows),configurations=sum(1 for _ in cases()),exact=all(r['exact'] for r in rows),features=[f.name for f in FEATURES],totals=[r for r in totals if r['feature']=='ALL'],graphs=[dict(profile=p,contract=c,**a) for (p,c),a in sorted(graph.items())],extension_cases=len(extension),stale_extension_matches=sum(r['stale_matches'] for r in extension),extension_exact=all(r['named_exact'] and r['typed_exact'] for r in extension),extension_ordinal_arithmetic=sum(r['ordinal_arithmetic'] for r in extension),extension_sign_predicates=sum(r['sign_predicates'] for r in extension),economic_cases=len(econ),economic_outcomes=dict(Counter(r['outcome'] for r in econ)))
    (target/'technology_summary_v0_73.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
