"""Cross-release ledger audit and illustrative stakeholder reconciliation.
Run python benchmark/economic_assessment_v0_75.py from repository root.
No external packages; no empirical estimates; no pooling of earlier scenario grids.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse, csv, json

def check(condition, label):
    if not condition: raise ValueError(label)
def annuity(n,r): return sum((1+r)**(-t) for t in range(1,n+1))
def outcome(n): return 'adopt' if n>0 else 'stay' if n<0 else 'tie'
def rows(root,name):
    with (root/'results'/name).open(newline='',encoding='utf-8') as f: return list(csv.DictReader(f))
def eq(row,key,value): check(F(row[key])==value, f'{key}: {row[key]} != {value}')
def audit(root):
    out={}
    def get(name,count):
        data=rows(root,name);check(len(data)==count,name);return data
    def tally(data,key='outcome'): return dict(Counter(x[key] for x in data))
    data=get('migration_scenarios_v0_69.csv',1296)
    for x in data:
        n=int(x['months']);r=F(x['monthly_discount']);m=F(x['migration']);s=F(x['mature_savings']);c=F(x['extra_compatibility']);p=x['pattern']; bal=[-m]; parts=[F(0)]*4
        for t in range(1,n+1):
            g=s/2 if p=='ramp' and t<=6 else s
            ext=c+(8 if p=='late_burden' and t>n//2 else 0);u=2 if p=='ramp' and t<=6 else 0
            w=(1+r)**(-t); inc=[min(g,8),max(g-8,0),-ext,-u]
            parts=[a+w*b for a,b in zip(parts,inc)];bal.append(bal[-1]+w*sum(inc))
        for k,v in zip(('pv_switching','pv_other','pv_compatibility','pv_maintenance'),parts):eq(x,k,v)
        eq(x,'pv_common',0);eq(x,'initial_delta',m);eq(x,'stay_pv',35*annuity(n,r));eq(x,'adopt_pv',F(x['stay_pv'])-bal[-1]);eq(x,'net_exact',bal[-1]);check(x['outcome']==outcome(bal[-1]),'migration outcome')
        first=next((i for i,v in enumerate(bal) if v>=0),None);last=max((i for i,v in enumerate(bal) if v<0),default=-1)+1
        check(x['first_payback']==('' if first is None else str(first)) and x['sustained_payback']==('' if last>n else str(last)),'payback')
    out['v0.69']={'rows':len(data),'outcomes':tally(data),'positive_initial_reversals':sum(F(x['migration'])>0 and x['first_payback']!='' and F(x['net_exact'])<0 for x in data)}
    data=get('network_scenarios_v0_70.csv',2160)
    policies={
        'isolated':((0,0),(0,0),(0,0),(0,0)),
        'partial':((F(3,4),1),(F(3,4),1),(F(1,2),F(1,2)),(F(1,2),F(1,2))),
        'perfect_costly':((1,3),(1,3),(1,2),(1,2)),
        'perfect_cheap':((1,F(1,2)),(1,F(1,2)),(1,F(1,4)),(1,F(1,4))),
        'asymmetric':((F(9,10),F(3,4)),(F(1,2),F(1,2)),(F(3,4),F(1,2)),(F(1,4),F(1,4))),
        'perfect_free':((1,0),(1,0),(1,0),(1,0))}
    for x in data:
        ad,sd,ar,sr=policies[x['policy']]; ps,zs=F(x['p']),F(x['z']); asp=ssp=alo=slo=ab=sb=F(0)
        for label,share,value,aa,ss in [('direct',ps,6,ad,sd),('resource',zs,4,ar,sr)]:
            aq,ac=aa;sq,sc=ss;access_a=share+(1-share)*aq;access_s=1-share+share*sq
            eq(x,label+'_adopt_access',access_a);eq(x,label+'_stay_access',access_s)
            asp+=(1-share)*ac;ssp+=share*sc;alo+=(1-access_a)*value;slo+=(1-access_s)*value;ab+=ac+(1-aq)*value;sb+=sc+(1-sq)*value
        for k,v in [('adopt_spend',asp),('stay_spend',ssp),('adopt_loss',alo),('stay_loss',slo),('adopt_full_cross_burden',ab),('stay_full_cross_burden',sb)]:eq(x,k,v)
        a=annuity(int(x['horizon']),F(x['rate']));p=F(x['adopt_spend'])+F(x['adopt_loss'])-F(x['stay_spend'])-F(x['stay_loss']);g=F(x['gain']);u=F(x['upkeep']);m=F(x['migration']);s=a*(20+g+F(x['stay_spend'])+F(x['stay_loss']));b=m+a*(20+u+F(x['adopt_spend'])+F(x['adopt_loss']));
        for k,v in [('annuity',a),('network_penalty',p),('net_flow',g-u-p),('stay_pv',s),('adopt_pv',b),('net',s-b)]:eq(x,k,v)
        check(x['outcome']==outcome(s-b),'network outcome')
    out['v0.70']={'rows':len(data),'outcomes':tally(data),'zero_native_by_policy':{p:tally([x for x in data if x['policy']==p and F(x['p'])==F(x['z'])==0]) for p in sorted({x['policy'] for x in data})}}
    data=get('cohort_scenarios_v0_71.csv',11520)
    for x in data:
        a=annuity(int(x['months']),F(x['monthly_discount']));m=F(x['adopt_cost'])+F(x['setup'])-F(x['stay_cost']);s=F(x['stay_cost'])+a*F(x['gain']);b=F(x['adopt_cost'])+F(x['setup'])+a*F(x['compatibility']);
        for k,v in [('initial_delta',m),('stay_pv',s),('adopt_pv',b),('net',s-b),('required_net_flow',m/a)]:eq(x,k,v)
        check(x['outcome']==outcome(s-b),'cohort outcome')
    subsets=get('cohort_prior_subsets_v0_71.csv',6144)
    for x in subsets:
        for side in ('stay','adopt'):eq(x,side,F(x[side+'_new'])+F(x[side+'_reused']))
        eq(x,'initial_learning_delta',F(x['adopt_cost'])-F(x['stay_cost']))
    out['v0.71']={'rows':len(data),'outcomes':tally(data),'subset_count_reconciliations':len(subsets),'matched_beginner_local':{k:subsets[0][k] for k in ('comparison','contract','grain','stay_new','adopt_new')}}
    data=get('translation_economics_v0_72.csv',1728)
    for x in data:
        e,d,v,r,l,n,u,m=(F(x[k]) for k in ('error','detection','verification','repair','loss','repeats','unique_versions','setup')); miss=e*(1-d);fix=e*d; work=1+v+fix*r; delivery=miss*l
        vals={'missed_rate':miss,'corrected_rate':fix,'human':8*u*n,'assisted':m+u*n*(work+delivery),'cached_human':8*u+u*n/4,'cached_assisted':m+u*work+u*n*(delivery+F(1,4)),'expected_bad_deliveries':u*n*miss,'expected_bad_cached_versions':u*miss,'same_zero_error':int(miss==0),'exact_complete_data':m+2*u+u*n/4}
        for k,y in vals.items():eq(x,k,y)
        for prefix,key in [('', 'direct_outcome'),('cached_','cached_outcome')]:
            sign=outcome(vals[prefix+'human']-vals[prefix+'assisted']);check(x[key]=={'adopt':'assist','stay':'human','tie':'tie'}[sign],key)
    exact=[x for x in data if x['same_zero_error']=='1']; conv=get('translation_conversion_v0_72.csv',1536); amb=get('translation_ambiguity_v0_72.csv',288)
    check(all(x['exact']=='1' for x in conv),'conversion flag')
    for x in amb:eq(x,'wrong_consistent',F(x['consistency_accepts'])-F(x['oracle_accepts']))
    out['v0.72']={'rows':len(data),'direct':tally(data,'direct_outcome'),'cached':tally(data,'cached_outcome'),'zero_error_rows':len(exact),'zero_error_direct':tally(exact,'direct_outcome'),'zero_error_cached':tally(exact,'cached_outcome'),'conversion_rows':len(conv),'reference_ops':sum(int(x['pitch_arithmetic'])+int(x['origin_adds']) for x in conv),'direct_ops':sum(int(x['direct_pitch_arithmetic'])+int(x['direct_origin_adds']) for x in conv),'ambiguity_candidates':sum(int(x['candidate_count']) for x in amb),'wrong_consistent':sum(int(x['wrong_consistent']) for x in amb)}
    data=get('technology_economics_v0_73.csv',324)
    for x in data:
        n,r,s,a,m=(F(x[k]) for k in ('apps','reuse','old_units','new_units','extra_setup'));f=1+(n-1)*(1-r)
        for k,v in [('stay',s*f),('adopt',a*f+m),('increment',(s-a)*f-m)]:eq(x,k,v)
        check(x['outcome']==outcome((s-a)*f-m),'technology outcome')
    wf=get('technology_workflows_v0_73.csv',29880);ext=get('technology_extension_v0_73.csv',4980)
    check(all(x['exact']=='True' for x in wf) and all(x['named_exact']==x['typed_exact']=='True' for x in ext),'technology exact flags')
    sums=defaultdict(int)
    for x in wf:sums[x['profile']+'_'+x['contract']]+=sum(int(x[k]) for k in ('ordinal_arithmetic','sign_predicates','frame_arithmetic'))
    out['v0.73']={'rows':len(data),'outcomes':tally(data),'workflow_rows':len(wf),'stages':sum(int(x['stages']) for x in wf),'extension_rows':len(ext),'adapter_operations':dict(sums)}
    data=get('staged_migration_paths_v0_74.csv',2592); groups=defaultdict(dict);counts=defaultdict(Counter)
    state={'legacy':0,'ordinal':1,'frames':2,'both':3}; schedules={'balanced':(4,4,0),'ordinal_expensive':(8,2,0),'bundle':(5,5,4)}
    for x in data:
        p=x['policy']; g=groups[x['id']];check(p not in g,'duplicate policy')
        if x['feasible']=='False':g[p]=None;counts[p]['infeasible']+=1;continue
        path=[state[i] for i in x['path'].split(' > ')];n=int(x['horizon']);r=F(x['rate']);check(len(path)==n and state[x['end_state']]==path[-1],'path metadata');pairs=list(zip([0]+path,path));check(sum(a!=b for a,b in pairs)==int(x['switches']),'switches');mono=all(a&b==a for a,b in pairs)
        check({'stay':all(b==0 for b in path),'immediate':all(b==3 for b in path),'deferred':mono and all(b in (0,3) for b in path),'monotone':mono,'single_step':mono and all((b^a).bit_count()<=1 for a,b in pairs),'reversible':True}[p],'policy path')
        vals={k:F(0) for k in ('setup','intrinsic','synergy_pv','compatibility','hybrid_pv')};c1,c2,discount=schedules[x['cost']]
        for t,(a,b) in enumerate(pairs):
            add=b&~a;remove=a&~b;cost=c1*bool(add&1)+c2*bool(add&2)-discount*(add==3)+remove.bit_count();check(x['budget']=='unlimited' or cost<=int(x['budget']),'budget')
            w=(1+r)**(-t-1);cross={'stable':1,'improving':5 if t<n//2 else 0,'worsening':0 if t<n//2 else 8}[x['pattern']]
            vals['setup']+=cost*(1+r)**(-t);vals['intrinsic']+=w*(4*bool(b&1)+3*bool(b&2));vals['synergy_pv']+=w*int(x['synergy'])*(b==3);vals['compatibility']+=w*cross*b.bit_count();vals['hybrid_pv']+=w*int(x['hybrid'])*(b in (1,2))
        for k,v in vals.items():eq(x,k,v)
        eq(x,'baseline',30*annuity(n,r));net=F(x['net']);eq(x,'net',F(x['baseline'])-F(x['adopt']));eq(x,'net',F(x['intrinsic'])+F(x['synergy_pv'])-F(x['compatibility'])-F(x['hybrid_pv'])-F(x['setup']));g[p]=net;counts[p][outcome(net)]+=1
    check(len(groups)==432 and all(len(g)==6 for g in groups.values()),'staged coverage')
    for g in groups.values():check(g['reversible']>=g['monotone']>=g['deferred']>=g['stay']==0 and g['monotone']>=g['single_step'],'policy inclusion')
    out['v0.74']={'rows':len(data),'scenarios':len(groups),'policy_outcomes':{k:dict(v) for k,v in counts.items()},'flexible_better':sum(g['monotone']>g['deferred'] for g in groups.values()),'reversible_better':sum(g['reversible']>g['monotone'] for g in groups.values()),'mandatory_worse':sum(g['single_step']<g['deferred'] for g in groups.values())}
    return out

# Each resource line has one owner and one ID, even if it could be attributed to
# several mechanisms. Fees are transfers inside this closed modeled group.
PEOPLE=('musician','educator','developer')
def ledger(lines,transfers):
    costs={p:F(0) for p in PEOPLE};seen=set()
    for event,owner,value in lines:
        check(event not in seen,'duplicate resource event');seen.add(event);check(owner in costs and value>=0,'invalid resource cost');costs[owner]+=F(value)
    resource=sum(costs.values());
    for event,payer,receiver,value in transfers:
        check(event not in seen,'duplicate transfer event');seen.add(event);check(payer in costs and receiver in costs and payer!=receiver and value>=0,'invalid transfer');costs[payer]+=F(value);costs[receiver]-=F(value)
    check(sum(costs.values())==resource,'transfer reconciliation')
    return costs,resource

def integrated(cohort,bridge,reuse,fee,n,r):
    # Illustrative one musician, one educator, one developer. Acquisition entries
    # assigned a common hypothetical unit; no empirical cost conversion.
    ls,la={'beginner':(33,30),'experienced_semantic':(0,0),'experienced_domain':(0,13)}[cohort]
    # Cross-standard burdens include translation and foregone opportunities once.
    network={'isolated':F(10),'cheap':F(3,4),'free':F(0)}[bridge]
    a=annuity(n,r);factor=1+19*(1-reuse)
    stay=[('learning','musician',ls),('internal_switching','musician',4*a),('other_intrinsic','musician',2*a),('instruction_prep','educator',3*a),('engineering','developer',12*factor)]
    adopt=[('learning','musician',la),('transition','musician',4),('internal_switching','musician',1*a),('other_intrinsic','musician',1*a),('network','musician',network*a),('instruction_prep','educator',2*a),('education_setup','educator',2),('engineering','developer',4*factor),('engineering_setup','developer',10)]
    s,rs=ledger(stay,[]);b,rb=ledger(adopt,[('license','musician','developer',fee*a)])
    benefits={p:s[p]-b[p] for p in PEOPLE}; total=rs-rb
    check(sum(benefits.values())==total,'stakeholder benefits');check(total==ls-la-4+a*(4-network)+a-2+8*factor-10,'incremental bridge')
    return {'cohort':cohort,'bridge':bridge,'reuse':reuse,'fee':fee,'periods':n,'rate':r,'musician':benefits['musician'],'educator':benefits['educator'],'developer':benefits['developer'],'group':total,'stay_nontransfer_cost_pv':rs,'adopt_nontransfer_cost_pv':rb,'private_outcome':outcome(benefits['musician']),'group_outcome':outcome(total)}

def census():
    return [integrated(*p) for p in product(('beginner','experienced_semantic','experienced_domain'),('isolated','cheap','free'),(F(0),F(1,2),F(1)),(F(0),F(3)),(12,60),(F(0),F(1,100)))]
def write_csv(path,data):
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--out',type=Path);args=p.parse_args();root=args.root;out=args.out or root/'results';out.mkdir(parents=True,exist_ok=True)
    result=audit(root);data=census();result['integrated']={'rows':len(data),'private':dict(Counter(x['private_outcome'] for x in data)),'group':dict(Counter(x['group_outcome'] for x in data)),'joint':dict(Counter(x['private_outcome']+'_'+x['group_outcome'] for x in data))}
    write_csv(out/'economic_stakeholders_v0_75.csv',data);(out/'economic_assessment_v0_75.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__': main()
