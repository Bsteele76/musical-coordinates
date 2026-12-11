"""Research v0.34: proposed, evidence-based relative chord modification grammar.

This is a NEW frozen experimental grammar, not a claim about unresolved Excel
``034`` spellings. All ordinary offsets are CONTINENT (solfa-position) steps,
not semitones. A leading '-' reverses the direction of *every* subsequent
relative offset; a '-' after the stack indicates deletion in that direction.

Accepted examples (collection clock and modal home are shared context):
    x       default Sol triad
    x3      regular Sol seventh
    -x3     reverse Sol stack
    x25     triad with an additional point at offset 5
    x3-4    regular seventh minus offset-4 point
    -x3-4   reverse stack, delete the point 4 *backward* from Sol
    x32^1   replace existing offset-2 point, one octave above its base register
    x3+2^1 retain existing offset-2 point and add an octave-higher copy
    a>p     La-through-Mi modal-range stack (count 0..6)

The decoder preserves written construction instructions, distinguishing
structural equivalence (same resulting pitch/relative registered voices) from
provenance equivalence (same original construction program).

Not covered: unratified historic slash and 034 codes, ocean-root grammar,
chromatic accidental-edit syntax, MIDI timing, instrumentation, microtonality.
The pre-existing v0.32/v0.33 experimental APIs remain available unchanged.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from itertools import product
from pathlib import Path
import csv
import json

LETTERS = 'idpyxan'
S7 = (0, 2, 4, 5, 7, 9, 11)


def checked_point(c: str) -> int:
    if len(c) != 1 or c not in LETTERS:
        raise ValueError(f'not one of the seven confirmed modal point letters: {c!r}')
    return LETTERS.index(c)


def point_name(zero_index: int) -> str:
    return LETTERS[zero_index % 7]


def bounded_jumps(root: int, endpoint: int, direction: int) -> int:
    """Unique regular jump count 0..6 for a known starting point/direction."""
    if direction not in (-1, 1):
        raise ValueError('direction must be -1 or +1')
    return next(j for j in range(7) if (root + direction * 2 * j) % 7 == endpoint)


@dataclass(frozen=True)
class Edit:
    """Operation and root-relative continental offset, 0..6.

    'add' and 'delete' have implicit octave shift zero.
    'move' is an octave displacement of an already-present unique point, or
    an off-stack addition at that registered offset.
    'duplicate' requires a pre-existing occurrence of this relative point.
    """
    kind: str
    distance: int
    octaves: int = 0

    def __post_init__(self):
        if self.kind not in ('add', 'delete', 'move', 'duplicate'):
            raise ValueError('unknown edit kind')
        if type(self.distance) is not int or self.distance not in range(7):
            raise ValueError('each extra distance must be a single digit 0..6')
        if type(self.octaves) is not int or not -4 <= self.octaves <= 4:
            raise ValueError('octave exponent must be an integer -4..+4')
        if self.kind in ('add', 'delete') and self.octaves != 0:
            raise ValueError('plain additions/deletions have no exponent')
        if self.kind == 'move' and self.octaves == 0:
            raise ValueError('an octave replacement needs nonzero exponent')


@dataclass(frozen=True)
class ChordProgram:
    root: int  # 0..6, index of permanent point in seven-point collection
    direction: int  # +1 clockwise, -1 counterclockwise
    form: str  # default, stack, or range
    jumps: int  # bounded 0..6, zero means just the root
    edits: tuple[Edit, ...] = ()

    def __post_init__(self):
        if type(self.root) is not int or self.root not in range(7):
            raise ValueError('root must be a permanent seven-point address')
        if self.direction not in (-1, 1):
            raise ValueError('direction must be +1 or -1')
        if self.form not in ('default', 'stack', 'range'):
            raise ValueError('unknown chord construction method')
        if type(self.jumps) is not int or self.jumps not in range(7):
            raise ValueError('regular stack bounded to 0..6 jumps')
        if self.form == 'default' and self.jumps != 2:
            raise ValueError('a point-only chord defaults to a triad')
        if not isinstance(self.edits, tuple) or any(not isinstance(e, Edit) for e in self.edits):
            raise ValueError('edits must be an immutable tuple of Edit records')
        if self.form == 'default' and self.edits and self.edits[0].kind in ('add','move'):
            raise ValueError('bare trailing digit after point is a STACK count; use explicit stack size')

    @property
    def provenance(self) -> tuple:
        return (self.root, self.direction, self.form, self.jumps, self.edits)


def parse(text: str) -> ChordProgram:
    """Parse EXACTLY the documented syntax; reject unknown/ambiguous edits.

    Prefix sign belongs to the root. Subsequent '-' belongs to a deletion.
    Because all other distances are single digits 0..6, no '+' is needed
    unless explicitly duplicating a currently present relative point.
    """
    if type(text) is not str or not text or any(c.isspace() for c in text):
        raise ValueError('a compact chord program is one nonempty whitespace-free token')
    i = 0
    direction = 1
    if text.startswith('-'):
        direction = -1
        i += 1
    if i == len(text):
        raise ValueError('missing point letter')
    root = checked_point(text[i])
    i += 1
    if i < len(text) and text[i] == '>':
        i += 1
        if i >= len(text):
            raise ValueError('modal range needs an endpoint')
        endpoint = checked_point(text[i])
        i += 1
        form = 'range'
        jumps = bounded_jumps(root, endpoint, direction)
    elif i < len(text) and text[i] in '0123456':
        jumps = int(text[i])
        i += 1
        form = 'stack'
    else:
        form = 'default'
        jumps = 2
    edits = []
    while i < len(text):
        prefix = ''
        if text[i] in '+-':
            prefix = text[i]
            i += 1
        if i >= len(text) or text[i] not in '0123456':
            raise ValueError('expected relative continent distance 0..6')
        dist = int(text[i]); i += 1
        exponent = None
        if i < len(text) and text[i] == '^':
            if prefix == '-':
                raise ValueError('deletion cannot contain an octave exponent')
            i += 1
            sign = 1
            if i < len(text) and text[i] in '+-':
                sign = -1 if text[i] == '-' else 1
                i += 1
            if i >= len(text) or text[i] not in '1234':
                raise ValueError('nonzero octave exponent limited to 1..4')
            exponent = sign * int(text[i]); i += 1
            # A single-digit exponent is intentional in this frozen grammar.
            if i < len(text) and text[i].isdigit():
                raise ValueError('octave exponent must be one digit')
        if prefix == '-':
            edit = Edit('delete', dist)
        elif prefix == '+':
            edit = Edit('duplicate', dist, exponent or 0)
        elif exponent is not None:
            edit = Edit('move', dist, exponent)
        else:
            edit = Edit('add', dist)
        edits.append(edit)
    program = ChordProgram(root, direction, form, jumps, tuple(edits))
    realize(program)  # enforce semantic validity in addition to lexical syntax
    return program


def format_program(program: ChordProgram) -> str:
    """Serialize the *authored procedure*, not a sound-only normalization."""
    prefix = '-' if program.direction < 0 else ''
    out = prefix + point_name(program.root)
    if program.form == 'stack':
        out += str(program.jumps)
    elif program.form == 'range':
        out += '>' + point_name(program.root + program.direction * 2 * program.jumps)
    for e in program.edits:
        suffix = '' if not e.octaves else '^' + str(e.octaves)
        if e.kind == 'delete':
            out += '-' + str(e.distance)
        elif e.kind == 'duplicate':
            out += '+' + str(e.distance) + suffix
        elif e.kind == 'move':
            out += str(e.distance) + suffix
        else:
            out += str(e.distance)
    return out


@dataclass(frozen=True)
class RelativeVoice:
    distance: int  # from source root, in signed-direction continent steps
    octave_adjustment: int = 0


def realize(program: ChordProgram) -> tuple[RelativeVoice, ...]:
    """Execute a chord construction; preserve ordering and duplicate voices."""
    voices = [RelativeVoice(2 * j, 0) for j in range(program.jumps + 1)]
    for edit in program.edits:
        matches = [i for i,v in enumerate(voices) if v.distance == edit.distance]
        if edit.kind == 'add':
            if matches:
                raise ValueError('bare offset must be absent; use + for a deliberate duplicate')
            voices.append(RelativeVoice(edit.distance))
        elif edit.kind == 'duplicate':
            if not matches:
                raise ValueError('the + operator is reserved for copying an existing point')
            voices.append(RelativeVoice(edit.distance, edit.octaves))
        elif edit.kind == 'delete':
            if len(matches) != 1:
                raise ValueError('deletion requires one uniquely identified occurrence')
            voices.pop(matches[0])
        elif edit.kind == 'move':
            if len(matches) > 1:
                raise ValueError('octave replacement on doubled point needs a voice ID (not v0.34)')
            if len(matches) == 1:
                old = voices[matches[0]]
                voices[matches[0]] = RelativeVoice(edit.distance, old.octave_adjustment + edit.octaves)
            else:
                # A new off-stack point can be positioned in a different octave.
                voices.append(RelativeVoice(edit.distance, edit.octaves))
    if not voices:
        raise ValueError('a chord must have at least one sounding voice')
    if len(voices) > 16:
        raise ValueError('at most 16 voices are represented in this research grammar')
    return tuple(voices)


def extended_semitones(n: int) -> int:
    """Lift seven fixed solfa locations across registered octaves."""
    if type(n) is not int:
        raise ValueError('integer continent location required')
    return S7[n % 7] + 12 * (n // 7)


def collection_origin(clock: int) -> int:
    if type(clock) is not int or clock not in range(1,13):
        raise ValueError('collection clock must be 1..12')
    return (clock - 4) % 12


def registered_midi(program: ChordProgram, clock: int, root_octave: int = 4) -> tuple[int, ...]:
    """Resolve relative notes to MIDI using a declared root octave.

    root_octave=4 means the region beginning C4, i.e. MIDI note 60.
    Relative octave changes are measured from each point's unmodified
    seven-point construction location, not from an absolute note name.
    """
    if type(root_octave) is not int or not -2 <= root_octave <= 9:
        raise ValueError('bad absolute register declaration')
    base = 12 * (root_octave + 1) + collection_origin(clock)
    output = tuple(base + extended_semitones(program.root + program.direction * v.distance)
                   + 12 * v.octave_adjustment for v in realize(program))
    if any(not 0 <= x <= 127 for x in output):
        raise ValueError('registered MIDI note out of range')
    return output


def relative_signature(program: ChordProgram, ordered: bool = False) -> tuple:
    """The sound-level RELATIVE VOICING signature (not authored provenance).

    We hold the chosen root and direction fixed for comparisons. Sorting
    discards *voice order*, so callers needing that must set ordered=True.
    """
    voices = tuple((x.distance, x.octave_adjustment) for x in realize(program))
    return (program.root, program.direction, voices if ordered else tuple(sorted(voices)))


def pitch_class_signature(program: ChordProgram, clock: int) -> tuple[int, ...]:
    return tuple(sorted(n % 12 for n in registered_midi(program, clock)))


def _target_octaves(program: ChordProgram) -> dict[int, list[int]]:
    result: dict[int,list[int]] = {}
    for v in realize(program):
        result.setdefault(v.distance, []).append(v.octave_adjustment)
    return result


def _construct_candidate(root: int, direction: int, j: int, form: str,
                         target: dict[int,list[int]]) -> ChordProgram:
    """Construct a short, deterministically ordered edit program from a base."""
    base = set(range(0, 2*j+1, 2))
    edits: list[Edit] = []
    for d in sorted(base):
        options = sorted(target.get(d,[]), key=lambda q:(q!=0, len(str(q)), q))
        if not options:
            edits.append(Edit('delete',d))
            continue
        if 0 in options:
            options.remove(0)  # retained original note
        else:
            q = options.pop(0)
            if q != 0:
                edits.append(Edit('move',d,q))
        edits.extend(Edit('duplicate',d,q) for q in options)
    for d in sorted(set(target)-base):
        vals = sorted(target[d], key=lambda q:(q!=0,len(str(q)),q))
        first = vals.pop(0)
        edits.append(Edit('add',d) if first==0 else Edit('move',d,first))
        edits.extend(Edit('duplicate',d,q) for q in vals)
    return ChordProgram(root,direction,form,j,tuple(edits))


def optimize(program: ChordProgram, *, preserve_authored: bool = False,
             preserve_voice_order: bool = True) -> str:
    """Bounded minimum-character search among construction-equivalent sounds.

    The root AND direction are held fixed. By default, comparisons preserve
    the exact ordered relative registered voices by default (not the
    author's procedure). Set preserve_voice_order=False to permit pitch-multiset
    equivalence. To preserve original intent, use preserve_authored=True.
    """
    if preserve_authored:
        return format_program(program)
    target_sig = relative_signature(program, ordered=preserve_voice_order)
    target = _target_octaves(program)
    choices = []
    for j in range(7):
        for method in ('default','stack','range'):
            if method == 'default' and j != 2:
                continue
            try:
                candidate = _construct_candidate(program.root,program.direction,j,method,target)
                if relative_signature(candidate,ordered=preserve_voice_order)!=target_sig:
                    continue
                symbol = format_program(candidate)
                if parse(symbol)!=candidate:
                    continue
                deletions = sum(e.kind=='delete' for e in candidate.edits)
                # At equal length prefer building the longer stack and
                # removing a tone over spelling an extra note manually.
                choices.append((len(symbol), -deletions, -j, symbol))
            except ValueError:
                continue
    # Original is always a safe fallback even if it has operations or order
    # not reproducible by the bounded base+edits normal form.
    original = format_program(program)
    choices.append((len(original), 0, 0, original))
    return min(choices)[3]



def encode_passage(clock: int, home: int, programs: tuple[ChordProgram,...],
                   *, compact: bool = False, preserve_authored: bool = False) -> str:
    """One context per PASSAGE, never per chord.

    Compact mode preserves the sounded relative registered VOICE MULTISET,
    not the author's original construction procedure. Preserve provenance
    with `preserve_authored=True`.
    """
    collection_origin(clock)
    if type(home) is not int or home not in range(1,8):
        raise ValueError('modal home must be 1..7')
    if not programs or any(not isinstance(p,ChordProgram) for p in programs):
        raise ValueError('passage requires one or more typed chords')
    labels = [optimize(p, preserve_authored=preserve_authored) if compact else format_program(p)
              for p in programs]
    return f'{clock}:{home};'+'|'.join(labels)


def decode_passage(text: str) -> tuple[int,int,tuple[ChordProgram,...]]:
    if type(text) is not str or text.count(';')!=1:
        raise ValueError('a passage must have one shared context header')
    header,body=text.split(';')
    if header.count(':')!=1:
        raise ValueError('passage header must specify clock:home')
    clock_s,home_s=header.split(':')
    if not clock_s.isdigit() or not home_s.isdigit() or str(int(clock_s))!=clock_s or str(int(home_s))!=home_s:
        raise ValueError('noncanonical context header')
    clock,home=int(clock_s),int(home_s)
    collection_origin(clock)
    if home not in range(1,8):
        raise ValueError('modal home must be 1..7')
    if not body or any(not item for item in body.split('|')):
        raise ValueError('a passage requires one or more chord tokens')
    return clock,home,tuple(parse(item) for item in body.split('|'))


def fixture_programs() -> list[tuple[str,str]]:
    """Named cases, including examples sourced directly from conversation."""
    return [
        ('regular triad','x'), ('explicit triad','x2'),
        ('regular seventh','x3'), ('regular ninth','a4'),
        ('upward omitted fifth','x3-4'), ('short stack add upper','x16'),
        ('add off-stack note','x25'), ('redundant long construction','x26'),
        ('reverse seventh','-x3'), ('reverse omit offset four','-x3-4'),
        ('reverse short construction','-x16'), ('reverse add','-x25'),
        ('octave replacement','x32^1'), ('downward octave replacement','x32^-1'),
        ('explicit octave doubling','x3+2^1'), ('same-register doubling','x3+2'),
        ('add non-stack shifted octave','x25^1'),
        ('modal range','a>p'), ('reverse modal range','-x>a'),
        ('point plus distances','p21'),
    ]


def benchmark() -> tuple[dict, list[dict]]:
    rows: list[dict] = []
    for clock,root,direction,jumps in product(range(1,13),range(7),(-1,1),range(7)):
        prefix = '-' if direction<0 else ''
        root_symbol = LETTERS[root]
        expressions = [prefix+root_symbol+str(jumps)]
        if jumps==2:
            expressions.append(prefix+root_symbol)
        # Potential add/remove operations; only include well-formed ones.
        for distance in range(7):
            if distance in range(0,2*jumps+1,2):
                if jumps>0:
                    expressions.append(prefix+root_symbol+str(jumps)+'-'+str(distance))
                expressions.append(prefix+root_symbol+str(jumps)+str(distance)+'^1')
                expressions.append(prefix+root_symbol+str(jumps)+'+'+str(distance)+'^1')
            else:
                expressions.append(prefix+root_symbol+str(jumps)+str(distance))
        for expression in expressions:
            try:
                a = parse(expression)
                old = format_program(a)
                compact = optimize(a)
                b = parse(compact)
                assert relative_signature(a,ordered=True) == relative_signature(b,ordered=True)
                assert pitch_class_signature(a,clock)==pitch_class_signature(b,clock)
                assert len(compact) <= len(old)
                # A full-source preservation encoder must return exactly the
                # instructions the user actually entered.
                assert optimize(a,preserve_authored=True)==old
                rows.append({'clock':clock,'root':root_symbol,'direction':direction,
                             'form':a.form,'authored':old,'compact':compact,
                             'authored_characters':len(old),'compact_characters':len(compact),
                             'saved':len(old)-len(compact),
                             'voices':len(realize(a))})
            except ValueError:
                # Some generated expressions are invalid (e.g. omission of the
                # sole root). They are not counted as valid test cases.
                continue
    savings = sum(r['saved'] for r in rows)
    examples = {}
    for caption,expr in fixture_programs():
        p = parse(expr)
        examples[caption] = {'authored':expr,'compact':optimize(p),
            'relative_voices':[(v.distance,v.octave_adjustment) for v in realize(p)],
            'midi_in_c_at_root_octave_4':list(registered_midi(p,4))}
    # Context and home are declared once for all chords, as in prior
    # passage-level comparisons. Modal home changes do not alter the chord.
    sampled = tuple(parse(s) for s in ('i','a','x3-4','p2','-x32^1','a>p'))
    passage_cases=0
    passage_chars_before=passage_chars_after=0
    for clock,home in product(range(1,13),range(1,8)):
        authored=encode_passage(clock,home,sampled)
        compact=encode_passage(clock,home,sampled,compact=True)
        ck,hm,unpacked=decode_passage(authored)
        compact_ck,compact_hm,optimized=decode_passage(compact)
        assert (ck,hm)==(clock,home)==(compact_ck,compact_hm)
        assert unpacked==sampled
        for p,q in zip(unpacked,optimized):
            assert relative_signature(p,ordered=True)==relative_signature(q,ordered=True)
            assert pitch_class_signature(p,clock)==pitch_class_signature(q,clock)
        passage_cases+=1
        passage_chars_before+=len(authored)
        passage_chars_after+=len(compact)
    summary = {'version':'0.34', 'scope':'bounded new proposed grammar; same root and direction',
               'shared_context_passages':passage_cases,
               'shared_passage_authored_characters':passage_chars_before,
               'shared_passage_compact_characters':passage_chars_after,
               'cases':len(rows),'authored_characters':sum(r['authored_characters'] for r in rows),
               'compact_characters':sum(r['compact_characters'] for r in rows),
               'characters_saved':savings, 'strict_improvements':sum(r['saved']>0 for r in rows),
               'ties':sum(r['saved']==0 for r in rows),
               'examples':examples,
               'limitations':['no original Excel 034 interpretations','no timing or instrumentation',
                              'not a comparison to all conventional notation',
                              'not complete source-preserving compression when compact mode is chosen']}
    return summary, rows


def main() -> None:
    out = Path(__file__).resolve().parents[1] / 'results'
    out.mkdir(exist_ok=True)
    report, rows = benchmark()
    (out/'canonical_chord_grammar_v0_34.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    with (out/'canonical_chord_grammar_v0_34.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)
    print(json.dumps({k:v for k,v in report.items() if k!='examples' and k!='limitations'},indent=2))


if __name__=='__main__':
    main()
