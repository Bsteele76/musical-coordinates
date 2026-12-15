"""Static release integrity audit; not accessibility certification or educational evidence."""
import json, sys, unittest
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
ROOT=Path(__file__).resolve().parents[1]/'docs'
class Page(HTMLParser):
    def __init__(self,p):
        super().__init__(); self.ids=[]; self.refs=[]; self.feed(p.read_text(encoding='utf-8'))
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if t in ('a','link','script','iframe','img'):
            v=a.get('href',a.get('src'))
            if v:self.refs.append(v)
def audit():
    pages={p:Page(p) for p in sorted(ROOT.rglob('*.html'))}
    result={'html_pages':len(pages),'local_references':0,'html_fragments':0,'external_or_nonlocal_skipped':0,'missing':[],'bad_fragments':[],'duplicate_ids':[]}
    for p,pg in pages.items():
        result['duplicate_ids'] += [[str(p.relative_to(ROOT)),i] for i,n in Counter(pg.ids).items() if n>1]
        for ref in pg.refs:
            u=urlsplit(ref)
            if u.scheme or u.netloc:
                result['external_or_nonlocal_skipped']+=1;continue
            result['local_references']+=1
            target=(p.parent/unquote(u.path)).resolve() if u.path else p
            if target.is_dir():target=target/'index.html'
            if not target.is_file():result['missing'].append([str(p.relative_to(ROOT)),ref]);continue
            if u.fragment and target in pages:
                result['html_fragments']+=1
                if unquote(u.fragment) not in pages[target].ids:result['bad_fragments'].append([str(p.relative_to(ROOT)),ref])
    return result
class ReleaseAudit(unittest.TestCase):
    def test_static_reference_integrity(self):
        r=audit();self.assertGreaterEqual(r['html_pages'],57)
        for key in ['missing','bad_fragments','duplicate_ids']:self.assertEqual(r[key],[],key)
    def test_four_audience_routes(self):
        for p,prefix in [(ROOT/'index.html','research/'),(ROOT/'research/index.html','')]:
            refs=Page(p).refs
            for v in ['v095/#journey','v095/','v091/','v091/review.html','v099/','v098/','v089/','v090/']:
                self.assertIn(prefix+v,refs)
    def test_workspace_jump_targets(self):
        pg=Page(ROOT/'research/v095/index.html')
        for id in ['workspace-main','journey','visual-views','landscape','activity','further-study']:
            self.assertIn(id,pg.ids);self.assertIn('#'+id,pg.refs)
    def test_baseline_report_is_clear(self):
        d=json.loads((ROOT/'research/v099/audit.json').read_text());self.assertEqual(d['baseline_commit'],'9251795');self.assertEqual(d['new_lean_declarations'],0);self.assertFalse(d['independent_review_completed']);self.assertFalse(d['human_outcomes_established']);self.assertEqual(d['static_scan']['missing'],[])
if __name__=='__main__':
    if '--report' in sys.argv:print(json.dumps(audit(),indent=2))
    else:unittest.main()
