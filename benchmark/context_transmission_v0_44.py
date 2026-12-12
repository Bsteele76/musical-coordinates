"""Matched communication benchmark. No ordinal labels; all values registered.
Cost counters are explicit abstract operations, not timings or cognitive measures.
"""
from dataclasses import dataclass, asdict
from itertools import product
from collections import Counter, defaultdict
from pathlib import Path
import csv, json, math

LAND = (0,2,4,5,7,9,11)
FRAMES = ('star','planet')
@dataclass(frozen=True)
class Section:
    anchor: int
    home: int | None  # zero-based permanent home, None = unspecified
    events: tuple[tuple[int,...],...]
    def __post_init__(self):
        if self.home is not None and not 0 <= self.home < 7:
            raise ValueError('invalid home')

def change(events, anchor, src, dst):
    if src == dst: return events, 0
    d = anchor if dst == 'star' else -anchor
    return tuple(tuple(p+d for p in ev) for ev in events), sum(map(len,events))

def serialize(sections, source, wire):
    """Identical section/event separators; header carries registered anchor+home.
    Pitch-only retains boundaries, but not orientation or home.
    Source sections carry events in the declared source frame.
    """
    strings=[]; count=0
    for s in sections:
        events,n=change(s.events,s.anchor,source,'star' if wire=='bare' else wire)
        count+=n
        # Empty events distinct from no events; benchmark uses nonempty events.
        body=';'.join('['+','.join(map(str,ev))+']' for ev in events)
        header='' if wire=='bare' else f'{s.anchor}:{s.home+1 if s.home is not None else "?"}|'
        strings.append("{"+header+body+"}")
    return '/'.join(strings), count

def parse_events(body):
    if not body:return ()
    result=[]
    for ev in body.split(';'):
        if not ev.startswith('[') or not ev.endswith(']'):raise ValueError('event syntax')
        result.append(tuple(map(int,ev[1:-1].split(','))) if ev[1:-1] else ())
    return tuple(result)

def deserialize(text, wire):
    if not text:return ()
    out=[]
    for block in text.split('/'):
        if not block.startswith('{') or not block.endswith('}'):raise ValueError('section syntax')
        block=block[1:-1]
        if wire=='bare':out.append(parse_events(block));continue
        head,body=block.split('|');a,h=head.split(':')
        out.append(Section(int(a),None if h=='?' else int(h)-1,parse_events(body)))
    return tuple(out)

def convert_source(sections, src, dst):
    return tuple(Section(s.anchor,s.home,change(s.events,s.anchor,src,dst)[0]) for s in sections)

def recover(sections, wire, requests, cache):
    """Full requested section payload(s); metadata passed through unchanged.
    Cache scope: per section and source view, includes every pitch occurrence.
    Not a deduplicating per-pitch cache; one materialized view per section.
    """
    output=[]; conversions=0; cache_reads=0; cache_writes=0; peak=0
    for s in sections:
        views={wire:s.events}; result=[]
        for dst in requests:
            if dst in views:
                ev=views[dst]
                if dst!=wire:cache_reads+=1
            else:
                ev,n=change(s.events,s.anchor,wire,dst);conversions+=n
                if cache:views[dst]=ev;cache_writes+=1
            result.append(Section(s.anchor,s.home,ev))
            peak=max(peak,len(views))
        output.append(tuple(result))
    return tuple(output), conversions, cache_reads, cache_writes, peak

def compatible_collections(pitches):
    pc={p%12 for p in pitches}
    return tuple(a for a in range(12) if pc <= {(a+x)%12 for x in LAND})

def registered_triad(a,r):
    return tuple(a+LAND[(r+2*j)%7]+12*((r+2*j)//7) for j in range(3))

def workloads():
    for a,h,pattern in product(range(60,72),range(7),('stable','transpose','reframe','chromatic')):
        if pattern=='stable':
            yield pattern, (Section(a,h,tuple(registered_triad(a,r) for r in (0,4,5,1,4,0))),)
        elif pattern=='transpose':
            yield pattern, tuple(Section(a+d,h,tuple(registered_triad(a+d,r) for r in (0,4,0))) for d in (0,2,-5,7))
        elif pattern=='reframe':
            # Same registered Em-like triad, reinterpreted under 3 compatible collections.
            ev=(registered_triad(a,2),)*3
            yield pattern, tuple(Section(a+d,h,ev) for d in (0,-5,2))
        else:
            yield pattern,(Section(a,None,((-24,0,0),(a+1,a+6),(a-15,a+25),())),)

REQUESTS={'star_once':('star',),'planet_once':('planet',),
          'both_once':('star','planet'),'planet_8':('planet',)*8,
          'star_8':('star',)*8,'both_8':('star','planet')*8}

def benchmark():
    rows=[]
    for wid,(pattern,semantic) in enumerate(workloads()):
        for source,wire in product(FRAMES,repeat=2):
            original=convert_source(semantic,'star',source)
            text,enc=serialize(original,source,wire)
            decoded=deserialize(text,wire)
            assert convert_source(decoded,wire,'star')==semantic
            for req,requests in REQUESTS.items():
                expected=tuple(tuple(convert_source((s,),'star',f)[0] for f in requests) for s in semantic)
                for cache in (False,True):
                    out,dec,reads,writes,peak=recover(decoded,wire,requests,cache)
                    assert out==expected
                    rows.append(dict(workload=wid,pattern=pattern,source=source,wire=wire,query=req,cache=cache,
                        sections=len(semantic),notes=sum(sum(map(len,s.events)) for s in semantic),
                        characters=len(text),encoding_conversions=enc,decoding_conversions=dec,
                        cache_reads=reads,cache_writes=writes,peak_views=peak))
    return rows

def census():
    # Rooted regular triads and sevenths, all transpositions, pitch-only set.
    hist={}
    for size in (1,2,3,4,7):
        c=Counter()
        for a,r in product(range(12),range(7)):
            notes=tuple(a+LAND[(r+2*j)%7] for j in range(size))
            c[len(compatible_collections(notes))]+=1
        hist[str(size)]={str(k):v for k,v in sorted(c.items())}
    return hist

def save(root):
    root=Path(root);root.mkdir(exist_ok=True,parents=True)
    rows=benchmark()
    with (root/'context_transmission_v0_44.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    sums=defaultdict(Counter)
    for row in rows:
        key=tuple(row[k] for k in ('source','wire','query','cache'))
        sums[key].update({k:row[k] for k in ('sections','notes','characters','encoding_conversions','decoding_conversions','cache_reads','cache_writes')})
        sums[key]['workloads']+=1
    table=[dict(zip(('source','wire','query','cache'),key))|dict(c) for key,c in sums.items()]
    with (root/'context_transmission_summary_v0_44.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(table[0]));w.writeheader();w.writerows(table)
    em=(64,67,71); contexts=compatible_collections(em)
    stats=dict(workloads=len(list(workloads())),comparisons=len(rows),census=census(),em_collections=contexts,
               em_contexts_with_home=len(contexts)*7,em_three_section_schedules=(len(contexts)*7)**3,
               uniform_em_context_bits=math.log2(len(contexts)*7))
    (root/'context_transmission_v0_44.json').write_text(json.dumps(stats,indent=2)+'\n')
    return stats,table
if __name__=='__main__':
    stats,table=save(Path(__file__).resolve().parents[1]/'results')
    print(json.dumps(stats,indent=2))
    for row in table:
        if row['source']=='star' and row['query'] in ('planet_8','star_8','both_once'):print(row)
