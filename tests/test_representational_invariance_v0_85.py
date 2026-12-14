import json
import math
import unittest
from itertools import product
from benchmark import representational_invariance_v0_85 as g

class RepresentationalInvariance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r=g.audit()

    def test_reproducible(self):
        self.assertEqual(self.r,json.loads((g.BASE/'results/representational_invariance_v0_85.json').read_text()))

    def test_codecs_independent_reference(self):
        checks=0
        for h,a in g.CONTEXTS:
            ordered=g.LAND[h:]+g.LAND[:h]
            for kind,origin,domain,ref in [('degree7',h,g.LAND,ordered.index),
                   ('tonic12',h,g.POINTS,lambda p: list((g.LAND[h]+i)%12 for i in range(12)).index(p)),
                   ('star',a,g.POINTS,lambda p:(p+a)%12),('point',0,g.POINTS,lambda p:p)]:
                for p in domain:
                    self.assertEqual(g.encode(p,(kind,origin)),ref(p))
                    self.assertEqual(g.decode(ref(p),(kind,origin)),p)
                    checks+=1
        self.assertEqual(checks,3612)

    def test_collision(self):
        # Both degree and absolute label agree, but collection-relative identity differs.
        self.assertEqual(g.encode(0,('degree7',0)),g.encode(2,('degree7',1)))
        self.assertEqual(g.encode(0,('star',0)),g.encode(2,('star',10)))
        self.assertNotEqual(0,2)

    def test_fibers(self):
        for kind,k in [('ordinal7',7),('absolute12',12),('ordinal_and_star',7),('tonic12',7),('tonic_and_star',7),('permanent12',1)]:
            d=self.r['displacement'][kind]
            self.assertEqual(d['max_candidate_points'],k)
            self.assertAlmostEqual(d['uniform_conditional_bits'],math.log2(k),places=8)
            self.assertEqual(d['fiber_size_histogram'],{str(k):d['raw_labels']})

    def test_churn_closed_form(self):
        for name,n in [('home_only',7*6*12),('anchor_only',7*12*11),('both',7*6*12*11)]:
            r=self.r['churn'][name]
            self.assertEqual(r['transitions'],n)
            self.assertEqual(r['changed_labels'],{'degree7':0 if name=='anchor_only' else n*7,'tonic12':0 if name=='anchor_only' else n*12,'star':0 if name=='home_only' else n*12,'point':0})

    def test_shared_scope_independent(self):
        # Independently obtain intersections with membership counting rather than set intersection.
        n=self.r['sessions_per_regime']; expected=0; pairs=0
        for root,order in product(range(7),g.ORDERS):
            scopes=[g.view(t,root,0,0)[0] for t in order+order]
            for u,v in zip(scopes,scopes[1:]):
                s=sum(p in u and p in v for p in g.POINTS)
                expected+=s*84; pairs+=s*(s-1)//2*84
        for d in self.r['workflows'].values():
            for c in d.values():
                self.assertEqual(c['local_tasks'],n*16)
                self.assertEqual(c['transitions'],n*15)
                self.assertEqual(c['shared_points'],expected)
                self.assertEqual(c['shared_pairs'],pairs)

    def test_accounting(self):
        for d in self.r['workflows'].values():
            for c in d.values():
                self.assertEqual(c['shared_points'],c.get('direct_points',0)+c.get('recovery_points',0))
                self.assertEqual(c.get('recovery_points',0),c.get('cache_hits',0)+c.get('codec_evaluations',0))
                self.assertLessEqual(c.get('direct_pair_bindings',0),c['shared_pairs'])
            self.assertEqual(d['patchwork']['recovery_points'],d['cached_patchwork']['recovery_points'])

    def test_convergence(self):
        for d in self.r['workflows'].values():
            a,b=d['coordinates'],d['convergent']
            self.assertEqual(a,{k:v for k,v in b.items() if k!='sidecar_key_occurrences'})
            self.assertEqual(b['sidecar_key_occurrences'],b['visible_point_occurrences'])
            self.assertEqual(a['direct_points'],a['shared_points'])

    def test_fixed_context_counterexamples(self):
        w=self.r['workflows']
        for regime,pol in [('static','tonic_common'),('static','star_common'),('home','star_common'),('anchor','tonic_common')]:
            self.assertEqual(w[regime][pol]['direct_points'],w[regime][pol]['shared_points'])
        for regime,pol in [('home','tonic_common'),('anchor','star_common'),('mixed','star_common'),('mixed','tonic_common')]:
            self.assertEqual(w[regime][pol]['recovery_points'],w[regime][pol]['shared_points'])

    def test_phrygian_aeolian(self):
        self.assertEqual(g.triad(2),frozenset((4,7,11)))
        self.assertEqual(g.triad(5),frozenset((9,0,4)))
        self.assertEqual(g.triad(2)&g.triad(5),{4})
        self.assertEqual(g.encode(4,('degree7',2)),0)
        self.assertEqual(g.encode(4,('degree7',5)),4)

    def test_cache_hits_are_exact_and_not_direct(self):
        for d in self.r['workflows'].values():
            c=d['cached_patchwork']; p=d['patchwork']
            self.assertEqual(c['codec_evaluations']+c['cache_hits'],p['codec_evaluations'])
            self.assertEqual(c['direct_points'],p['direct_points'])
            self.assertEqual(c['cache_entries_at_end'],2*c['codec_evaluations'])

    def test_descriptor_batch_bound(self):
        # Counting a batch of rebindings once is also a legitimate cost model.
        for d in self.r['workflows'].values():
            for c in d.values():
                self.assertLessEqual(c.get('changed_descriptor_transitions',0),c['transitions'])
                self.assertLessEqual(c.get('changed_descriptor_transitions',0),c.get('recovery_points',0))

    def test_warm_cache(self):
        self.assertEqual(self.r['warm_bridge_table_entries'],7*26*25+5*19*18)
        for (src,dst,t),answer in g.WARM_CACHE.items():
            self.assertEqual(g.decode(t,src),g.decode(answer,dst))
        for d in self.r['workflows'].values():
            w,p=d['warm_patchwork'],d['patchwork']
            self.assertEqual(w['cache_hits'],p['recovery_points'])
            self.assertEqual(w['direct_points'],p['direct_points'])
            self.assertEqual(w.get('codec_evaluations',0),0)
