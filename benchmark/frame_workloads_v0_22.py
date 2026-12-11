"""Musical Coordinates research v0.22 — fair frame/label workload comparisons.

No cognitive advantage, universal speedup, or source-score accuracy is inferred.
The real-score fixtures are the exact manually normalized v0.21 modeled events.
The imposed modal pivots and synthetic query workloads are experimental, not
historical score transcriptions.

We deliberately measure *primitive model operations* rather than wall time or
string character counts. Displaying both address styles costs one modular
conversion for either a permanent-native or relative-native implementation.
An optimized conventional implementation may retain a shared stable backing
map, matching permanent-point lookup costs exactly.
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import json
from benchmark import polyphonic_corpus_v0_21 as previous
from benchmark import registered_events_v0_16 as v16

CHROMATIC_NAMES = ('Do', 'De', 'Re', 'Ri', 'Mi', 'Fa', 'Fo', 'Sol', 'Sa', 'La', 'Li', 'Ti')
HOME_OFFSETS = (0, 2, 4, 5, 7, 9, 11)
TRIAD_BY_OFFSET = {0:'major', 2:'minor', 4:'minor', 5:'major', 7:'major', 9:'minor', 11:'diminished'}
COLLECTION_NAME = ('C','C#','D','D#','E','F','F#','G','G#','A','A#','B')

@dataclass(frozen=True)
class FrameQuery:
    midi_pitch: int
    origin: int       # parent collection pitch class 0...11
    home: int         # 0...6 (Do...Ti)
    note_id: int
    voice: int

    def __post_init__(self):
        if not 0 <= self.midi_pitch <= 127 or not 0 <= self.origin < 12 or not 0 <= self.home < 7:
            raise ValueError('invalid registered frame query')

    @property
    def address(self) -> int:
        return (self.midi_pitch - self.origin) % 12

    @property
    def relative(self) -> int:
        return (self.address - HOME_OFFSETS[self.home]) % 12

    @property
    def quality(self) -> str | None:
        return TRIAD_BY_OFFSET.get(self.address)


def event_queries(events: list[v16.NoteEvent]) -> list[FrameQuery]:
    v16.validate_passage(events)
    return [FrameQuery(n.midi_pitch, n.collection, n.modal_center-1, n.note_id, n.voice)
            for n in events]


def from_permanent(q: FrameQuery) -> tuple[int,int,str | None]:
    """Native point+home frame; compute relative label on demand."""
    return (q.address, (q.address - HOME_OFFSETS[q.home]) % 12, TRIAD_BY_OFFSET.get(q.address))


def from_relative(q: FrameQuery) -> tuple[int,int,str | None]:
    """Native tonic-relative chromatic offset; reconstruct stable parent point."""
    relative = q.relative
    recovered = (relative + HOME_OFFSETS[q.home]) % 12
    return (recovered, relative, TRIAD_BY_OFFSET.get(recovered))


def from_shared_optimized(q: FrameQuery) -> tuple[int,int,str | None]:
    """Conventional API free to share the very same parent-point index."""
    address = q.address
    return (address, (address - HOME_OFFSETS[q.home]) % 12, TRIAD_BY_OFFSET.get(address))


def eager_relative_trace(queries: list[FrameQuery]) -> dict:
    """An implementation that MATERIALIZES every relative label when home changes.

    A cache is per-score, resets on the first query, and is reused while the
    home is unchanged. Returns the same semantic label tuples as other methods.
    """
    last_home = None
    cache = None
    output = []
    writes = 0
    computations = 0
    reads = 0
    loads = 0
    changes = 0
    for q in queries:
        if q.home != last_home:
            if last_home is not None:
                changes += 1
            cache = [(address - HOME_OFFSETS[q.home]) % 12 for address in range(12)]
            loads += 1
            writes += len(cache)
            computations += len(cache)
            last_home = q.home
        assert cache is not None
        output.append((q.address, cache[q.address], TRIAD_BY_OFFSET.get(q.address)))
        reads += 1
    return dict(queries=len(queries), home_changes=changes,
                frame_loads=loads, materialized_label_writes=writes,
                precomputed_modular_offsets=computations, label_table_reads=reads,
                outputs=output)


def per_work(original: bool) -> dict:
    records={}
    for name, score in previous.scores().items():
        if not original:
            score = previous.change_centers_for_stress(score)
        qs = event_queries(score)
        permanent = list(map(from_permanent, qs))
        relative = list(map(from_relative, qs))
        optimized = list(map(from_shared_optimized, qs))
        eager = eager_relative_trace(qs)
        assert permanent == relative == optimized == eager['outputs']
        records[name] = {
            'events':len(qs),
            'voices':len({q.voice for q in qs}),
            'ocean_events':sum(q.quality is None for q in qs),
            'home_changes':eager['home_changes'],
            'frame_loads':eager['frame_loads'],
            'both_labels_modular_conversions_permanent_native':len(qs),
            'both_labels_modular_conversions_relative_native':len(qs),
            'both_labels_modular_conversions_shared_optimized':len(qs),
            'eager_relative_precomputations':eager['precomputed_modular_offsets'],
            'eager_relative_writes':eager['materialized_label_writes'],
            'eager_relative_table_reads':eager['label_table_reads']
        }
    return records


def synthetic_transition_workload(queries_per_transition:int) -> dict:
    """Every ordered pair of distinct home settings (7*6=42) tested independently.

    Only the post-transition query phase is costed; initial table setup is
    deliberately excluded for EVERY method. One eager update writes 12 slots.
    """
    if not isinstance(queries_per_transition,int) or queries_per_transition < 0:
        raise ValueError('query count must be a nonnegative integer')
    pairs = [(a,b) for a in range(7) for b in range(7) if a != b]
    assert len(pairs) == 42
    queries = [FrameQuery(60 + (i % 12), 0, new, i, 0)
               for old,new in pairs for i in range(queries_per_transition)]
    # A trace restarts for each transition; each new center causes a table refresh.
    eager_offsets = 12*len(pairs)
    return dict(ordered_distinct_modal_transitions=len(pairs),
                queries_per_transition=queries_per_transition,
                total_label_queries=len(queries),
                lazy_relative_modular_conversions=len(queries),
                eager_relative_precomputations=eager_offsets,
                eager_relative_table_writes=eager_offsets,
                eager_relative_table_reads=len(queries),
                comment='Counts are primitive operations, not byte counts or runtime benchmarks.')


def transposition_check(events: list[v16.NoteEvent], semitones:int) -> bool:
    if not isinstance(semitones,int):
        raise ValueError('transpose amount must be an integer')
    for n in events:
        new_pitch=n.midi_pitch+semitones
        if not 0 <= new_pitch <= 127:
            raise ValueError('transpose outside MIDI pitch range')
        before=FrameQuery(n.midi_pitch,n.collection,n.modal_center-1,n.note_id,n.voice)
        after=FrameQuery(new_pitch,(n.collection+semitones)%12,n.modal_center-1,n.note_id,n.voice)
        if (before.address,before.relative,before.quality)!=(after.address,after.relative,after.quality):
            return False
    return True


def report()->dict:
    works=previous.scores()
    original=per_work(True)
    pivots=per_work(False)
    total_events=sum(len(notes) for notes in works.values())
    synthetic=[synthetic_transition_workload(n) for n in (1,4,12,24)]
    return {
        'research_version':'0.22',
        'source_work_count':len(works),
        'source_modeled_events':total_events,
        'source_provenance':'Exactly the same three manually normalized score fixtures as v0.21, not three new works.',
        'chromatic_vocabulary':list(CHROMATIC_NAMES),
        'ocean_offsets':[1,3,6,8,10],
        'per_work_original':original,
        'per_work_analyst_modal_pivots':pivots,
        'synthetic_42_transition_query_loads':synthetic,
        'total_ocean_events':sum(row['ocean_events'] for row in original.values()),
        'fixed_point_quality_lookup':{
            'permanent_native_shared_map_lookups_per_continent_query':1,
            'optimized_conventional_shared_map_lookups_per_continent_query':1,
            'ocean_quality':'undefined unless an explicit construction/quality convention is supplied'
        },
        'fair_cost_symmetry':{
            'show_both_label_types_native_permanent_modular_conversions_per_event':1,
            'show_both_label_types_native_relative_modular_conversions_per_event':1,
            'relative_only_native_relative':0,
            'relative_only_native_permanent':1,
            'permanent_only_native_permanent':0,
            'permanent_only_native_relative':1,
            'optimized_shared_stable_backing_map_can_tie_permanent':True
        },
        'qualifications':[
            'The operation counts are for precisely specified algorithms, not universal runtimes or learning costs.',
            'Original three works have no authored modal-home pivots in these model fixtures; stress pivots are invented for this experiment.',
            'A 12-position chromatic offset is not a complete traditional notation with enharmonic spelling.',
            'The triad dictionary is meaningful only on seven diatonic continent addresses; ocean entries remain undefined.',
            'A materialized table trades additional precomputations and writes for cheaper per-query lookup.',
            'Optimized conventional notation may use the same seven-point or twelve-position dictionary, removing a unique advantage.',
            'No note-by-note independent score transcription audit or human-learning experiment has been performed.',
            'These tests preserve modeled note events and frame properties, not all notation, articulations, or audio.',
            'Lean proof candidates require compilation in GitHub Actions before being called verified.'
        ]
    }

if __name__=='__main__':
    print(json.dumps(report(),indent=2,ensure_ascii=False))
