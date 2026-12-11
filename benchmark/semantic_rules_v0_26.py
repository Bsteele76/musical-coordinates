"""Research v0.26: source-evidence-gated semantics for a FINITE set of chord labels.

v0.24/25 conservatively admitted just `62`. Newly reviewed source material
(the 2026-12-07 Musical Coordinates Lean Project Blueprint, section 3)
explicitly describes `63`, `53`, and the *experimental* `6/12`, `6/42`.
Those are admitted here with lower-evidence tags; the older gates remain intact.
This is NOT a general slash, suffix, y/v/i, ocean, or chromatic grammar.

Only the defined construction/collection/home is decoded, never a performed
voicing, bass position, MIDI event list, note durations, or artist intention.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional
import json

from benchmark import chord_grammar_v0_23 as g
from benchmark import legacy_surface_grammar_v0_25 as surface

VERSION = '0.26'
FORMAT = 'MC26R'
CONFIRMED_EXAMPLE = 'confirmed_example'
DOCUMENTED_BLUEPRINT = 'documented_blueprint'
EXPERIMENTAL_BLUEPRINT = 'experimental_blueprint'
UNRESOLVED = 'unresolved'

@dataclass(frozen=True)
class Rule:
    raw: str
    root_point: int
    source_point: int
    jumps: tuple[int, ...]
    evidence: str
    evidence_source: str
    def __post_init__(self) -> None:
        if not isinstance(self.raw, str) or not self.raw:
            raise ValueError('a semantic rule requires a literal spelling')
        g.require_int(self.root_point, 1, 7, 'root point')
        g.require_int(self.source_point, 1, 7, 'construction source')
        if type(self.jumps) is not tuple or len(self.jumps)>6 or any(type(j) is not int or j not in (2,4,6,8,10,12) for j in self.jumps):
            raise ValueError('unsupported regular-stack jump list')
        if self.jumps != tuple(range(2,2*(len(self.jumps)+1),2)):
            raise ValueError('only regular +2-point stacks are supported')
        if self.evidence not in (CONFIRMED_EXAMPLE,DOCUMENTED_BLUEPRINT,EXPERIMENTAL_BLUEPRINT):
            raise ValueError('unrecognized evidence category')

BLUEPRINT = 'Musical_Coordinates_Lean_Project_Blueprint.md §3 (2026-12-07); documented research grammar, not a fresh author ratification'
PRESENTATION = 'Musical_Coordinates_Five_Minute_Demonstration.pptx, chord construction example'

# Exact, closed whitelist: NEVER infer a general slash or numeric-suffix meaning.
RULES: dict[str,Rule] = {
    '62': Rule('62',6,6,(2,4),CONFIRMED_EXAMPLE,PRESENTATION),
    '63': Rule('63',6,6,(2,4,6),DOCUMENTED_BLUEPRINT,BLUEPRINT),
    '53': Rule('53',5,5,(2,4,6),DOCUMENTED_BLUEPRINT,BLUEPRINT),
    '6/12': Rule('6/12',6,1,(2,4),EXPERIMENTAL_BLUEPRINT,BLUEPRINT),
    '6/42': Rule('6/42',6,4,(2,4),EXPERIMENTAL_BLUEPRINT,BLUEPRINT),
}
UNRESOLVED_SPELLINGS = (
    'y034', 'a#/y034', 'v034', 'i/v034', 'i/y034', '4:4034', 'i034',
    '621', '622.', '6-2', '6.035',
)

def require_clock_home(clock: int, home: int) -> None:
    g.require_int(clock, 1, 12, 'collection clock')
    g.require_int(home, 1, 7, 'modal home')


def get_rule(raw: str) -> Optional[Rule]:
    surface.review(raw)  # inherited source text and field validations
    return RULES.get(raw)


def to_typed_chord(raw: str, clock: int = 4, home: int = 6) -> Optional[g.Chord]:
    """Keep historical code as legacy text; never invent a voicing or bass."""
    require_clock_home(clock, home)
    rule=get_rule(raw)
    if rule is None:
        return None
    return g.Chord(clock=clock, home=home, root=g.S7[rule.root_point-1],
                   source=rule.source_point,
                   tones=tuple(g.Instruction(j,0) for j in rule.jumps),
                   bass=None,notes=(),legacy=raw)


def source_template_points(rule:Rule)->tuple[str,...]:
    """Template addresses, NOT necessarily the resulting sounding points."""
    idx=rule.source_point-1
    nums=(rule.source_point,)+tuple(((idx+j)%7)+1 for j in rule.jumps)
    return tuple(('Do','Re','Mi','Fa','Sol','La','Ti')[p-1] for p in nums)


def sounding_location_names(chord:g.Chord)->tuple[str,...]:
    """In the declared collection, include all ocean positions by name."""
    return tuple(g.NAMES[(pc-g.origin(chord.clock))%12] for pc in chord.chord_pcs())


def rehome_without_changing_sound(raw: str, clock:int, home_a:int, home_b:int)->bool:
    a=to_typed_chord(raw,clock,home_a)
    b=to_typed_chord(raw,clock,home_b)
    if a is None:
        return b is None
    return b is not None and a.chord_pcs()==b.chord_pcs() and a.tones==b.tones and a.root==b.root


@dataclass(frozen=True)
class SemanticReview:
    raw: str
    clock: int
    home: int
    evidence: str
    rule: Optional[Rule]
    constructed: Optional[g.Chord]
    def __post_init__(self)->None:
        require_clock_home(self.clock,self.home)
        surface.review(self.raw)
        expected_rule=RULES.get(self.raw)
        expected_typed=to_typed_chord(self.raw,self.clock,self.home)
        if self.rule!=expected_rule or self.constructed!=expected_typed:
            raise ValueError('source-evidence review must match the exact whitelist')
        status=expected_rule.evidence if expected_rule is not None else UNRESOLVED
        if self.evidence!=status:
            raise ValueError('incorrect evidence classification')


def review(raw: str, clock: int=4, home:int=6)->SemanticReview:
    require_clock_home(clock,home)
    rule=get_rule(raw)
    return SemanticReview(raw,clock,home,rule.evidence if rule else UNRESOLVED,
                          rule,to_typed_chord(raw,clock,home))


def encode(item:SemanticReview)->str:
    if type(item) is not SemanticReview:
        raise TypeError('expected a SemanticReview')
    # No trust in potentially constructed dataclasses: checked in __post_init__.
    return json.dumps([FORMAT,surface.encode(surface.review(item.raw)),item.clock,item.home,
                       item.evidence,item.rule.raw if item.rule else None,
                       g.encode(item.constructed) if item.constructed else None],
                      ensure_ascii=False,separators=(',',':'))


def decode(packet:str)->SemanticReview:
    if type(packet) is not str or len(packet)>40000:
        raise ValueError('expected bounded semantic review packet')
    try: raw=json.loads(packet)
    except (ValueError,TypeError) as ex: raise ValueError('bad semantic review packet') from ex
    if type(raw) is not list or len(raw)!=7 or raw[0]!=FORMAT:
        raise ValueError('unsupported packet shape')
    if type(raw[1]) is not str or type(raw[2]) is not int or type(raw[3]) is not int:
        raise ValueError('invalid review fields')
    lex=surface.decode(raw[1])
    if lex.field != surface.CHORD_FIELD:
        raise ValueError('semantic packet must contain a chord field')
    item=review(lex.raw,raw[2],raw[3])
    if raw[4]!=item.evidence or raw[5]!=(item.rule.raw if item.rule else None):
        raise ValueError('semantic evidence has been altered')
    if raw[6]!=(g.encode(item.constructed) if item.constructed else None):
        raise ValueError('typed construction has been altered')
    if encode(item)!=packet:
        raise ValueError('noncanonical or modified semantic packet')
    return item


def report()->dict:
    examples=[]
    for raw in (*RULES,*UNRESOLVED_SPELLINGS):
        obj=review(raw)
        if decode(encode(obj))!=obj:
            raise AssertionError('semantic packet did not roundtrip')
        examples.append(dict(raw=raw,status=obj.evidence,
                             source_template_points=list(source_template_points(obj.rule)) if obj.rule else None,
                             sounding_location_names_in_C=list(sounding_location_names(obj.constructed)) if obj.constructed else None,
                             pitch_classes_C=list(obj.constructed.chord_pcs()) if obj.constructed else None,
                             typed_packet_available=obj.constructed is not None,
                             rule_evidence=obj.rule.evidence_source if obj.rule else None))
    contexts=0
    interpreted=0
    for clock in range(1,13):
        for home in range(1,8):
            for raw in (*RULES,*UNRESOLVED_SPELLINGS):
                contexts+=1
                item=review(raw,clock,home)
                if decode(encode(item))!=item:
                    raise AssertionError('typed interpretation failed transport')
                if item.constructed is None:
                    if item.rule is not None:raise AssertionError('unresolved label was decoded')
                else:
                    interpreted+=1
                    if g.decode(g.encode(item.constructed))!=item.constructed:
                        raise AssertionError('MC23 chord roundtrip failed')
                    if not rehome_without_changing_sound(raw,clock,home,1):
                        raise AssertionError('home changed sounding content')
    return dict(research_version=VERSION,boundary='finite evidence-tagged semantic examples; not full historical codebook',
                source_supported_spellings=len(RULES),
                confirmed_examples=sum(r.evidence==CONFIRMED_EXAMPLE for r in RULES.values()),
                documented_blueprint_examples=sum(r.evidence==DOCUMENTED_BLUEPRINT for r in RULES.values()),
                experimental_blueprint_examples=sum(r.evidence==EXPERIMENTAL_BLUEPRINT for r in RULES.values()),
                unresolved_spellings=len(UNRESOLVED_SPELLINGS),
                frame_contexts=12*7, label_context_checks=contexts,
                typed_mc23_roundtrips=interpreted, examples=examples,
                caution=['A documented earlier prototype grammar is not necessarily author-ratified final shorthand.',
                         'Slash is only decoded in the two explicitly documented experimental source-template labels; no general slash rule is assumed.',
                         'The string 034, the letters y/v/i, the sharp in a#, and the numeric prefix 4:4034 remain unresolved.',
                         'The same pitch classes can arise from different construction perspectives, so pitch-only notation loses authored intent.',
                         'No bass, precise voicing, octave, duration, or note identity is inferred from shorthand.',
                         'Lean defines selected finite meanings, not the Python transport implementation.'])

if __name__=='__main__':
    print(json.dumps(report(),ensure_ascii=False,indent=2))
