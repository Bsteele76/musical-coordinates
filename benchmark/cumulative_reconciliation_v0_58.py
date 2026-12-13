"""Integrated local-input/local-output workload. Counts logical operations, not time.
Uses v0.53, v0.55, v0.56 and v0.57 source functions. No historical sums.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import csv,json
import generalized_collection_v0_55 as g
import instrument_geometry_v0_56 as f
import modal_knowledge_v0_53 as m
import remedy_knowledge_v0_57 as k

REMEDIES=('relative_chords','relative_chords_alias','retain_frame','permanent_home','signed_distance')
FULL=frozenset(REMEDIES)

def sessions():
    for a,h,r in product(range(12),range(7),range(12)):
        # Three chord templates, two melodies, a physical shape, bass-relative
        # interval list, and a modal formula. Native local input is already known.
        shape=list(f.SHAPES)[r%5]; cells=f.move(shape,r)
        ps=tuple(p-a for p in f.sound(cells)); bass=min(ps)
        voices=(g.parallel(r,4,3),g.direct(r,g.TEMPLATES['minor']),
                g.LANDSCAPES['pentatonic'].stack(r%5,3,2),g.DIA.stack(r%7,3,-2),
                g.direct(r,g.TEMPLATES['registered']),ps,tuple(sorted(ps)),
                (g.P[h],)+tuple(g.P[h]+d for d in m.rotate(h)))
        roots=(r,r,voices[2][0],voices[3][0],r,ps[0],bass,g.P[h])
        yield a,h,r,tuple((task,p,tuple(v-p for v in vs)) for task,p,vs in zip(k.TASKS,roots,voices))

def policy(task,selected):
    name,view,kind=task
    if view=='absolute' and ('retain_frame' in selected or (name=='absolute_chord' and bool({'relative_chords','relative_chords_alias'}&selected))): view='collection'
    if view=='tonic' and 'permanent_home' in selected:view='collection'
    if 'signed_distance' in selected:kind='signed'
    return view,kind

def execute(event,a,h,selected,templates=None,required=False):
    task,p,ds=event; c=Counter(); home=g.P[h]
    view,kind=task[1:] if required else policy(task,selected)
    msg=k.encode_point(p,a,home,view,c); pp=k.decode_point(msg,a,home,view,c)
    if templates is None or required:
        token=tuple(k.encode_distance(d,kind,c) for d in ds)
        dd=tuple(k.decode_distance(d,kind,c) for d in token)
        fields=1+len(ds)
    else:
        # A shared signed template dictionary bypasses inclusive fields. ID is
        # retrieved from an exact-vector dictionary. Offline dictionary discovery
        # is excluded; the stored dictionary and both accesses are counted.
        token=templates[ds]; c["template_encode_lookups"]+=1
        c['template_lookups']+=1; fields=2
        dd=templates.reverse[token]
    out=[]
    for d in dd:
        c['common_additions']+=1; v=pp+d
        c['common_membership']+=1;out.append((v,v%12 in g.P))
    obs=(pp,dd,tuple(out),a,h,(msg,token) if required else None)
    exp=(p,ds,tuple((p+d,(p+d)%12 in g.P) for d in ds),a,h,
         (k.encode_point(p,a,home,task[1],Counter()),tuple(k.encode_distance(d,task[2],Counter()) for d in ds)) if required else None)
    assert obs==exp
    c['fields']+=fields;c['events']+=1
    return c

class Dictionary(dict):
    def __init__(self,seq):
        super().__init__((ds,i) for i,ds in enumerate(sorted(set(seq))))
        self.reverse={i:ds for ds,i in self.items()}
    @property
    def fields(self):return sum(1+len(ds) for ds in self)

TARGET=('frame_additions','home_additions','ordinal_additions','ordinal_predicates')
def total(c):return sum(c[x] for x in TARGET)
def census():
    ss=list(sessions()); dictionary=Dictionary(ds for _,_,_,events in ss for _,_,ds in events)
    rows=[]; baselines={}; counts={}; required_counts=Counter()
    for template in (False,True):
        for flags in product((False,True),repeat=len(REMEDIES)):
            selected=frozenset(r for r,b in zip(REMEDIES,flags) if b); c=Counter()
            for a,h,_,events in ss:
                for event in events:c.update(execute(event,a,h,selected,dictionary if template else None))
            counts[template,selected]=c
        base=counts[template,frozenset()];baselines[template]=base
        singles={r:total(base)-total(counts[template,frozenset([r])]) for r in REMEDIES}
        for (t,s),c in counts.items():
            if t!=template:continue
            removed=total(base)-total(c); gross=sum(singles[r] for r in s)
            assert 0<=removed<=total(base) and gross>=removed
            # Each primitive category is monotone for this particular policy.
            assert all(c[x]<=base[x] for x in TARGET)
            rows.append(dict(templates=t,remedies=';'.join(sorted(s)),**{x:c[x] for x in ('events','fields','common_additions','common_membership',*TARGET,'template_lookups','template_encode_lookups')},
                             dictionary_fields=dictionary.fields if t else 0,primary_removed=removed,primary_residual=total(c),overlap=gross-removed))
    # Required interface is a common output: all profiles must produce it.
    for a,h,_,events in ss:
        for event in events:
            x=execute(event,a,h,frozenset(),required=True);y=execute(event,a,h,FULL,required=True)
            assert x==y;required_counts.update(x)
    return ss,dictionary,rows,counts,required_counts

def knowledge(selected,template):
    # Shared foundation from v57; count only applicable adapter types and
    # routes that actually change the native convention, not all task tags.
    adapters=set();routes=set()
    for task in k.TASKS:
        view,kind=policy(task,selected)
        if view!='collection':adapters.update((view+'_encode',view+'_decode'));routes.add(task[0])
        if kind=='inclusive' and not template:adapters.update(('inclusive_encode','inclusive_decode'));routes.add(task[0])
    return dict(common=len(k.COMMON),adapters=len(adapters),route_associations=len(routes),
                optional_direct_dispatches_per_session=len(routes))

def main():
    ss,d,rows,counts,required=census();p=Path(__file__).resolve().parents[1]/'results';p.mkdir(exist_ok=True)
    for name,rs in [('cumulative_policies_v0_58.csv',rows),('cumulative_knowledge_v0_58.csv',[dict(templates=t,remedies=';'.join(sorted(s)),**knowledge(s,t)) for t,s in counts])]:
        with (p/name).open('w',newline='') as out:w=csv.DictWriter(out,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
    def pick(t,s):return next(r for r in rows if r['templates']==t and r['remedies']==';'.join(sorted(s)))
    summary=dict(sessions=len(ss),events=len(ss)*8,policy_executions=len(ss)*8*len(rows),required_executions=len(ss)*16,template_count=len(d),dictionary_fields=d.fields,
                 explicit_base=pick(False,()),explicit_full=pick(False,FULL),template_base=pick(True,()),template_full=pick(True,FULL),required=dict(required),
                 single_credits={r:pick(False,[r])['primary_removed'] for r in REMEDIES},knowledge_base=knowledge(frozenset(),False),knowledge_full=knowledge(FULL,False),
                 knowledge_template_base=knowledge(frozenset(),True),knowledge_template_full=knowledge(FULL,True))
    (p/'cumulative_reconciliation_v0_58.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
