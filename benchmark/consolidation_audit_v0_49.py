"""Reconcile v0.49 evidence against the verified v0.48 source snapshot.
Run from any directory: python benchmark/consolidation_audit_v0_49.py
No dependency beyond Python stdlib. Does not run Lean or change files.
"""
import csv, hashlib, json, re
from collections import Counter, defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PROFILES=('A_fixed','D_fixed','A_best','D_best')

def require(ok, message):
    if not ok: raise ValueError(message)

def audit(root=ROOT):
    root=Path(root); r=root/'results'
    manifest=json.loads((r/'source_manifest_v0_49.json').read_text())
    index=list(csv.DictReader((r/'theorem_inventory_v0_49.csv').open(newline='',encoding='utf-8')))
    counts=Counter(x['module'] for x in index)
    require(len(index)==manifest['recovered_theorems'],'inventory total differs')
    require(len({x['qualified_name'] for x in index})==len(index),'duplicate theorem name')
    for m in manifest['modules']:
        text=(root/m['path']).read_text(encoding='utf-8') # normalize platform line endings
        require(hashlib.sha256(text.encode()).hexdigest()==m['sha256'],f"source differs: {m['path']}")
        require(counts[m['module']]==m['theorems'],'module count differs')
        for x in (x for x in index if x['module']==m['module']):
            line=text.splitlines()[int(x['line'])-1]
            require(bool(re.match(r'^(theorem|lemma)\s+'+re.escape(x['qualified_name'].split('.')[-1])+r'\b',line)),f"index location differs: {x['qualified_name']}")
    root_imports=re.findall(r'^import MusicalCoordinates\.(\S+)',(root/'MusicalCoordinates.lean').read_text(),re.M)
    require(root_imports==manifest['root_imports'],'root import graph differs from v0.48 baseline')
    with (r/'adversarial_audit_v0_48.csv').open(newline='',encoding='utf-8') as f:
        rows=list(csv.DictReader(f))
    groups=defaultdict(dict); keys={'kind','name','profile','total'}
    for row in rows:
        require(row['profile'] in PROFILES,'non-intrinsic profile in principal results')
        require('adapter' not in row and 'legacy_fee' not in row,'historical fee in intrinsic results')
        require(sum(int(v) for k,v in row.items() if k not in keys)==int(row['total']),'row total mismatch')
        p=groups[(row['kind'],row['name'])]; require(row['profile'] not in p,'duplicate profile'); p[row['profile']]=int(row['total'])
    for p in groups.values(): require(set(p)==set(PROFILES),'incomplete matched workload')
    result={}
    for kind in ('all','synthetic','passage','adversarial'):
        selected=[p for (k,_),p in groups.items() if kind=='all' or k==kind]
        sums={p:sum(x[p] for x in selected) for p in PROFILES}
        def compare(a,b):
            d=[x[a]-x[b] for x in selected]
            return {'first_lower':sum(x<0 for x in d),'tie':sum(x==0 for x in d),'second_lower':sum(x>0 for x in d)}
        result[kind]={'workloads':len(selected),'totals':sums,'optimized_source_vs_fixed_target':compare('A_best','D_fixed'),'matched_optimized':compare('A_best','D_best')}
    require(result==json.loads((r/'adversarial_audit_v0_48.json').read_text()),'CSV/JSON totals differ')
    for kind,d in result.items():
        a=d['totals']['A_best']; b=d['totals']['D_best']; d['savings']=a-b; d['reduction_pct']=round(100*(a-b)/a,6) if a else 0
    return {'core_theorems':manifest['core_theorems'],'recovered_theorems':len(index),'audited_source_modules':len(manifest['modules']),'root_imports':len(root_imports),'unaudited_root_modules':len(manifest['root_modules_without_recovered_source']),'intrinsic_rows':len(rows),'results':result}
if __name__=='__main__': print(json.dumps(audit(),indent=2))
