"""Exact JSON numerical view conversions; simulated proposal risk, NOT an AI evaluation.
Uses v0.65 registered pitch reductions. No score grammar or audio inference claimed.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path
import csv, json
import representative_workloads_v0_65 as corpus65

LAND=(0,2,4,5,7,9,11)
VIEWS=('absolute','collection','tonic','delta')

def canonical_bytes(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode('utf-8')

def records():
    for piece,anchor in product(corpus65.corpus(),range(60,72)):
        shift=anchor-piece['anchor']
        yield dict(id=piece['id'],kind=piece['kind'],anchor=anchor,home=piece['home'],unit=piece['unit'],
                   events=[[d,[p+shift for p in ps]] for d,ps in piece['events']],roots=list(piece['roots']),
                   annotation='analyst-declared context; '+piece['note'])

def encode(rec,view):
    if view not in VIEWS: raise ValueError(view)
    c=Counter()
    a,h=rec['anchor'],rec['home']
    out={k:v for k,v in rec.items() if k!='events'}
    out['view']=view; out['events']=[]
    origin=0 if view in ('absolute','delta') else a if view=='collection' else a+h
    if view=='tonic': c['origin_adds']+=1
    prev=0
    for dur,ps in rec['events']:
        vals=[]
        for p in ps:
            if view=='delta': vals.append(p-prev);prev=p;c['pitch_arithmetic']+=1
            elif view=='absolute':vals.append(p)
            else:vals.append(p-origin);c['pitch_arithmetic']+=1
        out['events'].append([dur,vals])
    return canonical_bytes(out),c

def decode(msg):
    data=json.loads(msg); view=data.pop('view')
    if view not in VIEWS: raise ValueError(view)
    a,h=data['anchor'],data['home'];c=Counter(); prev=0
    origin=0 if view in ('absolute','delta') else a if view=='collection' else a+h
    if view=='tonic':c['origin_adds']+=1
    for event in data['events']:
        for i,v in enumerate(event[1]):
            if view=='delta':prev+=v;event[1][i]=prev;c['pitch_arithmetic']+=1
            elif view!='absolute':event[1][i]=v+origin;c['pitch_arithmetic']+=1
    return data,c

def direct_convert(msg,dst):
    """One-pass offset for absolute/collection/tonic; identity bypass for trusted input."""
    if dst not in VIEWS: raise ValueError(dst)
    data=json.loads(msg); src=data['view']; c=Counter()
    if src==dst:return msg,c
    if 'delta' in (src,dst):
        rec,c1=decode(msg); out,c2=encode(rec,dst);return out,c1+c2
    a,h=data['anchor'],data['home']
    if {src,dst}=={'collection','tonic'}:offset=h if src=='tonic' else -h;c['origin_adds']+=1
    else:
        origin=a+h if 'tonic' in (src,dst) else a
        c['origin_adds']+=int('tonic' in (src,dst))+int(src=='absolute')
        offset=-origin if src=='absolute' else origin
    for event in data['events']:
        event[1]=[p+offset for p in event[1]];c['pitch_arithmetic']+=len(event[1])
    data['view']=dst
    return canonical_bytes(data),c


def project(rec,kind):
    # Keep all non-context fields; no claim that all contexts equally plausible.
    out=dict(rec)
    # Remove contextual prose too: it may name the declared context.
    out.pop('annotation'); out.pop('id'); out.pop('kind')
    if kind=='anchor_hidden':out.pop('anchor')
    elif kind=='home_hidden':out.pop('home')
    elif kind=='both_hidden':out.pop('anchor');out.pop('home')
    else:raise ValueError(kind)
    return out

def candidates(msg):
    return [(a,h) for a,h in product(range(60,72),LAND)
            if ('anchor' not in msg or msg['anchor']==a) and ('home' not in msg or msg['home']==h)]

def score(msg,a,h):
    ps=[p for _,group in msg['events'] for p in group]
    # Toy deterministic heuristic: maximize collection membership, then last pitch=home.
    # Ground truth is a declaration, not a claim about musicological interpretation.
    return sum((p-a)%12 in LAND for p in ps),int((ps[-1]-a)%12==h)

def propose(msg):
    cs=candidates(msg)
    best=max(score(msg,*x) for x in cs)
    tied=[x for x in cs if score(msg,*x)==best]
    return tied[0],len(tied)

def oracle_verifies(proposal,truth):return proposal==truth

def consistency_verifies(proposal,msg):return proposal in candidates(msg)

def conversion_rows():
    for rec,src,dst in product(records(),VIEWS,VIEWS):
        inp,_=encode(rec,src); decoded,c1=decode(inp);out,c2=encode(decoded,dst);recovered,_=decode(out)
        assert canonical_bytes(rec)==canonical_bytes(recovered)
        assert out==encode(rec,dst)[0]
        # Matched identity bypass (already exact source view), no parse or encode required
        # when the input is trusted canonical output and no validation is demanded.
        c=c1+c2
        direct,dc=direct_convert(inp,dst)
        assert direct==out
        yield dict(piece=rec['id'],kind=rec['kind'],anchor=rec['anchor'],source=src,target=dst,
                   pitches=sum(len(ps) for _,ps in rec['events']),input_bytes=len(inp),output_bytes=len(out),
                   pitch_arithmetic=c['pitch_arithmetic'],origin_adds=c['origin_adds'],
                   direct_pitch_arithmetic=dc['pitch_arithmetic'],direct_origin_adds=dc['origin_adds'],exact=1)

def ambiguity_rows():
    for rec,kind in product(records(),('anchor_hidden','home_hidden','both_hidden')):
        msg=project(rec,kind);cs=candidates(msg);truth=(rec['anchor'],rec['home']);guess,ties=propose(msg)
        assert truth in cs
        # Inject ALL candidates, including incorrect but consistent proposals.
        oracle=sum(oracle_verifies(x,truth) for x in cs)
        consistent=sum(consistency_verifies(x,msg) for x in cs)
        assert oracle==1 and consistent==len(cs)
        yield dict(piece=rec['id'],kind=kind,anchor=truth[0],home=truth[1],candidate_count=len(cs),
                   best_score_ties=ties,heuristic_correct=int(guess==truth),oracle_accepts=oracle,
                   consistency_accepts=consistent,wrong_consistent=consistent-oracle)

def assist_cost(proposal,verify,err,detect,repair,loss):
    """Conditional detection among incorrect proposals. Detected mistakes repaired perfectly.
    Verification is paid every proposal. Loss is an assumed expected consequence, not a substitute for accuracy.
    """
    if not (0<=err<=1 and 0<=detect<=1):raise ValueError('probability outside [0,1]')
    missed=err*(1-detect); corrected=err*detect
    return proposal+verify+corrected*repair+missed*loss,missed,corrected

def scenario_rows():
    # Fully resolvable context with authoritative source available. Human baseline exact by assumption.
    # A deterministic converter is available for complete data; AI proposal is only relevant to interpretation/extraction.
    for err,detect,verify,repair,loss,repeat,unique,setup in product(
        (F(0),F(1,20),F(1,5),F(1,2)),(F(0),F(1,2),F(1)),(F(1),F(4)),(F(3),F(10)),
        (F(0),F(20),F(100)),(1,5,20),(1,8),(F(0),F(20))):
        expected,missed,corrected=assist_cost(F(1),verify,err,detect,repair,loss)
        human=unique*repeat*F(8); assisted=setup+unique*repeat*expected
        # Reuse one verified conversion per unique immutable version, with a lookup per delivery.
        cached_human=unique*F(8)+unique*repeat*F(1,4)
        cached_assisted=setup+unique*expected+unique*repeat*F(1,4)
        # Errors cached across deliveries: assess loss per delivery (linear expectation).
        # Replace single-use loss already included in expected by repeat loss for each wrong cached object.
        cached_assisted+=unique*(repeat-1)*missed*loss
        # Separate deterministic exact workload comparison; not asserted feasible for ambiguous extraction.
        exact=setup+unique*F(2)+unique*repeat*F(1,4)
        assert corrected+missed==err
        yield dict(error=err,detection=detect,verification=verify,repair=repair,loss=loss,repeats=repeat,unique_versions=unique,setup=setup,
                   missed_rate=missed,corrected_rate=corrected,human=human,assisted=assisted,
                   cached_human=cached_human,cached_assisted=cached_assisted,exact_complete_data=exact,
                   expected_bad_deliveries=unique*repeat*missed,expected_bad_cached_versions=unique*missed,
                   same_zero_error=int(missed==0),direct_outcome='assist' if assisted<human else 'human' if assisted>human else 'tie',
                   cached_outcome='assist' if cached_assisted<cached_human else 'human' if cached_assisted>cached_human else 'tie')

def incremental_bridge_benefit(stay_old,stay_new,adopt_old,adopt_new):
    return (adopt_old-adopt_new)-(stay_old-stay_new)

def save_csv(path,rows):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def generate(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    conv=list(conversion_rows()); amb=list(ambiguity_rows()); econ=list(scenario_rows())
    for name,rows in [('conversion',conv),('ambiguity',amb),('economics',econ)]:save_csv(out/f'translation_{name}_v0_72.csv',rows)
    summary={'records':len(list(records())),'conversions':len(conv),'exact':sum(r['exact'] for r in conv),
        'conversion_by_pair':[], 'ambiguity':{},'economic_scenarios':len(econ),'economics':{}}
    for s,t in product(VIEWS,VIEWS):
        rs=[r for r in conv if r['source']==s and r['target']==t]
        summary['conversion_by_pair'].append(dict(source=s,target=t,records=len(rs),pitch_arithmetic=sum(r['pitch_arithmetic'] for r in rs),origin_adds=sum(r['origin_adds'] for r in rs),input_bytes=sum(r['input_bytes'] for r in rs),output_bytes=sum(r['output_bytes'] for r in rs),direct_pitch_arithmetic=sum(r['direct_pitch_arithmetic'] for r in rs),direct_origin_adds=sum(r['direct_origin_adds'] for r in rs)))
    for k in ('anchor_hidden','home_hidden','both_hidden'):
        rs=[r for r in amb if r['kind']==k]
        summary['ambiguity'][k]={key:sum(r[key] for r in rs) for key in ('candidate_count','heuristic_correct','oracle_accepts','consistency_accepts','wrong_consistent','best_score_ties')};summary['ambiguity'][k]['records']=len(rs)
    for k in ('direct_outcome','cached_outcome'):
        summary['economics'][k]=dict(Counter(r[k] for r in econ))
        summary['economics'][k+'_zero_error']=dict(Counter(r[k] for r in econ if r['same_zero_error']))
    summary['economics']['zero_error_scenarios']=sum(r['same_zero_error'] for r in econ)
    (out/'translation_summary_v0_72.json').write_text(json.dumps(summary,indent=2)+'\n')
    return summary

if __name__=='__main__':
    print(json.dumps(generate(Path(__file__).resolve().parents[1]/'results'),indent=2))
