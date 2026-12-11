"""Research v0.25: source-constrained lexical grammar for historic chord labels.

This is a *surface* parser, NOT a decoder of undocumented chord semantics.
A chord label's known meaning is still determined exclusively by v0.24's
explicit evidence gate (currently only `62`). Music is never inferred from
`y034`, `v034`, `i`, `a#`, `034`, `/` or `4:4034`.

All offsets are Python Unicode code-point positions, not visual grapheme cells
or UTF-8 byte indices. Original spelling is retained exactly.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional
import json
import re

from benchmark import chord_grammar_v0_23 as g
from benchmark import legacy_chord_decoding_v0_24 as old

VERSION = '0.25'
FORMAT = 'MC25S'
CHORD_FIELD = 'chord'
FRAME_FIELD = 'frame'
KIND_VALUES = frozenset(('letters','digits','slash','colon','sharp','whitespace','other'))
_ASCII_LETTERS = frozenset('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ')
_ASCII_DIGITS = frozenset('0123456789')
_FRAME = re.compile(r'(?:[1-9]|1[0-2]):[1-7]\Z')


@dataclass(frozen=True)
class Lexeme:
    kind: str
    raw: str
    start: int
    end: int

    def __post_init__(self) -> None:
        if self.kind not in KIND_VALUES or not self.raw or self.start < 0 or self.end <= self.start:
            raise ValueError('invalid lexical span')
        if self.end - self.start != len(self.raw):
            raise ValueError('wrong lexical span length')


@dataclass(frozen=True)
class Frame:
    collection: int
    home: int

    def __post_init__(self) -> None:
        g.require_int(self.collection, 1, 12, 'collection')
        g.require_int(self.home, 1, 7, 'modal home')

    def display(self) -> str:
        return f'{self.collection}:{self.home}'


@dataclass(frozen=True)
class SyntaxReview:
    raw: str
    lexemes: tuple[Lexeme, ...]
    field: str
    documented_chord: bool
    frame: Optional[Frame]

    def __post_init__(self) -> None:
        old.validate_label(self.raw)
        if self.field not in (CHORD_FIELD, FRAME_FIELD):
            raise ValueError('unknown field')
        if self.lexemes != tokenize(self.raw):
            raise ValueError('lexemes do not exactly cover source label')
        if self.documented_chord != (self.field == CHORD_FIELD and self.raw == old.CONFIRMED):
            raise ValueError('unearned semantic promotion')
        expected_frame = parse_frame(self.raw) if self.field == FRAME_FIELD else None
        if self.frame != expected_frame:
            raise ValueError('frame interpretation does not match field context')


def char_kind(c: str) -> str:
    if c == '/': return 'slash'
    if c == ':': return 'colon'
    if c in ('#','♯'): return 'sharp'
    if c in _ASCII_DIGITS: return 'digits'
    if c in _ASCII_LETTERS: return 'letters'
    if c.isspace(): return 'whitespace'
    return 'other'


def tokenize(text: str) -> tuple[Lexeme,...]:
    old.validate_label(text)
    out: list[Lexeme] = []
    i = 0
    while i < len(text):
        kind=char_kind(text[i]); j=i+1
        if kind not in ('slash','colon','sharp'):
            while j<len(text) and char_kind(text[j])==kind: j+=1
        out.append(Lexeme(kind,text[i:j],i,j))
        i=j
    return tuple(out)


def reassemble(tokens: tuple[Lexeme,...]) -> str:
    if type(tokens) is not tuple:
        raise TypeError('expected token tuple')
    cursor=0
    text=[]
    for t in tokens:
        if not isinstance(t,Lexeme) or t.start!=cursor:
            raise ValueError('noncontiguous or invalid token')
        if any(char_kind(c)!=t.kind for c in t.raw):
            raise ValueError('misclassified token')
        if t.kind in ('slash','colon','sharp') and len(t.raw)!=1:
            raise ValueError('separator must be a single character')
        cursor=t.end
        text.append(t.raw)
    raw=''.join(text)
    old.validate_label(raw)
    if tokens!=tokenize(raw):
        raise ValueError('noncanonical tokenization')
    return raw


def parse_frame(text: str) -> Optional[Frame]:
    """Recognize a strict `collection:home` ONLY in a declared frame field.

    This helper recognizes a string form; `review(...,field='chord')` never
    reclassifies a user chord code as a frame even when the text looks similar.
    """
    old.validate_label(text)
    if _FRAME.fullmatch(text) is None:
        return None
    left,right=text.split(':')
    return Frame(int(left),int(right))


def review(text: str, field: str=CHORD_FIELD) -> SyntaxReview:
    if field not in (CHORD_FIELD,FRAME_FIELD):
        raise ValueError('field must be chord or frame')
    tokens=tokenize(text)
    return SyntaxReview(text,tokens,field,
                        field==CHORD_FIELD and text==old.CONFIRMED,
                        parse_frame(text) if field==FRAME_FIELD else None)


def render(reviewed: SyntaxReview) -> str:
    if type(reviewed) is not SyntaxReview:
        raise TypeError('requires SyntaxReview')
    if reassemble(reviewed.lexemes)!=reviewed.raw:
        raise ValueError('source spelling altered')
    return reviewed.raw


def encode(reviewed: SyntaxReview) -> str:
    """Canonical, reversible lexical packet; no musical semantics encoded."""
    if type(reviewed) is not SyntaxReview:
        raise TypeError('requires SyntaxReview')
    render(reviewed)
    payload=[FORMAT,reviewed.field,[[t.kind,t.raw] for t in reviewed.lexemes]]
    return json.dumps(payload,ensure_ascii=False,separators=(',',':'))


def decode(packet: str) -> SyntaxReview:
    if type(packet) is not str:
        raise ValueError('surface packet must be text')
    try:
        payload=json.loads(packet)
    except (TypeError,ValueError) as ex:
        raise ValueError('malformed surface packet') from ex
    if (type(payload) is not list or len(payload)!=3 or payload[0]!=FORMAT or
        payload[1] not in (CHORD_FIELD,FRAME_FIELD) or type(payload[2]) is not list):
        raise ValueError('wrong surface packet schema')
    pieces=payload[2]
    if any(type(p) is not list or len(p)!=2 or type(p[0]) is not str or
           type(p[1]) is not str or p[0] not in KIND_VALUES for p in pieces):
        raise ValueError('invalid surface token')
    text=''.join(p[1] for p in pieces)
    result=review(text,payload[1])
    if [[t.kind,t.raw] for t in result.lexemes]!=pieces or encode(result)!=packet:
        raise ValueError('noncanonical or mislabeled surface packet')
    return result


def get_confirmed_typed_chord(reviewed: SyntaxReview,clock: int,home: int) -> Optional[g.Chord]:
    """The lexical parser never expands musical interpretation authority."""
    if type(reviewed) is not SyntaxReview or reviewed.field!=CHORD_FIELD:
        raise ValueError('typed chord decoding requires a chord field')
    return old.decode_confirmed(reviewed.raw,clock,home)


def report() -> dict:
    examples=[]
    for raw in old.ORIGINAL_EXAMPLES:
        r=review(raw)
        assert decode(encode(r))==r and render(r)==raw
        typed=get_confirmed_typed_chord(r,4,6)
        examples.append({
            'original_text': raw,
            'lexical_tokens': [{'kind':t.kind,'raw':t.raw,'codepoint_start':t.start,'codepoint_end':t.end}
                               for t in r.lexemes],
            'semantic_status':'confirmed_62' if r.documented_chord else 'undecoded',
            'typed_chord_available':typed is not None,
            'valid_as_separate_frame_field':parse_frame(raw) is not None,
            'meaning_not_inferred_from_slash_or_digits':True,
        })
    checks=0
    for clock in range(1,13):
        for home in range(1,8):
            for raw in old.ORIGINAL_EXAMPLES:
                r=decode(encode(review(raw)))
                c=get_confirmed_typed_chord(r,clock,home)
                if (c is None)!=(raw!=old.CONFIRMED):
                    raise AssertionError('evidence gate breached')
                if c is not None and g.decode(g.encode(c))!=c:
                    raise AssertionError('typed chord roundtrip failed')
                checks+=1
    frames=0
    for clock in range(1,13):
        for home in range(1,8):
            spelling=f'{clock}:{home}'
            r=review(spelling,FRAME_FIELD)
            if r.frame!=Frame(clock,home) or decode(encode(r))!=r:
                raise AssertionError('frame grammar mismatch')
            frames+=1
    return {
       'research_version':VERSION,
       'scope':'Reversible lexical grammar and evidence gate; not full historical semantic decoder',
       'sourced_example_spellings':len(old.ORIGINAL_EXAMPLES),
       'confirmed_chord_code_spellings':1,
       'undecoded_chord_code_spellings':len(old.ORIGINAL_EXAMPLES)-1,
       'frame_contexts_checked':frames,
       'historic_code_frame_checks':checks,
       'lexeme_inventory':examples,
       'boundary_examples':{
          '4:6':'valid frame only when explicitly entered in a frame field',
          '4:4034':'not a valid collection:home frame',
          '62':'documented chord code only in a chord field',
          '6:2':'valid frame in frame field, not the confirmed chord 62',
          'a#/y034':'a, #, /, y, 034 are visible lexical spans; musical meaning unknown'
       },
       'warnings':[
          'Lexical token classes and offsets are NOT author-confirmed musical meanings.',
          'Digits 034 are one run of ASCII digits; they are not assumed to mean degrees 0,3,4.',
          'Slash is punctuation here; no bass, division, composition, or precedence is inferred.',
          'A frame field is not interchangeable with a chord-code field.',
          'Lean proves a corresponding typed character-label preservation model, not the Python parser or MusicXML.',
          'No compression, cognitive-learning, or runtime advantage is inferred from the lexical representation.'
       ]
    }


if __name__ == '__main__':
    print(json.dumps(report(),ensure_ascii=False,indent=2))
