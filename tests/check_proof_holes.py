"""CI guard: no placeholders, custom axioms, or unsafe code in formal modules."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1] / 'MusicalCoordinates'
for file in ROOT.glob('*.lean'):
    s = file.read_text()
    # Strip Lean comments before inspecting proof code to avoid false positives.
    s = re.sub(r'/\-.*?\-/', '', s, flags=re.S)
    s = re.sub(r'--[^\n]*', '', s)
    for forbidden in ['sorry', 'admit', 'axiom', 'unsafe', 'native_decide']:
        if re.search(r'\b' + forbidden + r'\b', s):
            raise SystemExit(f'Not permitted in public proof: {file.name}: {forbidden}')
print('No proof placeholders or custom axioms in formal modules.')
