"""Cross-release assessment, from archived/repository CSVs, not a learning experiment.
Run from repository: python benchmark/educational_assessment_v0_67.py --root .
No third-party libraries. Separate ledgers; no pooling of unlike cost units.
"""
import argparse,csv,json,hashlib,re,math
from collections import Counter,defaultdict
from pathlib import Path
from itertools import product,permutations
import intrinsic_assessment_v0_59 as prior

TASKS=('melody','harmony','construction','guitar','staff','modal','editing','description')
CATS=('math','domain','codec','practice','route')
WEIGHTS={'equal':(1,1,1,1,1),'math_expensive':(4,1,4,1,1),'domain_expensive':(1,5,1,1,1),'routing_expensive':(1,1,1,1,5),'practice_free':(1,1,1,0,1),'all_administration_free':(1,1,0,0,0)}
MERGE={'math:abs_out':'math:abs_frame','math:abs_in':'math:abs_frame','math:home_out':'math:home_frame','math:home_in':'math:home_frame','codec:inclusive_out':'codec:inclusive','codec:inclusive_in':'codec:inclusive'}
def check(cond,msg):
    if not cond: raise ValueError(msg)
def rows(root,name): return prior.rows(root,name)
def load(root,name): return prior.load(root,name)
def key(r): return tuple(r[x] for x in ('profile','contract','granularity'))
def group(r): return r['profile'],r['contract']
def coarse(s):
    for a,b in MERGE.items(): s=s.replace(a,b)
    return s
def counts(s):
    c=Counter(x.split(':')[0] for x in s)
    return {k:c[k] for k in CATS}|{'total':len(s)}
def same(row,d): return all(int(row[k])==v for k,v in d.items())
def indexed(data,k):
    out={k(r):r for r in data};check(len(out)==len(data),'duplicate index');return out

def curriculum(root):
    # Reconstruct per-goal expanded sets from the published rule register, not the original census functions.
    rules=defaultdict(dict);deps=defaultdict(dict)
    for r in rows(root,'curriculum_rules_v0_66.csv'):
        g=group(r);name=r['rule'];check(name not in rules[g],'duplicate rule')
        rules[g][name]=set(filter(None,r['goals'].split(';')));deps[g][name]=set(filter(None,r['prerequisites'].split(';')))
    inv=indexed(rows(root,'curriculum_inventory_v0_66.csv'),key)
    sub=indexed(rows(root,'curriculum_subsets_v0_66.csv'),lambda r:(key(r),int(r['mask'])))
    tr=indexed(rows(root,'curriculum_transfer_v0_66.csv'),lambda r:(key(r),r['from_task'],r['to_task']))
    order=indexed(rows(root,'curriculum_orders_v0_66.csv'),key)
    sensitivity=indexed(rows(root,'curriculum_sensitivity_v0_66.csv'),lambda r:(key(r),r['weight']))
    all_counts={}; all_sets={}; order_checks=0
    for g,rg in rules.items():
        for name,ts in rg.items():
            check(ts and ts<=set(TASKS),'invalid goal register')
            for d in deps[g][name]:check(d in rg and ts<=rg[d],'not prerequisite-closed')
        for grain in ('fine','coarse'):
            k=(*g,grain)
            sets=[{(coarse(n) if grain=='coarse' else n) for n,ts in rg.items() if t in ts} for t in TASKS]
            unions=[set().union(*(s for i,s in enumerate(sets) if m>>i&1)) for m in range(256)]
            all_sets[k]=unions; sizes=[len(s) for s in unions];all_counts[k]=sizes
            for m,s in enumerate(unions):check(same(sub[k,m],counts(s)),f'subset {k} {m}')
            d=counts(unions[-1]);separate=sum(map(len,sets));check(same(inv[k],d|{'separate_goal_total':separate,'reused_entries':separate-d['total']}),'inventory')
            for i,j in permutations(range(8),2):check(same(tr[k,TASKS[i],TASKS[j]],{'standalone':len(sets[j]),'reused':len(sets[i]&sets[j]),'new':len(sets[j]-sets[i])}),'transfer')
            # Independent subset dynamic programming: any permutation ends with one last goal.
            low=[0]*256;high=[0]*256
            for m in range(1,256):
                prev=[m^(1<<i) for i in range(8) if m>>i&1]
                low[m]=sizes[m]+min(low[p] for p in prev);high[m]=sizes[m]+max(high[p] for p in prev)
            mean=sum(sizes[m] for m in range(256) if m.bit_count()==4)/math.comb(8,4)
            r=order[k];check(same(r,{'orders':math.factorial(8),'min_cumulative_exposure':low[-1],'max_cumulative_exposure':high[-1]}),'order bounds');check(math.isclose(float(r['mean_first_four']),mean),'order mean');order_checks+=1
            for w,weights in WEIGHTS.items():check(int(sensitivity[k,w]['cost'])==sum(d[c]*a for c,a in zip(CATS,weights)),'weighted curriculum')
    check(len(all_counts)==len(inv)==24 and len(sub)==6144 and len(tr)==1344 and len(sensitivity)==144,'curriculum coverage')
    comparisons=[]
    for contract,grain in product(('local','external'),('fine','coarse')):
        for a,b in [('siloed','native'),('shared','native'),('preselected','native_preselected'),('retained_conventional','native')]:
            x,y=all_counts[a,contract,grain],all_counts[b,contract,grain];delta=[i-j for i,j in zip(x,y)]
            comparisons.append(dict(contract=contract,granularity=grain,baseline=a,comparison=b,full_baseline=x[-1],full_comparison=y[-1],nonempty_subsets=255,comparison_wins=sum(d>0 for d in delta[1:]),ties=sum(d==0 for d in delta[1:]),comparison_losses=sum(d<0 for d in delta[1:]),max_saving=max(delta),max_penalty=max(0,-min(delta))))
    return {'rule_rows':sum(map(len,rules.values())),'inventory_rows':len(inv),'subsets_checked':len(sub),'transfer_rows_checked':len(tr),'order_summary_rows_checked':order_checks,'orderings_covered_by_dp':order_checks*math.factorial(8),'weights_checked':len(sensitivity),'comparisons':comparisons}

def workflow(root):
    rr=rows(root,'workflow_sessions_v0_60.csv');agg=defaultdict(Counter)
    fields=('order','edits','contract','profile'); keys=lambda r:tuple(r[f] for f in fields)
    for r in rr:
        vals={k:int(v) for k,v in r.items() if k not in (*fields,'anchor','home','root','offsets') and v!=''}
        check(vals['arithmetic_total']==sum(vals.get(x+'_arithmetic',0) for x in ('entry','within','between','output','exit')),'workflow cost sum')
        agg[keys(r)].update(vals)
    totals=indexed(rows(root,'workflow_totals_v0_60.csv'),keys)
    check(set(agg)==set(totals),'workflow groups')
    for k,v in agg.items():check(all(int(totals[k].get(f) or 0)==n for f,n in v.items()),'workflow totals')
    relay={k[-1]:dict(v) for k,v in agg.items() if k[:3]==('interleaved','False','local')}
    check(all(v['within_arithmetic']==0 for v in relay.values()),'not a zero local relay')
    return {'sessions':len(rr),'tasks':sum(int(r['tasks']) for r in rr),'aggregate_groups':len(agg),'relay':relay}

def passage(root):
    rr=rows(root,'representative_workflows_v0_65.csv');agg=defaultdict(Counter);peaks=defaultdict(int)
    fields=('conversion_adds','origin_adds','ordinal_adds','ordinal_tests','edit_adds','cache_reads','cache_writes','common_adds','membership_tests','candidate_tests','output_fields','resident_switches','overhead','tasks')
    keys=('conversion_adds','origin_adds','ordinal_adds','ordinal_tests','edit_adds')
    for r in rr:
        check(int(r['overhead'])==sum(int(r[k]) for k in keys),'passage cost sum')
        for kind in (r['kind'],'all'):
            k='/'.join((kind,r['contract'],r['profile']));agg[k].update({f:int(r[f]) for f in fields}|{'sessions':1});peaks[k]=max(peaks[k],int(r['peak_cached_fields']))
    j=load(root,'representative_workloads_v0_65.json')['summary'];check(set(j)==set(agg),'passage groups')
    for k,v in agg.items():check(dict(v)|{'peak_cached_fields':peaks[k]}==j[k],'passage totals')
    weights={'arithmetic':(1,1,1,1,1,0,0,0),'equal_runtime':(1,1,1,1,1,1,1,0),'storage_sensitive':(1,1,1,1,1,1,1,4),'predicate_expensive':(1,1,1,4,1,1,1,0)}
    sk=(*keys,'cache_reads','cache_writes','peak_cached_fields');ss=rows(root,'representative_sensitivity_v0_65.csv')
    for r in ss:
        s=j['/'.join((r['kind'],r['contract'],r['profile']))];check(int(r['score'])==sum(s[k]*w for k,w in zip(sk,weights[r['weight']])),'passage weighted score')
    return {'sessions':len(rr),'tasks':sum(int(r['tasks']) for r in rr),'aggregate_groups':len(j),'weights_checked':len(ss),'summary':j}

def descriptive(root):
    data=rows(root,'descriptive_workflows_v0_64.csv');idx=indexed(data,lambda r:(r['contract'],r['profile']));weights=load(root,'descriptive_knowledge_v0_64.json');keys=weights['resources'];ss=rows(root,'descriptive_sensitivity_v0_64.csv')
    for r in ss:
        x=idx[r['contract'],r['profile']];check(int(r['weighted_cost'])==sum(int(x[k])*int(r['weight_'+k]) for k in keys),'descriptive weight')
    for c in ('local','required_view'):
        for a,b in [('native','conventional_local'),('native_cached','conventional_cached')]:check(all(idx[c,a][k]==idx[c,b][k] for k in keys),'conventional tie')
    return {'profile_contract_rows':len(data),'task_events':sum(int(r['task_events']) for r in data),'weights_checked':len(ss)}

def independent_comparison(root):
    rr=rows(root,'prismriver_context_v0_62.csv');j=load(root,'prismriver_comparison_v0_62.json');hist=Counter(int(r['collection_count']) for r in rr)
    check(len(rr)==4095 and len({int(r['mask']) for r in rr})==4095,'pitch-set census')
    check(dict(sorted(hist.items()))=={int(k):v for k,v in j['context']['histogram'].items()},'context histogram')
    check(sum(v for k,v in hist.items() if k>1)==j['context']['fits_multiple'],'context ambiguity')
    for r in rows(root,'prismriver_frames_v0_62.csv'):
        check(int(r['noncommon_add_sub'])==sum(int(r[k]) for k in ('resident_note_updates','frame_additions','shift_derivations')),'frame cost sum')
    return {'pitch_sets_checked':len(rr),'compatible_sets':len(rr)-hist[0],'ambiguous_compatible_sets':sum(v for k,v in hist.items() if k>1),'scope':j['scope']}

def harmonic(root):
    rr=rows(root,'function_fibres_v0_63.csv');out=defaultdict(Counter)
    for r in rr:
        k=f"{r['buckets']}/{r['length']}";n=int(r['root_sequences']);out[k].update(messages=1,roots=n,ambiguous=int(n>1))
    j=load(root,'harmonic_function_v0_63.json')
    for r in j['compression']:
        x=out[f"{r['buckets']}/{r['length']}"];check(x['roots']==r['root_sequences'] and x['messages']==r['function_messages'] and x['ambiguous']==r['ambiguous_messages'],'function fibres')
    return {'fibre_rows':len(rr),'partitions':dict(out),'mechanism_coverage':dict(Counter(r['coverage'] for r in rows(root,'mechanism_evidence_v0_63.csv')))}

def source_inventory(root,manifest):
    info=prior.audit(root,manifest);check(not info['source_mismatches'],'source hash/import mismatch')
    entries=[]
    for m in manifest['modules']:
        text=(root/m['path']).read_text(encoding='utf-8')
        for match in prior.DECL.finditer(text):
            # regex can start on a blank line; locate name rather than the preceding whitespace
            entries.append(dict(version=m['version'],module=Path(m['path']).stem,declaration=match.group(1),line=text.count('\n',0,match.start(1))+1,source_sha256=m['sha256']))
    check(len(entries)==info['declarations'],'declaration count')
    return info,entries

def audit(root,manifest):
    source,entries=source_inventory(root,manifest)
    return dict(scope='Recovered source and archived numerical ledgers; not direct observation of learners or new Lean compilation.',source=source,workflow=workflow(root),independent_comparison=independent_comparison(root),harmonic=harmonic(root),descriptive=descriptive(root),passage=passage(root),curriculum=curriculum(root)),entries

def write_csv(path,data):
    with path.open('w',newline='',encoding='utf-8') as f:w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path('.'));p.add_argument('--manifest',type=Path);p.add_argument('--out',type=Path);a=p.parse_args()
    m=json.loads((a.manifest or a.root/'results/source_manifest_v0_67.json').read_text());data,entries=audit(a.root,m)
    if a.out:
        a.out.mkdir(parents=True,exist_ok=True);(a.out/'educational_assessment_v0_67.json').write_text(json.dumps(data,indent=2)+'\n');write_csv(a.out/'theorem_inventory_v0_67.csv',entries);write_csv(a.out/'educational_subset_comparison_v0_67.csv',data['curriculum']['comparisons'])
    print(json.dumps({'source':data['source'],'curriculum':data['curriculum'],'workflow_sessions':data['workflow']['sessions'],'passage_sessions':data['passage']['sessions']},indent=2))
if __name__=='__main__':main()
