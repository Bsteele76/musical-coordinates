"""Exact finite task-information audit. No cost weights or acoustic inference.
Each task specifies a state domain, an answer contract, and candidate fields.
A projection is sufficient iff every observation fiber has one answer.
The field-subset search is exhaustive, not a search of all possible encodings.
"""
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
import json

LAND = (0,2,4,5,7,9,11)
OCEAN = (1,3,6,8,10)
TUNING = (40,45,50,55,59,64)  # fixed six-string standard guitar, MIDI
SEVEN = range(7)
TWELVE = range(12)
REG = (-1,0,1)


def states(**domains):
    keys = tuple(domains)
    return [dict(zip(keys, v)) for v in product(*domains.values())]


def enrich(s):
    """Optional encodings of the same semantic state. Not assumed free."""
    x = dict(s)
    if 'p' in x:
        x['offset_p'] = LAND[x['p']]
        if 'h' in x:
            x['degree_p'] = (x['p']-x['h'])%7+1
        if 'a' in x:
            x['star_p'] = (x['a']+LAND[x['p']])%12
    if 'q' in x:
        x['offset_q'] = LAND[x['q']]
        if 'h' in x:
            x['degree_q'] = (x['q']-x['h'])%7+1
        if 'a' in x:
            x['star_q'] = (x['a']+LAND[x['q']])%12
    if 'k' in x and 'l' in x:
        x['register_delta'] = x['l']-x['k']
    if 'a' in x and 'b' in x:
        x['anchor_delta'] = x['b']-x['a']
    return x


def bits(n):
    """Worst-case fixed-width binary ID for n possibilities, n>=1."""
    if n < 1:
        raise ValueError('nonempty outcome set required')
    return (n-1).bit_length()


def subsets(fields):
    return [s for k in range(len(fields)+1) for s in combinations(fields,k)]


def audit_projection(rows, fields):
    """Rows are (semantic state, candidate field mapping, exact answer)."""
    buckets = {}
    witness = None
    for state, data, ans in rows:
        key = tuple(data[f] for f in fields)
        if key not in buckets:
            buckets[key] = (state, ans, {ans})
        else:
            prior, old, answers = buckets[key]
            answers.add(ans)
            if witness is None and old != ans:
                witness = dict(observation=key, state_1=prior, state_2=state,
                               answer_1=old, answer_2=ans)
    maximum = max(len(v[2]) for v in buckets.values())
    return dict(fields=fields, observations=len(buckets), sufficient=maximum==1,
                max_answers_per_observation=maximum,
                worst_case_additional_bits=bits(maximum), collision=witness)


def task_audit(name, ss, answer, fields, description):
    rows = [(s,enrich(s),answer(s)) for s in ss]
    outputs = {row[2] for row in rows}
    profiles = [audit_projection(rows,f) for f in subsets(fields)]
    candidates = [set(x['fields']) for x in profiles if x['sufficient']]
    minimal = [sorted(c) for c in candidates if not any(b<c for b in candidates)]
    assert profiles[-1]['sufficient']
    assert profiles[0]['max_answers_per_observation']==len(outputs)
    # Witnesses are independently replayed against the task definition.
    for p in profiles:
        w=p['collision']
        if w:
            u,v=w['state_1'],w['state_2']
            assert tuple(enrich(u)[f] for f in p['fields'])==tuple(enrich(v)[f] for f in p['fields'])
            assert answer(u)!=answer(v)
        else:
            assert p['sufficient']
    return dict(name=name, contract=description, states=len(ss), candidate_fields=fields,
                distinct_answers=len(outputs), answer_bits=bits(len(outputs)),
                minimal_sufficient_subsets=minimal, profiles=profiles,
                field_subset_observations=len(ss)*len(profiles),
                collision_witnesses=sum(p['collision'] is not None for p in profiles))


# All outputs are specified without reference to a nomenclature architecture.
def ascending(s):
    return ((s['q']-s['p'])%7,(LAND[s['q']]-LAND[s['p']])%12)

def triad(s):
    return tuple(LAND[(s['p']+j)%7] for j in (0,2,4))

def degree(s):
    return (s['p']-s['h'])%7+1

def star(s):
    return (s['a']+LAND[s['p']])%12

def realized_transpose(s):
    return (s['a']+s['t']+LAND[s['p']])%12

def local_voice(s):
    return LAND[s['q']]+12*s['l']-LAND[s['p']]-12*s['k']

def cross_voice(s):
    return local_voice(s)+s['b']-s['a']

def ideal_relative_input(s):
    return (s['heard']-s['a'])%12

def foreground(s):
    return int(s['x'] in (LAND if s['pattern']==0 else OCEAN))

def absolute_step(s):
    return s['absolute']+s['t']

def guitar(s):
    note=48+s['a']+LAND[s['p']]+12*s['k']
    return tuple((i+1,note-open_pitch) for i,open_pitch in enumerate(TUNING)
                 if 0<=note-open_pitch<=12)

def registered_triad(s):
    # Root position, upward stack, register of root specified; wraps lift.
    return tuple(LAND[(s['p']+j)%7]+12*(s['k']+(s['p']+j)//7)
                 for j in (0,2,4))

PAIR = states(p=SEVEN,q=SEVEN,h=SEVEN,a=TWELVE)
SINGLE = states(p=SEVEN,h=SEVEN,a=TWELVE)
TASKS = [
    ('ascending_local_interval', PAIR, ascending, ('p','q','h','a'),
     'Ascending cyclic continental steps and chromatic semitones; no register.'),
    ('local_triad', SINGLE, triad, ('p','h','a'),
     'Ordered relative pitch-class triad; fixed +2,+2 diatonic construction.'),
    ('tonic_relative_degree', SINGLE, degree, ('p','h','a'),
     'Tonic-relative degree of one diatonic point; not functional harmony.'),
    ('absolute_pitch_class', SINGLE, star, ('p','h','a'),
     'Absolute pitch class of one relative point.'),
    ('transposed_absolute_class', states(p=SEVEN,h=SEVEN,a=TWELVE,t=(-2,-1,0,1,2)), realized_transpose, ('p','h','a','t'),
     'Realize one transposed absolute pitch class; transposition increment supplied.'),
    ('same_frame_voice_delta', states(p=SEVEN,q=SEVEN,k=REG,l=REG,a=TWELVE), local_voice, ('p','q','k','l','a'),
     'Signed registered semitone movement for one specified voice in one frame.'),
    ('cross_frame_voice_delta', states(p=SEVEN,q=SEVEN,k=REG,l=REG,a=(0,2,7),b=(0,2,7)), cross_voice, ('p','q','k','l','a','b'),
     'Signed registered semitone movement, specified voice, two registered anchors.'),
    ('ideal_relative_pitch_input', states(heard=TWELVE,a=TWELVE,h=SEVEN), ideal_relative_input, ('heard','a','h'),
     'Recover local chromatic address from exact pitch-class input and supplied anchor; not acoustic inference.'),
    ('foreground_membership', states(x=TWELVE,pattern=(0,1),a=TWELVE,h=SEVEN), foreground, ('x','pattern','a','h'),
     'Local chromatic address belongs to seven continents or complementary five oceans, selected by pattern.'),
    ('absolute_chromatic_step', states(absolute=range(48,60),t=(-2,-1,0,1,2),a=TWELVE,h=SEVEN), absolute_step, ('absolute','t','a','h'),
     'Registered absolute movement; no collection needed.'),
    ('guitar_positions', states(p=SEVEN,h=SEVEN,a=TWELVE,k=REG), guitar, ('p','h','a','k'),
     'All matching string/fret pairs, fixed standard tuning, frets 0–12; no fingering optimization.'),
    ('registered_relative_triad', states(p=SEVEN,h=SEVEN,a=TWELVE,k=REG), registered_triad, ('p','h','a','k'),
     'Ordered root-position registered relative triad; fixed construction and root register.'),
]

ARCH = {
    'A_ordinal_star': ('degree_p','degree_q','star_p','star_q','h'),
    'B_point_star': ('p','q','star_p','star_q','h'),
    'C_ordinal_anchor': ('degree_p','degree_q','a','h'),
    'D_point_anchor': ('p','q','a','h'),
}
# A and B share one anchor across two notes, so their two star fields have
# a mathematical dependency. No claim that field count equals bit cost.
MATCHED = [('ascending_local_interval',ascending),('local_triad',triad),
           ('tonic_relative_degree',degree),('absolute_pitch_class',star)]


def audit():
    tasks=[task_audit(*t) for t in TASKS]
    matched={arch:[task_audit(n,PAIR,f,fields,'Same answer contract; complete pair state, matched layouts.')
                   for n,f in MATCHED] for arch,fields in ARCH.items()}
    derived=[task_audit('local_voice_with_register_delta',TASKS[5][1],local_voice,
                        ('p','q','register_delta','a'),'Derived register difference is supplied, not free.'),
             task_audit('cross_voice_with_deltas',TASKS[6][1],cross_voice,
                        ('p','q','register_delta','anchor_delta'),'Both derived differences supplied; acquiring them costs may differ.')]
    all_audits=tasks+[x for seq in matched.values() for x in seq]+derived
    return dict(version='0.79',task_count=len(tasks),matched_audit_count=sum(map(len,matched.values())),
                derived_audit_count=len(derived),tasks=tasks,matched_layouts=matched,derived_views=derived,
                totals=dict(task_domain_rows=sum(t['states'] for t in tasks),
                            profiles=sum(len(t['profiles']) for t in all_audits),
                            field_subset_observations=sum(t['field_subset_observations'] for t in all_audits),
                            collision_witnesses=sum(t['collision_witnesses'] for t in all_audits)),
                scope='Finite exact outputs; no runtime, human performance, or universal minimum field claims.')


def main():
    target=Path(__file__).resolve().parents[1]/'results'/'task_information_v0_79.json'
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(audit(),indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(target)

if __name__=='__main__':
    main()
