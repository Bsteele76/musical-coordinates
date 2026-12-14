"""Finite cross-checks for a common pitch geometry, not human performance."""
from collections import Counter
from itertools import product
from pathlib import Path
import json

LAND = (0, 2, 4, 5, 7, 9, 11)
PENT = (0, 2, 4, 7, 9)
OCEAN = (1, 3, 6, 8, 10)

def pitch(x, y):
    return x + 5*y

def pc(x, y):
    return pitch(x, y) % 12

def walk(x, y):
    # Independent unit-step implementation, not multiplication by 5.
    p = 0
    for _ in range(abs(x)):
        p += 1 if x >= 0 else -1
    for _ in range(abs(y)):
        for _ in range(5):
            p += 1 if y >= 0 else -1
    return p

def absolute(anchor, local):
    return anchor + local

def local(anchor, star):
    return star - anchor

def degree(point, home):
    return (point-home) % 7 + 1

def ordered_foreground(anchor, offsets):
    return frozenset((anchor+p) % 12 for p in offsets)

def voice_moves(a, b, p, q):
    if len(p) != len(q):
        raise ValueError('paired voices required')
    return tuple((b-a)+(v-u) for u,v in zip(p,q))

def audit():
    counts = Counter()
    tiles = list(product(range(12), repeat=2))
    for x,y in tiles:
        assert pc(x,y) == walk(x,y) % 12
        counts['tile_points'] += 1
        assert pc(x+12,y) == pc(x,y) == pc(x,y+12)
        counts['period_pairs'] += 1
        for u,v in tiles:
            assert pc(x+u,y+v) == (walk(x,y)+walk(u,v)) % 12
            counts['tile_translation_checks'] += 1
    multiplicity = Counter(pc(x,y) for x,y in tiles)
    assert len(multiplicity) == 12 and set(multiplicity.values()) == {12}
    for x,y in product(range(-24,25), repeat=2):
        assert pitch(x,y) == walk(x,y)
        assert pitch(x+5,y-1) == pitch(x,y)
        assert pitch(pitch(x,y),0) == pitch(x,y)
        counts['registered_checks'] += 1
    for a in range(12):
        d = ordered_foreground(a, LAND)
        o = ordered_foreground(a, OCEAN)
        assert d.isdisjoint(o) and d | o == frozenset(range(12))
        assert o == ordered_foreground(a+6, PENT)
        counts['foreground_orientations'] += 1
        for home,p in product(range(7),repeat=2):
            assert (degree(p,home)-1+home)%7 == p
            assert local(a,absolute(a,LAND[p])) == LAND[p]
            counts['point_home_anchor_checks'] += 1
    for a,b,p,q in product(range(-2,3),range(-2,3),range(-12,13),range(-12,13)):
        assert absolute(b,q)-absolute(a,p) == voice_moves(a,b,(p,),(q,))[0]
        if a == b:
            assert absolute(b,q)-absolute(a,p) == q-p
            counts['same_frame_distance_checks'] += 1
        counts['cross_frame_distance_checks'] += 1
    return dict(counts, unique_pitch_classes=len(multiplicity),
                multiplicity_per_class=12, unique_translation_classes=len({pc(x,y) for x,y in tiles}),
                diatonic_contexts=12*7,
                scope='finite pitch checks; not total unique experiments or measured cognitive costs')

if __name__ == '__main__':
    out = Path(__file__).resolve().parents[1]/'results'/'generative_geometry_v0_77.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(audit(), indent=2)+'\n')
    print(out.read_text())
