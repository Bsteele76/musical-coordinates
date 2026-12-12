"""Optional historical adoption scenario, NOT intrinsic efficiency evidence."""
import csv, json
from pathlib import Path
import adversarial_audit_v0_48 as m

def census(native_rows=None):
    if native_rows is None: native_rows=m.census()
    idx={(r['kind'],r['name'],r['profile']):r['total'] for r in native_rows}
    rows=[]
    for kind,name,a,s,home,es in m.cases():
        old=idx[kind,name,'A_best']; new=idx[kind,name,'D_best']
        fee=sum(len(e.values) for e in es if e.kind=='group')
        rows.append(dict(kind=kind,name=name,source_native=old,target_native=new,legacy_fee=fee,target_with_legacy_fee=new+fee))
    return rows

def summarize(rows):
    return dict(scope='asymmetric legacy input; excluded from intrinsic comparison',workloads=len(rows),source_native=sum(r['source_native'] for r in rows),target_native=sum(r['target_native'] for r in rows),legacy_fee=sum(r['legacy_fee'] for r in rows),target_with_legacy_fee=sum(r['target_with_legacy_fee'] for r in rows),target_wins=sum(r['target_with_legacy_fee']<r['source_native'] for r in rows),ties=sum(r['target_with_legacy_fee']==r['source_native'] for r in rows),target_losses=sum(r['target_with_legacy_fee']>r['source_native'] for r in rows))

if __name__=='__main__':
    rows=census(); stats=summarize(rows)
    out=Path(__file__).resolve().parents[1]/'results'/'adoption_appendix'; out.mkdir(parents=True,exist_ok=True)
    with (out/'legacy_input_v0_48.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (out/'legacy_input_v0_48.json').write_text(json.dumps(stats,indent=2)+'\n'); print(json.dumps(stats,indent=2))
