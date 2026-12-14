"""Retained-source camera model, exact finite audit, no human cost weights.
Planet/both cameras use local coordinates; stars camera uses absolute coordinates.
Foreground is a highlight, not destructive filtering. Registration is optional.
"""
from dataclasses import dataclass, replace
from itertools import product
from pathlib import Path
import json
from benchmark import task_information_v0_79 as prior

LAND = prior.LAND
OCEAN = prior.OCEAN

@dataclass(frozen=True)
class Scene:
    anchor: int
    home: int
    def __post_init__(self):
        if not 0 <= self.home < 7: raise ValueError('home index')

@dataclass(frozen=True)
class Camera:
    x: int = 0
    y: int = 0
    width: int = 12
    height: int = 1
    frame: str = 'both'
    registered: bool = False
    foreground: str = 'land'
    def __post_init__(self):
        if self.width < 1 or self.height < 1: raise ValueError('positive window')
        if self.frame not in ('planet','stars','both'): raise ValueError('frame')
        if self.foreground not in ('land','ocean','all'): raise ValueError('foreground')

@dataclass(frozen=True)
class Session:
    scene: Scene
    camera: Camera
    def view(self, **changes): return replace(self, camera=replace(self.camera, **changes))
    def pan(self, dx, dy): return self.view(x=self.camera.x+dx,y=self.camera.y+dy)
    def zoom(self, width,height): return self.view(width=width,height=height)
    def rotate(self,t): return replace(self,scene=replace(self.scene,anchor=self.scene.anchor+t))
    def rehome(self,h): return replace(self,scene=replace(self.scene,home=h))
    def change_frame(self,frame):
        # Preserve absolute pitch at origin when crossing chart basis.
        dx = self.scene.anchor*((frame=='stars')-(self.camera.frame=='stars'))
        return self.view(frame=frame,x=self.camera.x+dx)


def encode_cell(scene,camera,x,y):
    value=x+5*y
    if camera.frame=='stars':
        return (None,value if camera.registered else value%12,None,None)
    local=value; star=scene.anchor+local; cls=local%12
    highlight=cls in (LAND if camera.foreground=='land' else OCEAN if camera.foreground=='ocean' else range(12))
    home=(cls==LAND[scene.home]) if camera.foreground!='ocean' else None
    return (local if camera.registered else cls,
            (star if camera.registered else star%12) if camera.frame=='both' else None,
            highlight,home)


def render(s):
    c=s.camera
    return {(x,y):encode_cell(s.scene,c,x,y) for y in range(c.y,c.y+c.height) for x in range(c.x,c.x+c.width)}


def reference(s):
    # independent walking reference: accumulate unit ticks; derive land via
    # ascending step cycle rather than looking up the production mask.
    c=s.camera; g=s.scene
    land=[0]
    for step in (2,2,1,2,2,2): land.append(land[-1]+step)
    def walk(n,step): return sum((step if n>=0 else -step) for _ in range(abs(n)))
    out={}
    base=walk(c.x,1)+walk(c.y,5)
    for j in range(c.height):
        value=base
        for i in range(c.width):
            local,absolute=(None,value) if c.frame=='stars' else (value,value+g.anchor)
            if c.frame=='stars': hi=home=None
            else:
                hi=(c.foreground=='all' or ((local%12 in land)==(c.foreground=='land')))
                home=None if c.foreground=='ocean' else local%12==land[g.home]
            if c.frame=='planet': absolute=None
            if not c.registered:
                if local is not None: local=divmod(local,12)[1]
                if absolute is not None: absolute=divmod(absolute,12)[1]
            out[(c.x+i,c.y+j)]=(local,absolute,hi,home)
            value+=1
        base+=5
    return out

WINDOWS=((0,0,12,1),(0,0,1,12),(0,0,12,12),(-2,-1,3,2),(10,11,4,3),(-12,0,25,1),(0,-2,2,4))

# Decoders accept ONLY the minimal primitive fields identified by v0.79.
def task_readout(name,v):
    p=v.get('p'); q=v.get('q'); off=lambda i:LAND[i]
    if name=='ascending_local_interval': return ((q-p)%7,(off(q)-off(p))%12)
    if name=='local_triad': return tuple(off((p+i)%7) for i in (0,2,4))
    if name=='tonic_relative_degree': return (p-v['h'])%7+1
    if name=='absolute_pitch_class': return (off(p)+v['a'])%12
    if name=='transposed_absolute_class': return (off(p)+v['a']+v['t'])%12
    if name in ('same_frame_voice_delta','cross_frame_voice_delta'):
        d=off(q)-off(p)+12*(v['l']-v['k'])
        return d+(v['b']-v['a'] if name.startswith('cross') else 0)
    if name=='ideal_relative_pitch_input': return (v['heard']-v['a'])%12
    if name=='foreground_membership': return int(v['x'] in (LAND if v['pattern']==0 else OCEAN))
    if name=='absolute_chromatic_step': return v['absolute']+v['t']
    if name=='guitar_positions':
        n=48+off(p)+v['a']+12*v['k']
        return tuple((i+1,n-o) for i,o in enumerate(prior.TUNING) if 0<=n-o<=12)
    if name=='registered_relative_triad': return tuple(off((p+i)%7)+12*(v['k']+(p+i)//7) for i in (0,2,4))
    raise KeyError(name)


def task_audit():
    base=Path(__file__).resolve().parents[1]
    saved=json.loads((base/'results'/'task_information_v0_79.json').read_text())
    records=[]
    for (name,ss,answer,fields,_), t in zip(prior.TASKS,saved['tasks']):
        assert name==t['name']
        minimal=t['minimal_sufficient_subsets'][0]
        for state in ss:
            view={f:state[f] for f in minimal}
            assert task_readout(name,view)==answer(state)
            # Return to the source, not an inverse of the view.
            assert {f:state[f] for f in fields}==state
        witnesses=[]
        for f in minimal:
            subset=set(minimal)-{f}
            w=next(p['collision'] for p in t['profiles'] if set(p['fields'])==subset)
            assert w is not None
            u,v=w['state_1'],w['state_2']
            assert all(u[k]==v[k] for k in subset) and answer(u)!=answer(v)
            witnesses.append({'removed':f,'witness':w})
        records.append(dict(task=name,states=len(ss),full_fields=list(fields),visible_fields=minimal,
                            omitted_fields=sorted(set(fields)-set(minimal)),removal_witnesses=witnesses))
    return records


def audit():
    counts={k:0 for k in ('views','rendered_cells','camera_round_trips','crop_cells','pan_overlap_cells','class_projection_cells','frame_switch_cells','rotation_cells','home_change_cells','star_only_invariance_cells')}
    for a,h,w,frame,reg,fg in product(range(12),range(7),WINDOWS,('planet','stars','both'),(False,True),('land','ocean','all')):
        s=Session(Scene(a,h),Camera(*w,frame,reg,fg)); r=render(s)
        assert r==reference(s)
        counts['views']+=1; counts['rendered_cells']+=len(r)
        altered=s.pan(1,-1).zoom(2,3).view(registered=not reg,foreground='all').change_frame('planet')
        restored=Session(altered.scene,s.camera)
        assert restored==s and render(restored)==r
        counts['camera_round_trips']+=1
        crop=render(s.zoom(max(1,s.camera.width//2),max(1,s.camera.height//2)))
        assert all(r[k]==v for k,v in crop.items()); counts['crop_cells']+=len(crop)
        moved=render(s.pan(1,0)); overlap=r.keys()&moved.keys()
        assert all(r[k]==moved[k] for k in overlap); counts['pan_overlap_cells']+=len(overlap)
        if reg:
            coarse=render(s.view(registered=False))
            assert all(coarse[k]==tuple(v%12 if i<2 and v is not None else v for i,v in enumerate(c)) for k,c in r.items())
            counts['class_projection_cells']+=len(r)
        if frame=='both':
            star=s.change_frame('stars'); rs=render(star)
            assert all(c[1]==rs[(x+a,y)][1] for (x,y),c in r.items()); counts['frame_switch_cells']+=len(r)
            rotated=render(s.rotate(2)); rehomed=render(s.rehome((h+1)%7))
            assert all(c[0]==rotated[k][0] and rotated[k][1]==(c[1]+2 if reg else (c[1]+2)%12) and c[2:]==rotated[k][2:] for k,c in r.items())
            assert all(c[:3]==rehomed[k][:3] for k,c in r.items())
            counts['rotation_cells']+=len(r); counts['home_change_cells']+=len(r)
        if frame=='stars':
            assert r==render(s.rotate(3).rehome((h+1)%7).view(foreground='ocean'))
            counts['star_only_invariance_cells']+=len(r)
    tasks=task_audit()
    return dict(version='0.80',counts=counts,tasks=tasks,task_totals=dict(
        task_count=len(tasks),state_readouts=sum(t['states'] for t in tasks),
        removal_witnesses=sum(len(t['removal_witnesses']) for t in tasks),
        full_field_occurrences=sum(t['states']*len(t['full_fields']) for t in tasks),
        visible_field_occurrences=sum(t['states']*len(t['visible_fields']) for t in tasks)),
        scope='Finite camera/readout audit. Retained state, not mental memory. No cognitive or time weights. Counts overlap.')

if __name__=='__main__':
    path=Path(__file__).resolve().parents[1]/'results'/'selective_visualization_v0_80.json'
    result=audit(); path.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n'); print(result['counts'],result['task_totals'])
