"""Synthetic assessment materials, not human observations or a trial registration.
Generate arm-neutral pitch tasks with a balanced directed transition design.
No dependencies outside standard library. Run from the repository root.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import random

BASE = Path(__file__).resolve().parents[1]
LAND = (0, 2, 4, 5, 7, 9, 11)
TASKS = ('interval', 'triad', 'degree', 'transpose')
TRAIN_A = (0, 2, 5, 7)
TRAIN_H = (0, 1, 5)
HOLD_A = tuple(a for a in range(12) if a not in TRAIN_A)
HOLD_H = tuple(h for h in range(7) if h not in TRAIN_H)
NOVELTY = {'practiced_context': (TRAIN_A, TRAIN_H),
           'held_anchor': (HOLD_A, TRAIN_H),
           'held_home': (TRAIN_A, HOLD_H),
           'held_both': (HOLD_A, HOLD_H)}
# C=0 is the scoring convention, not an instructional label requirement.
PROMPTS = {'interval': 'How many ascending chromatic semitone steps from the marked first pitch to the second? Same pitch class means zero.',
           'triad': 'Starting at the marked first pitch, select the three pitch classes in root, diatonic third, diatonic fifth order.',
           'degree': 'Counting the marked home as 1, what is the ascending cyclic collection degree of the marked first pitch?',
           'transpose': 'Transpose the marked first pitch by the supplied signed chromatic increment. Select its resulting pitch class.'}


def oracle(task, s):
    a,h,p,q,t = s
    if task == 'interval': return (LAND[q]-LAND[p])%12
    if task == 'triad': return [(a+LAND[(p+j)%7])%12 for j in (0,2,4)]
    if task == 'degree': return (p-h)%7+1
    if task == 'transpose': return (a+LAND[p]+t)%12
    raise ValueError(task)


def stimulus(task, s):
    a,h,p,q,t = s
    # Neutral collection mask and home shown consistently; no fixed geographical names.
    out = {'collection': sorted((a+d)%12 for d in LAND), 'home': (a+LAND[h])%12,
           'first': (a+LAND[p])%12}
    if task == 'interval': out['second'] = (a+LAND[q])%12
    if task == 'transpose': out['increment'] = t
    return out


def independent_score(task, z):
    # Decode using only the arm-neutral stimulus, without the generating LAND table.
    c = z['collection']; p = z['first']; h = z['home']
    if task == 'interval':
        x = p; n = 0
        while x != z['second']:
            x = (x+1)%12; n += 1
        return n
    if task == 'degree':
        x = h; n = 1
        while x != p:
            x = (x+1)%12
            if x in c: n += 1
        return n
    if task == 'triad':
        walk = sorted(c, key=lambda x:(x-p)%12)
        return [walk[j] for j in (0,2,4)]
    if task == 'transpose':
        x=p; step=1 if z['increment']>=0 else -1
        for _ in range(abs(z['increment'])): x=(x+step)%12
        return x
    raise ValueError(task)


def cycle(rng):
    """Randomized Euler circuit of the complete directed 4-task graph with loops.
    Each of the 16 ordered pairs appears exactly once; first item is unscored lead-in.
    """
    edges={x:list(TASKS) for x in TASKS}
    for e in edges.values(): rng.shuffle(e)
    stack=[rng.choice(TASKS)]; rev=[]
    while stack:
        x=stack[-1]
        if edges[x]: stack.append(edges[x].pop())
        else: rev.append(stack.pop())
    return rev[::-1]


def pool(task, novelty):
    aa,hh=NOVELTY[novelty]
    # Exclude irrelevant degrees of freedom from item identity.
    qs=range(7) if task=='interval' else (0,)
    ts=(-3,-2,-1,1,2,3) if task=='transpose' else (0,)
    return list(product(aa,hh,range(7),qs,ts))


def generate(seed=8301):
    rng=random.Random(seed)
    pools={(n,t):pool(t,n) for n,t in product(NOVELTY,TASKS)}
    for p in pools.values(): rng.shuffle(p)
    serial=0
    def item(task, novelty, role, previous=None):
        nonlocal serial
        s=pools[novelty,task].pop(); z=stimulus(task,s); answer=oracle(task,s)
        assert independent_score(task,z)==answer
        serial+=1
        return {'item_id':f'V83-{serial:04d}', 'task':task, 'novelty':novelty,
                'role':role, 'previous_task':previous,
                'transition':None if previous is None else ('repeat' if previous==task else 'switch'),
                'stimulus':z,'answer':answer, 'semantic_state':list(s)}
    # Training examples: 12 per task, all contexts available during lessons.
    training=[item(t,'practiced_context','practice') for t in TASKS for _ in range(12)]
    # Two parallel candidate forms: counterbalance AB/BA across participants.
    # Forms have no repeated complete prompts. No assertion of equal difficulty.
    forms={}
    for form in ('A','B'):
        blocks=[]
        order=list(NOVELTY); rng.shuffle(order)
        for novelty in order:
            seq=cycle(rng)
            trials=[item(seq[0],novelty,'lead_in')]
            trials.extend(item(t,novelty,'scored',prev) for prev,t in zip(seq,seq[1:]))
            blocks.append({'novelty':novelty,'trials':trials})
        forms[form]=blocks
    return {'status':'synthetic_unpiloted_materials_no_participants','seed':seed,
            'tasks':PROMPTS,'train_anchors':TRAIN_A,'train_homes':TRAIN_H,
            'holdout_anchors':HOLD_A,'holdout_homes':HOLD_H,
            'training_examples':training,'forms':forms}


def audit(bank):
    seen=set(); counts=Counter()
    def check(row):
        z=row['stimulus']; t=row['task']; s=row['semantic_state']
        key=(t,json.dumps(z,sort_keys=True))
        assert key not in seen; seen.add(key)
        assert independent_score(t,z)==row['answer']==oracle(t,s)
        assert stimulus(t,s)==z
        aa,hh=NOVELTY[row['novelty']]; assert s[0] in aa and s[1] in hh
        counts[row['role']]+=1
    for r in bank['training_examples']: check(r)
    for form, blocks in bank['forms'].items():
        assert {b['novelty'] for b in blocks}==set(NOVELTY)
        for b in blocks:
            rows=b['trials']; assert len(rows)==17 and rows[0]['role']=='lead_in'
            assert all(r['novelty']==b['novelty'] for r in rows)
            for r in rows: check(r)
            assert Counter((a['task'],c['task']) for a,c in zip(rows,rows[1:]))==Counter(product(TASKS,repeat=2))
            assert all(c['previous_task']==a['task'] and c['transition']==('repeat' if a['task']==c['task'] else 'switch') for a,c in zip(rows,rows[1:]))
    return {'unique_prompts':len(seen),'practice':counts['practice'],'lead_in':counts['lead_in'],
            'scored':counts['scored'],'forms':len(bank['forms']), 'blocks':sum(map(len,bank['forms'].values())),
            'participants':0}


def main():
    bank=generate(); bank['audit']=audit(bank)
    (BASE/'results/cognitive_assessment_bank_v0_83.json').write_text(json.dumps(bank,indent=2,ensure_ascii=False)+'\n')
    print(bank['audit'])

if __name__=='__main__': main()
