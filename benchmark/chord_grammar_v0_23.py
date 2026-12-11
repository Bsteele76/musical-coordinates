"""Research v0.23: an explicitly delimited, lossless chord-construction grammar.

This is an independently tested text layer, not a Lean-certified parser.
Root and bass are zero-based semitone offsets INSIDE THE COLLECTION, not
ordinal solfa point numbers. Display functions supply the user's stable
Do/De/Re/Ri/Mi/Fa/Fo/Sol/Sa/La/Li/Ti names separately.

Construction SOURCE (1..7) is different from MODAL HOME (1..7).
Unknown historical labels are preserved as opaque Unicode data: no guessed
meaning is attached to strings such as `y034` or `a#/y034`.
"""
from __future__ import annotations
from dataclasses import dataclass, replace
from itertools import product
from pathlib import Path
from typing import Optional
import json
import re

NAMES = ('Do','De','Re','Ri','Mi','Fa','Fo','Sol','Sa','La','Li','Ti')
S7 = (0,2,4,5,7,9,11)
CLOCK = ('A','A#','B','C','C#','D','D#','E','F','F#','G','G#')
SHARPS = ('C','C#','D','D#','E','F','F#','G','G#','A','A#','B')
QUALITIES = { (0,4,7):'', (0,3,7):'m', (0,3,6):'dim', (0,4,8):'aug' }
FIELDS = ('c','h','r','s','t','b','n','l')


def require_int(value, low, high, label):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f'{label}: expected integer {low}..{high}')


def origin(clock: int) -> int:
    require_int(clock,1,12,'collection clock')
    return (9 + clock - 1) % 12


@dataclass(frozen=True)
class Instruction:
    step: int
    alteration: int
    def __post_init__(self):
        require_int(self.step,-100,100,'authored diatonic step')
        require_int(self.alteration,-6,5,'canonical chromatic alteration')


@dataclass(frozen=True)
class RegisteredNote:
    note_id: int
    midi_pitch: int
    onset_tick: int
    duration_ticks: int
    voice: int
    channel: int
    velocity: int
    source_point: int
    def __post_init__(self):
        for name,lo,hi in [('note_id',0,10**9),('midi_pitch',0,127),
                          ('onset_tick',0,10**9),('duration_ticks',1,10**9),
                          ('voice',0,10**6),('channel',0,15),('velocity',1,127),
                          ('source_point',1,7)]:
            require_int(getattr(self,name),lo,hi,name)


@dataclass(frozen=True)
class Chord:
    clock: int
    home: int
    root: int           # 0..11 semitone address, NEVER ordinal 1..7
    source: int         # original source template, independent of modal home
    tones: tuple[Instruction,...]
    bass: Optional[int] = None   # optional, authored relative collection address
    notes: tuple[RegisteredNote,...] = ()
    legacy: Optional[str] = None  # opaque uninterpreted user text
    def __post_init__(self):
        require_int(self.clock,1,12,'collection clock')
        require_int(self.home,1,7,'modal home')
        require_int(self.root,0,11,'root semitone address')
        require_int(self.source,1,7,'construction source point')
        if type(self.tones) is not tuple or len(self.tones)>11 or any(type(x) is not Instruction for x in self.tones):
            raise ValueError('tones: expected tuple of at most eleven instructions')
        if self.bass is not None:
            require_int(self.bass,0,11,'bass semitone address')
        if type(self.notes) is not tuple or len(self.notes)>512 or any(type(x) is not RegisteredNote for x in self.notes):
            raise ValueError('notes: expected tuple of registered notes')
        if len({n.note_id for n in self.notes})!=len(self.notes):
            raise ValueError('note identities must be unique')
        if self.legacy is not None and (type(self.legacy) is not str or len(self.legacy)>200):
            raise ValueError('legacy label must be unicode text <=200 characters')

    def root_pc(self) -> int:
        return (origin(self.clock)+self.root)%12

    def chord_pcs(self) -> tuple[int,...]:
        base = self.root_pc()
        source_index=self.source-1
        return (base,) + tuple((base + S7[(source_index+t.step)%7] - S7[source_index]
                                + t.alteration) %12 for t in self.tones)

    def bass_pc(self) -> Optional[int]:
        return None if self.bass is None else (origin(self.clock)+self.bass)%12


def canonical_parts(chord:Chord, absolute_root:bool=False) -> list[str]:
    root = chord.root_pc() if absolute_root else chord.root
    bass = ('-' if chord.bass is None else
            str(chord.bass_pc() if absolute_root else chord.bass))
    tones = ','.join(f'{t.step}:{t.alteration}' for t in chord.tones) or '-'
    notes = ';'.join('.'.join(str(getattr(n,f)) for f in
                 ('note_id','midi_pitch','onset_tick','duration_ticks','voice','channel','velocity','source_point'))
                 for n in chord.notes) or '-'
    legacy = '-' if chord.legacy is None else chord.legacy.encode('utf-8').hex()
    return [f'c={chord.clock}',f'h={chord.home}',f'r={root}',f's={chord.source}',
            f't={tones}',f'b={bass}',f'n={notes}',f'l={legacy}']


def encode(chord: Chord, absolute_root:bool=False) -> str:
    return ('MC23A' if absolute_root else 'MC23C') + '|' + '|'.join(canonical_parts(chord,absolute_root))


def decode(source:str) -> Chord:
    if type(source) is not str or len(source)>30000:
        raise ValueError('expected bounded text chord packet')
    tokens=source.split('|')
    if len(tokens)!=9 or tokens[0] not in ('MC23C','MC23A'):
        raise ValueError('expected MC23C or MC23A plus eight ordered fields')
    fields={}
    for token,key in zip(tokens[1:],FIELDS):
        if not token.startswith(key+'='):
            raise ValueError('fields must be in canonical order')
        fields[key]=token[len(key)+1:]
    if any(not re.fullmatch(r'0|[1-9][0-9]*',fields[k]) for k in ('c','h','r','s')):
        raise ValueError('noncanonical integer field')
    clock,home,root,construction_source = [int(fields[k]) for k in ('c','h','r','s')]
    is_absolute=tokens[0]=='MC23A'
    if is_absolute:
        require_int(root,0,11,'absolute root')
        root=(root-origin(clock))%12
    tones=[]
    if fields['t']!='-':
        for item in fields['t'].split(','):
            bits=item.split(':')
            if len(bits)!=2 or not all(re.fullmatch(r'-?(?:0|[1-9][0-9]*)',b) for b in bits):
                raise ValueError('invalid tone instruction')
            tones.append(Instruction(int(bits[0]),int(bits[1])))
    bass=None
    if fields['b']!='-':
        if not re.fullmatch(r'0|[1-9][0-9]*',fields['b']):
            raise ValueError('noncanonical bass address')
        bass=int(fields['b'])
        require_int(bass,0,11,'bass address')
        if is_absolute: bass=(bass-origin(clock))%12
    notes=[]
    if fields['n']!='-':
        for row in fields['n'].split(';'):
            bits=row.split('.')
            if len(bits)!=8 or any(not re.fullmatch(r'0|[1-9][0-9]*',b) for b in bits):
                raise ValueError('bad registered MIDI note')
            notes.append(RegisteredNote(*map(int,bits)))
    legacy=None
    if fields['l']!='-':
        if len(fields['l'])%2 or not re.fullmatch('[0-9a-f]*',fields['l']):
            raise ValueError('legacy annotation must be canonical lowercase UTF-8 hex')
        try:legacy=bytes.fromhex(fields['l']).decode('utf-8')
        except UnicodeDecodeError as ex:raise ValueError('invalid UTF-8 label') from ex
    c=Chord(clock,home,root,construction_source,tuple(tones),bass,tuple(notes),legacy)
    if encode(c,is_absolute)!=source:
        raise ValueError('noncanonical packet spelling')
    return c


def rehome(c:Chord, new_home:int)->Chord:
    """Change analytical home without changing pitches or instructions."""
    return replace(c, home=new_home)


def reframe_collection(c:Chord, new_clock:int)->Chord:
    """Keep physical notes and audible construction by changing the stored addresses."""
    new_origin=origin(new_clock)
    return replace(c,clock=new_clock,root=(c.root_pc()-new_origin)%12,
                   bass=None if c.bass is None else (c.bass_pc()-new_origin)%12)


def transpose(c:Chord,semitones:int)->Chord:
    """Transpose the music AND collection; reject unrepresentable MIDI values."""
    require_int(semitones,-127,127,'transpose semitones')
    new_notes=tuple(replace(n,midi_pitch=n.midi_pitch+semitones) for n in c.notes)
    # RegisteredNote validation is run before any mutation escapes.
    new_origin=(origin(c.clock)+semitones)%12
    return replace(c,clock=((new_origin-9)%12)+1,notes=new_notes)


def propose_chord_symbol(c:Chord)->Optional[str]:
    """Return a LIMITED sharps-based label only for exact unambiguous triad sets."""
    intervals=tuple(sorted((pc-c.root_pc())%12 for pc in set(c.chord_pcs())))
    if len(c.tones)!=2 or intervals not in QUALITIES or len(set(c.chord_pcs()))!=3:
        return None
    text=SHARPS[c.root_pc()]+QUALITIES[intervals]
    if c.bass is not None and c.bass_pc()!=c.root_pc():
        text+='/'+SHARPS[c.bass_pc()]
    return text


def chord_vs_registered(c:Chord)->dict:
    """Informational report, not a proof that a performance matches the label."""
    construction=set(c.chord_pcs())
    performance={n.midi_pitch%12 for n in c.notes}
    return {'label_pitch_classes':sorted(construction),
            'recorded_pitch_classes':sorted(performance),
            'recorded_nonchord_pitch_classes':sorted(performance-construction),
            'not_sounded_label_pitch_classes':sorted(construction-performance)}


def example_chords()->dict[str,Chord]:
    return {
      'Am_authored_minor_third':Chord(4,6,9,1,(Instruction(2,-1),Instruction(4,0)),9,
          (RegisteredNote(1,57,0,48,1,0,90,1), RegisteredNote(2,60,0,48,2,0,90,1),
           RegisteredNote(3,64,0,48,3,0,90,1)), 'y034'),
      'C_major_regular':Chord(4,1,0,1,(Instruction(2,0),Instruction(4,0)),0),
      'C_sharp_ocean_root':Chord(4,1,1,4,(Instruction(2,0),Instruction(4,0)),1),
      'C_slash_E_explicit':Chord(4,1,0,1,(Instruction(2,0),Instruction(4,0)),4),
      'altered_authored_steps':Chord(9,4,8,6,(Instruction(-1,3),Instruction(5,-6)),None,
          (), 'a#/y034'),
      'raw_unicode_label':Chord(6,2,10,2,(),None,(),'Li · ocean / ♯ ◊')
    }


def generated_corpus():
    """7,056 bounded illustrative cases, NOT observations of real composers."""
    variants=((Instruction(2,0),Instruction(4,0)),
              (Instruction(2,-1),Instruction(4,0)),
              (Instruction(-1,2),Instruction(3,-6)))
    # 12 collections x 7 homes x 12 roots x 7 construction sources = 7,056
    for clock,home,root,source in product(range(1,13),range(1,8),range(12),range(1,8)):
        tones=variants[(clock+home+root+source)%len(variants)]
        yield Chord(clock,home,root,source,tones)


def report()->dict:
    cases=list(generated_corpus())
    comparisons=[]
    for c in cases:
        a=encode(c); b=encode(c,True)
        if decode(a)!=c or decode(b)!=c:raise AssertionError('roundtrip failure')
        comparisons.append((len(a),len(b)))
    ex={}
    for name,c in example_chords().items():
        ex[name]={
           'coordinate_packet':encode(c), 'absolute_packet':encode(c,True),
           'root_absolute_pitch_class':c.root_pc(),
           'root_permanent_name':NAMES[c.root],
           'constructed_pitch_classes':list(c.chord_pcs()),
           'conventional_label_when_supported':propose_chord_symbol(c),
           'authored_legacy_code_not_decoded':c.legacy,
           'registered_vs_construction':chord_vs_registered(c)
        }
    return {
      'research_version':'0.23',
      'representations':'MC23C collection-relative vs MC23A absolute-root; identical other semantic fields',
      'generated_cases':len(cases),
      'total_coordinate_characters':sum(a for a,b in comparisons),
      'total_absolute_characters':sum(b for a,b in comparisons),
      'coordinate_shorter_cases':sum(a<b for a,b in comparisons),
      'equal_length_cases':sum(a==b for a,b in comparisons),
      'absolute_shorter_cases':sum(a>b for a,b in comparisons),
      'roundtrips_verified':len(cases)*2,
      'examples':ex,
      'scope_and_limitations':[
        'All generated examples are synthetic combinations, not sampled real chord use.',
        'Both codecs carry all the same fields; alternative root tokenization alone is compared.',
        'The canonical text parser is Python-tested; Lean verifies a separate typed packet layer, not this parser.',
        'Individual user spreadsheet codes such as y034 and a#/y034 remain opaque, preserved exactly.',
        'The numeric 0..11 root/bass address is not a 1..7 ordinal solfa point label.',
        'An optional bass annotation and registered MIDI voicing are distinct, neither is inferred.',
        'Chord-symbol output is only for basic root-position major/minor/diminished/augmented three-class sets.',
        'No human learning advantage, universal compression advantage, or MIDI/score transcription accuracy is established.'
      ]
    }


if __name__=='__main__':
    print(json.dumps(report(),indent=2,ensure_ascii=False))
