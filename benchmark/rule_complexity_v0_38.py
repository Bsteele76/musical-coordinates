"""Matched-information census for regular forward triads and sevenths.
All profiles receive the same collection and modal-home header once per section.
No claims about universal human learning difficulty or global code optimality.
"""
from __future__ import annotations
from itertools import product
from collections import Counter
from pathlib import Path
import csv, json

from chromatic_registered_v0_37 import Frame, lift, parse, LETTERS

LAND=(0,2,4,5,7,9,11)
PITCH_NAMES=('C','C#','D','D#','E','F','F#','G','G#','A','A#','B')
ROMANS=('I','II','III','IV','V','VI','VII')
# These are explicit ASCII dialects, not claims about every historical symbol.
TEMPLATES={'maj':(0,4,7),'min':(0,3,7),'dim':(0,3,6),
           'maj7':(0,4,7,11),'min7':(0,3,7,10),
           'dom7':(0,4,7,10),'halfDim7':(0,3,6,10)}
ABS_SUFFIX={'maj':'','min':'m','dim':'dim','maj7':'maj7','min7':'m7','dom7':'7','halfDim7':'m7b5'}
ROMAN_SUFFIX={'maj':('upper',''),'min':('lower',''),'dim':('lower','o'),
              'maj7':('upper','maj7'),'min7':('lower','7'),'dom7':('upper','7'),'halfDim7':('lower','7b5')}
PROFILES=('coordinate','fixed_numeric','home_numeric','absolute_symbol','home_roman','fixed_roman','absolute_stack')


def signature(root,jumps):
    return tuple(lift(root+2*k)-lift(root) for k in range(jumps+1))


def quality(root,jumps):
    sig=signature(root,jumps)
    return next(q for q,t in TEMPLATES.items() if t==sig)


def root_pc(clock,root):return (clock-4+LAND[root])%12

def home_degree(root,home):return (root-(home-1))%7

def suffix(j):return '' if j==2 else '3'

def roman(degree,q):
    case,ending=ROMAN_SUFFIX[q]; base=ROMANS[degree]
    return (base if case=='upper' else base.lower())+ending


def encode(profile,clock,home,root,jumps):
    if profile=='coordinate':return LETTERS[root]+suffix(jumps)
    if profile=='fixed_numeric':return str(root+1)+suffix(jumps)
    if profile=='home_numeric':return str(home_degree(root,home)+1)+suffix(jumps)
    if profile=='absolute_stack':return PITCH_NAMES[root_pc(clock,root)]+suffix(jumps)
    q=quality(root,jumps)
    if profile=='absolute_symbol':return PITCH_NAMES[root_pc(clock,root)]+ABS_SUFFIX[q]
    if profile=='home_roman':return roman(home_degree(root,home),q)
    if profile=='fixed_roman':return roman(root,q)
    raise ValueError(profile)


def root_from_pc(clock,pc):
    return LAND.index((pc-clock+4)%12)


def read_pc(token):
    # longest-first, so C# is not read as C
    p=next((p for p in sorted(PITCH_NAMES,key=len,reverse=True) if token.startswith(p)),None)
    if p is None:raise ValueError(token)
    return PITCH_NAMES.index(p),token[len(p):]


def decode(profile,clock,home,token):
    """Returns fixed root and pitch classes; rejects inconsistent templates.
    This deliberately does NOT return source edit history or exact voicing.
    """
    if profile=='coordinate':
        frame=Frame(clock,home,48+clock-4)
        parsed=parse(token)
        return parsed.root,frozenset(p%12 for p in parsed.pitches(frame))
    if profile in ('fixed_numeric','home_numeric','absolute_stack'):
        if profile=='absolute_stack':
            pc,ending=read_pc(token); root=root_from_pc(clock,pc)
        else:
            degree=int(token[0])-1; ending=token[1:]
            if not 0<=degree<7:raise ValueError(token)
            root=(degree+home-1)%7 if profile=='home_numeric' else degree
        j={'':2,'3':3}[ending]
        # independent map walk: no template lookup or v0.37 construction parser
        return root,frozenset((clock-4+LAND[(root+2*k)%7])%12 for k in range(j+1))
    if profile=='absolute_symbol':
        pc,ending=read_pc(token);root=root_from_pc(clock,pc)
        q=next(q for q,s in ABS_SUFFIX.items() if ending==s)
    elif profile in ('home_roman','fixed_roman'):
        matches=[(d,q) for d,q in product(range(7),TEMPLATES) if roman(d,q)==token]
        if len(matches)!=1:raise ValueError(token)
        d,q=matches[0];root=(d+home-1)%7 if profile=='home_roman' else d
        pc=root_pc(clock,root)
    else:raise ValueError(profile)
    pitches=frozenset((pc+x)%12 for x in TEMPLATES[q])
    # Validate same diatonic regular-stack workload, but use templates to decode.
    if q!=quality(root,len(TEMPLATES[q])-1):raise ValueError('inconsistent quality')
    return root,pitches


def rows():
    for clock,home,root,j in product(range(1,13),range(1,8),range(7),(2,3)):
        for profile in PROFILES:
            token=encode(profile,clock,home,root,j)
            yield dict(clock=clock,home=home,root=root+1,jumps=j,quality=quality(root,j),profile=profile,token=token,characters=len(token))


def absolute_context_census():
    """Recover compatible collections/homes from an absolute token only,
    conditional on this restricted diatonic regular-stack workload."""
    matches={}
    for c,h,r,j in product(range(1,13),range(1,8),range(7),(2,3)):
        t=encode('absolute_symbol',c,h,r,j)
        matches.setdefault(t,set()).add((c,h,r+1))
    histogram=Counter(len({c for c,h,r in contexts}) for contexts in matches.values())
    return {'unique_tokens':len(matches),'tokens_by_compatible_collection_count':dict(sorted(histogram.items())),
            'examples':{t:{'collections':sorted({c for c,h,r in matches[t]}),
                           'homes':sorted({h for c,h,r in matches[t]}),
                           'compatible_contexts':len(matches[t])} for t in ('G','G7','Am','Bm7b5')}}


def analyze():
    data=list(rows()); lengths=Counter(); by_family=Counter(); trans=Counter(); rehome=Counter();
    # One header and 14 tokens per section. Count all spaces; no trailing newline.
    context_characters=sum(len(f'{clock}:{home}')+14 for clock,home in product(range(1,13),range(1,8)))
    for row in data:
        profile=row['profile'];clock=row['clock'];home=row['home'];root=row['root']-1;j=row['jumps'];token=row['token']
        lengths[profile]+=len(token);by_family[(profile,j)]+=len(token)
        for delta in range(1,12):
            t=encode(profile,(clock-1+delta)%12+1,home,root,j)
            trans[profile]+=t!=token
        for new_home in range(1,8):
            if new_home!=home:rehome[profile]+=encode(profile,clock,new_home,root,j)!=token
    return {'contexts':84,'chords_per_context':14,'events_per_profile':1176,
            'roundtrips':len(data),'shared_header_and_separator_characters':context_characters,
            'transposition_opportunities_per_profile':1176*11,'home_change_opportunities_per_profile':1176*6,
            'profiles':{p:{'token_characters':lengths[p],'total_characters':lengths[p]+context_characters,
                           'triad_characters':by_family[p,2],'seventh_characters':by_family[p,3],
                           'transposition_token_changes':trans[p],'home_token_changes':rehome[p]} for p in PROFILES},
            'absolute_context_census':absolute_context_census(),
            'quality_template_inventory':{'triad_rows':3,'seventh_rows':4,'nonzero_interval_entries':sum(len(t)-1 for t in TEMPLATES.values()),'root_family_assignments':14},
            'regular_stack_inventory':{'stack_operation_schemas':1,'family_jump_parameters':2,'shared_landscape_entries':7}}


def write_results(directory):
    directory=Path(directory);directory.mkdir(parents=True,exist_ok=True)
    data=list(rows());f=directory/'rule_complexity_v0_38.csv'
    with f.open('w',newline='') as out:
        w=csv.DictWriter(out,fieldnames=data[0]);w.writeheader();w.writerows(data)
    summary=analyze();(directory/'rule_complexity_v0_38.json').write_text(json.dumps(summary,indent=2)+'\n')
    return summary

if __name__=='__main__':print(json.dumps(write_results(Path(__file__).resolve().parents[1]/'results'),indent=2))
