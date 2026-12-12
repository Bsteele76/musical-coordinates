import sys,unittest
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmark'))
from context_transmission_v0_44 import *

class TestContextTransmission(unittest.TestCase):
    def test_registered_roundtrip(self):
        for a,h in product(range(-24,25),(*range(7),None)):
            xs=(Section(a,h,((-125,0,0,175),(),(a,))),)
            for src,wire in product(FRAMES,repeat=2):
                inp=convert_source(xs,'star',src)
                msg,_=serialize(inp,src,wire)
                self.assertEqual(convert_source(deserialize(msg,wire),wire,'star'),xs)
    def test_empty_boundaries(self):
        for xs in ((),(Section(60,0,()),),(Section(60,0,((),)),),(Section(60,0,()),Section(60,0,()))):
            for wire in FRAMES:
                msg,_=serialize(xs,'star',wire)
                self.assertEqual(convert_source(deserialize(msg,wire),wire,'star'),xs)
            msg,_=serialize(xs,'star','bare')
            self.assertEqual(deserialize(msg,'bare'),tuple(s.events for s in xs))
    def test_collection_collision(self):
        ev=((64,67,71),)
        x=(Section(60,0,ev),);y=(Section(55,0,ev),)
        self.assertNotEqual(x,y)
        self.assertEqual(serialize(x,'star','bare')[0],serialize(y,'star','bare')[0])
        for wire in FRAMES:self.assertNotEqual(serialize(x,'star',wire)[0],serialize(y,'star',wire)[0])
    def test_home_collision(self):
        xs=[(Section(60,h,((64,67,71),)),) for h in (*range(7),None)]
        self.assertEqual(len({serialize(x,'star','bare')[0] for x in xs}),1)
        for wire in FRAMES:self.assertEqual(len({serialize(x,'star',wire)[0] for x in xs}),8)
    def test_em_census(self):
        self.assertEqual(compatible_collections((64,67,71)),(0,2,7))
        self.assertEqual(compatible_collections((64,67,71,76)),(0,2,7))
        self.assertEqual(compatible_collections(tuple(range(12))),())
    def test_schedule_collisions(self):
        contexts=list(product((60,62,55),range(7)))
        bare=set();star=set();planet=set()
        for cs in product(contexts,repeat=3):
            xs=tuple(Section(a,h,((64,67,71),)) for a,h in cs)
            bare.add(serialize(xs,'star','bare')[0]);star.add(serialize(xs,'star','star')[0]);planet.add(serialize(xs,'star','planet')[0])
        self.assertEqual((len(bare),len(star),len(planet)),(1,9261,9261))
    def test_regular_census(self):
        self.assertEqual(census(),{'1':{'7':84},'2':{'3':36,'4':48},'3':{'1':12,'3':72},'4':{'1':24,'2':24,'3':36},'7':{'1':84}})
    def test_source_symmetry(self):
        for _,xs in workloads():
            voices=sum(sum(map(len,s.events)) for s in xs)
            for src,wire in product(FRAMES,repeat=2):
                inp=convert_source(xs,'star',src)
                msg,n=serialize(inp,src,wire)
                self.assertEqual(n,voices if src!=wire else 0)
                self.assertEqual(msg,serialize(xs,'star',wire)[0])
    def test_repeated_cache(self):
        x=(Section(60,0,((64,67,71),)),)
        for src in FRAMES:
            dst=next(f for f in FRAMES if f!=src)
            inp=convert_source(x,'star',src)
            for n in range(1,20):
                a=recover(inp,src,(dst,)*n,False);b=recover(inp,src,(dst,)*n,True)
                self.assertEqual(a[0],b[0]);self.assertEqual((a[1],b[1],b[2],b[3]),(3*n,3,n-1,1))
    def test_cache_invalidation(self):
        x=tuple(Section(a,0,((64,67,71),)) for a in (60,55,62))
        out,n,_,w,_=recover(x,'star',('planet',)*4,True)
        self.assertEqual(n,9);self.assertEqual(w,3)
        self.assertEqual([s[0].events for s in out],[((4,7,11),),((9,12,16),),((2,5,9),)])
    def test_query_output_and_benchmark(self):
        rows=benchmark();self.assertEqual(len(rows),16128)
        self.assertTrue(all(r['peak_views']<=2 for r in rows))
        self.assertTrue(all(r['decoding_conversions']==0 for r in rows if r['query']==r['wire']+'_once'))
    def test_spelling_not_encoded(self):
        # Semantic contract has no enharmonic spelling or construction-history field.
        self.assertEqual(set(Section.__dataclass_fields__),{'anchor','home','events'})
        with self.assertRaises(ValueError):Section(60,7,())

if __name__=='__main__':unittest.main()
