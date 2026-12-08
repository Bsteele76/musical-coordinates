"""Small machine-readable v0.2 invariance test report; standard Python only."""
from __future__ import annotations
import json
from pathlib import Path
from model import Frame, Context, S7, O7, P5, decode_all_addresses, pent_to_pivot_ocean, ocean_pivot_pitches, pent_pitches

address_checks = 0
transposition_checks = 0
mode_checks = 0
for frame,max_modes in ((Frame.SOLFA7,7),(Frame.PENT5,5)):
    for k in range(12):
        table=decode_all_addresses(Context(frame,k))
        assert len(table)==len(set(table.values()))==12
        address_checks += 1
        for t in range(12):
            table2=decode_all_addresses(Context(frame,(k+t)%12))
            for name, val in table.items():
                assert table2[name] == (val+t)%12
                transposition_checks += 1
        for m in range(1,max_modes+1):
            assert decode_all_addresses(Context(frame,k,m)) == table
            mode_checks += 1
assert all(pent_pitches(k)==ocean_pivot_pitches(k) for k in range(12))
rotation_solutions=[t for t in range(12) if {(o+t)%12 for o in O7}==set(P5)]
assert rotation_solutions==[6]
result={
  'version':'0.2', 'status':'finite tests only, NOT Lean kernel verification',
  'S7':list(S7),'O7':list(O7),'P5':list(P5),
  'unique_ocean_to_major_pent_rotation_semitones':rotation_solutions,
  'collection_cases_checked':12,
  'distinct_address_tables_checked':address_checks,
  'individual_transposition_label_checks':transposition_checks,
  'mode_invariance_table_checks':mode_checks,
  'pivoted_ocean_map_for_C_pent':pent_to_pivot_ocean(0),
}
out=Path(__file__).resolve().parents[1]/'results'/'verification.json'
out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
