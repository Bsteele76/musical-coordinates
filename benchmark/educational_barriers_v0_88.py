"""Finite audit of named representation contracts, not a survey of teaching.
A fiber is the set of distinct target answers sharing one encoded input.
A decoder exists on this finite domain iff all fibers are singletons.
"""
from collections import defaultdict
from itertools import product
import json

LAND=(0,2,4,5,7,9,11)

def registered(i):
    q,r=divmod(i,7)
    return 12*q+LAND[r]

def fiber_stats(rows):
    fibers=defaultdict(set)
    for key,value in rows:
        fibers[key].add(value)
    return dict(keys=len(fibers), ambiguous_keys=sum(len(v)>1 for v in fibers.values()),
                max_answers=max(map(len,fibers.values())), decodable=all(len(v)==1 for v in fibers.values()),
                witness=next(({'key':k,'answers':sorted(v)} for k,v in fibers.items() if len(v)>1),None))

def case(name, rows, descriptions):
    rows=list(rows)
    return dict(name=name,states=len(rows), descriptions=descriptions,
                **{k:fiber_stats((r[i],r[3]) for r in rows) for i,k in enumerate(('raw','enriched','coordinate'))})

def historical_label(y):
    return ('BC',1-y) if y<=0 else ('AD',y)

def decode_year(label):
    era,n=label
    if n<1 or era not in ('BC','AD'): raise ValueError(label)
    return 1-n if era=='BC' else n

def audit():
    cases=[]
    cases.append(case('signed_chromatic_displacement', ((d,(i,d),registered(i+d)-registered(i),registered(i+d)-registered(i)) for i,d in product(range(7),range(-7,8))),
      ['Signed generic diatonic step count (zero-based, stronger than unsigned interval number)','Starting diatonic identity plus generic steps','Signed semitone displacement']))
    cases.append(case('permanent_relative_identity_from_degree', (((p-h)%7,((p-h)%7,h),p,p) for p,h in product(range(7),repeat=2)),
      ['Tonic-relative degree, zero-based','Degree and modal home','Permanent diatonic identity']))
    cases.append(case('permanent_relative_identity_from_absolute', (((p+a)%12,((p+a)%12,a),p,p) for p,a in product(range(12),repeat=2)),
      ['Absolute pitch class','Absolute pitch class and collection alignment','Permanent chromatic identity']))
    cases.append(case('directed_cyclic_distance', ((((p+a)%12,(q+a)%12),((p+a)%12,(q+a)%12,a),(p,q),(q-p)%12) for p,q,a in product(range(12),repeat=3)),
      ['Two absolute pitch classes','Absolute endpoints with alignment (unnecessary)','Two relative pitch classes']))
    cases.append(case('registered_displacement', (((p%12,q%12),(p,q),(p,q),q-p) for p,q in product(range(-12,13),repeat=2)),
      ['Two pitch classes, no register','Two registered coordinates','Two registered coordinates']))
    cases.append(case('lattice_location', (((x+5*y)%12,(x,y),(x,y),(x,y)) for x,y in product(range(12),repeat=2)),
      ['Pitch class alone','Explicit lattice indices','Explicit lattice indices']))
    cases.append(case('historical_year_displacement', (((historical_label(p),historical_label(q)),(decode_year(historical_label(p)),decode_year(historical_label(q))),(p,q),q-p) for p,q in product(range(-10,11),repeat=2)),
      ['Full BC/AD year labels, exact decoding possible','Astronomical year coordinates after normalization','Signed year coordinates']))
    # The spelling control reverses target: pitch coordinates do not preserve notation details.
    spellings=[('C',0),('B#',0),('C#',1),('Db',1),('D',2),('D#',3),('Eb',3),('E',4),('Fb',4),('F',5),('E#',5),('F#',6),('Gb',6),('G',7),('G#',8),('Ab',8),('A',9),('A#',10),('Bb',10),('B',11),('Cb',11)]
    cases.append(case('spelling_recovery_control', ((s,(pc,s),pc,s) for s,pc in spellings),
      ['Original spelling','Pitch class plus original spelling','Pitch class alone']))
    year_pairs=list(product(range(-10,11),repeat=2))
    def naive(y):
        era,n=historical_label(y)
        return -n if era=='BC' else n
    bad=sum(naive(q)-naive(p)!=q-p for p,q in year_pairs)
    assert all(decode_year(historical_label(y))==y for y in range(-10,11))
    return dict(scope='Specified finite input/output contracts; decodability is not directness, storage size, latency or human transfer.',cases=cases,
      total_states=sum(c['states'] for c in cases),year_arithmetic=dict(ordered_pairs=len(year_pairs),naive_signed_label_failures=bad,normalized_failures=0),
      natural_note_gaps=[registered(i+1)-registered(i) for i in range(7)])

if __name__=='__main__':
    print(json.dumps(audit(),indent=2,sort_keys=True))
