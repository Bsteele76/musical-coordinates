"""Single-plane experiment. Python standard library only.
No absolute pitch or collection anchor enters the model. Costs are explicitly
accounted operations in a specified algorithm, not wall-clock or cognitive cost.
"""
from dataclasses import dataclass, asdict
from itertools import product
from pathlib import Path
import csv
import json
import random

LAND = (0, 2, 4, 5, 7, 9, 11)


def encode(d):
    return d - 1 if d < 0 else d + 1


def decode(o):
    if o in (0, -1):
        raise ValueError('invalid ordinal label')
    return o + 1 if o < 0 else o - 1


def direct_merge(a, b):
    if a in (0, -1) or b in (0, -1):
        raise ValueError('invalid ordinal label')
    raw = a + b
    if a > 0 and b > 0:
        correction = -1
    elif a < 0 and b < 0:
        correction = 1
    else:
        correction = -1 if raw < 0 else 1
    return raw + correction, correction


@dataclass
class Cost:
    additions: int = 0
    corrections: int = 0
    input_conversions: int = 0
    output_conversions: int = 0
    batch_adjustments: int = 0

    @property
    def arithmetic_total(self):
        return (self.additions + self.corrections + self.input_conversions
                + self.output_conversions + self.batch_adjustments)


def signed_fold(ds):
    if not ds:
        return 0, Cost()
    total, *rest = ds
    c = Cost()
    for d in rest:
        total += d
        c.additions += 1
    return total, c


def ordinal_fold(labels):
    if not labels:
        return 1, Cost()
    total, *rest = labels
    decode(total)  # validation only; validation overhead excluded on both sides
    c = Cost()
    for o in rest:
        total, adjustment = direct_merge(total, o)
        c.additions += 1
        c.corrections += int(adjustment != 0)
    return total, c


def ordinal_batch(labels):
    # External ordinal input and final ordinal output; no intermediate labels.
    if not labels:
        return 1, Cost()
    if len(labels) == 1:
        decode(labels[0])
        return labels[0], Cost()
    ds = [decode(o) for o in labels]
    total, c = signed_fold(ds)
    c.input_conversions = len(labels)
    c.output_conversions = 1
    return encode(total), c


def ordinal_uniform_batch(labels):
    """Specialized path when all moves' directions are known beforehand.
    The length is shared metadata. Sign detection/dispatch is NOT counted.
    Returns None on mixed-sign inputs; zero belongs to forward group.
    """
    if not labels:
        return 1, Cost()
    for o in labels:
        if o in (0, -1):
            raise ValueError('invalid ordinal label')
    if all(o > 0 for o in labels):
        sign = 1
    elif all(o < 0 for o in labels):
        sign = -1
    else:
        return None
    total, c = signed_fold(labels)
    if len(labels) > 1:
        total -= sign * (len(labels) - 1)
        c.batch_adjustments = 1  # one adjustment, constant known from metadata
    return total, c


def lift_continental(n):
    q, r = divmod(n, 7)
    return 12*q + LAND[r]


def independent_walk(n):
    """Different implementation: walk individual gaps in either direction."""
    gaps = (2, 2, 1, 2, 2, 2, 1)
    if n >= 0:
        return sum(gaps[i % 7] for i in range(n))
    return -sum(gaps[i % 7] for i in range(n, 0))


def workloads():
    for size in (1, 2, 4, 8, 16, 64, 256):
        yield 'forward', tuple(2 for _ in range(size))
        yield 'backward', tuple(-2 for _ in range(size))
        yield 'alternating', tuple(7 if i%2 == 0 else -7 for i in range(size))
        yield 'zero', (0,)*size
        yield 'compound', tuple((14, -26, 0, 5, -7, 21)[i%6] for i in range(size))
    rng = random.Random(39)
    for size in (2, 8, 32, 128):
        for _ in range(25):
            yield 'random', tuple(rng.randint(-28, 28) for _ in range(size))


def analyze():
    rows=[]
    for index, (family, ds) in enumerate(workloads(), 1):
        labels = tuple(map(encode, ds))
        expected = sum(ds)
        profiles = [('signed_native', signed_fold(ds)),
                    ('ordinal_direct', ordinal_fold(labels)),
                    ('ordinal_decode_batch', ordinal_batch(labels))]
        uniform = ordinal_uniform_batch(labels)
        if uniform is not None:
            profiles.append(('ordinal_uniform_batch', uniform))
        for name, (result, c) in profiles:
            recovered = result if name == 'signed_native' else decode(result)
            assert recovered == expected
            rows.append(dict(case=index, family=family, moves=len(ds),
                             profile=name, result=recovered, **asdict(c),
                             arithmetic_total=c.arithmetic_total))
    totals={}
    for r in rows:
        p=totals.setdefault(r['profile'],dict(cases=0,moves=0,additions=0,
             corrections=0,input_conversions=0,output_conversions=0,
             batch_adjustments=0,arithmetic_total=0))
        p['cases']+=1
        for k in p:
            if k!='cases':p[k]+=r[k]
    # Compare the special shortcut only with the identical eligible workloads.
    eligible={r['case'] for r in rows if r['profile']=='ordinal_uniform_batch'}
    eligible_totals={}
    for p in ('signed_native','ordinal_direct','ordinal_uniform_batch'):
        eligible_totals[p]=sum(r['arithmetic_total'] for r in rows
            if r['case'] in eligible and r['profile']==p)
    pair_cases=0
    for a,b in product(range(-36,37), repeat=2):
        oa,ob=encode(a),encode(b)
        v,c=direct_merge(oa,ob)
        assert v==encode(a+b) and abs(c)==1 and oa+ob!=v
        pair_cases+=1
    return rows, dict(version='0.39', workload_cases=len({r['case'] for r in rows}),
        profile_rows=len(rows), pair_cases=pair_cases, pair_range=[-36,36],
        totals=totals, uniform_eligible_cases=len(eligible),
        uniform_eligible_arithmetic_totals=eligible_totals,
        scope='arithmetic-only counts; signs, validation, table storage, input acquisition and character costs excluded; not a global lower bound')


def main():
    rows, summary = analyze()
    out=Path(__file__).resolve().parents[1]/'results'
    out.mkdir(exist_ok=True)
    with (out/'single_plane_distance_v0_39.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    (out/'single_plane_distance_v0_39.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
