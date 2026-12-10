#!/usr/bin/env python3
"""Build the offline application ZIP from the current docs tree.
Run from any working directory: python release/build_application_zip.py
"""
import hashlib
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
ROOT=Path(__file__).resolve().parent.parent
DOCS=ROOT/'docs'
OUT=ROOT/'Musical_Coordinates_Application_v1.0.0.zip'
RELEASE_VERSION='1.0.0'
assert (DOCS/'index.html').is_file() and (DOCS/'notation_editor.html').is_file()
assert (DOCS/'application-version.json').is_file() and (DOCS/'release.html').is_file()
LAUNCHER=Path(__file__).with_name('serve_local.py')
QUICK=Path(__file__).with_name('START_HERE.md')
GUIDE=ROOT/'USER_GUIDE_v1.0.0.md'
WINDOWS=Path(__file__).with_name('START_WINDOWS.cmd')
SHELL=Path(__file__).with_name('START_MAC_LINUX.sh')
with ZipFile(OUT,'w',ZIP_DEFLATED) as archive:
    checksum=[]
    for file in sorted(DOCS.rglob('*')):
        if not file.is_file() or '__pycache__' in file.parts or file.suffix == '.pyc': continue
        relative='site/'+file.relative_to(DOCS).as_posix()
        data=file.read_bytes()
        archive.writestr(relative,data)
        checksum.append(f"{hashlib.sha256(data).hexdigest()}  {relative}")
    for file,relative in [(LAUNCHER,'serve_local.py'),(QUICK,'START_HERE.md'),(GUIDE,'USER_GUIDE.md'),(WINDOWS,'START_WINDOWS.cmd'),(SHELL,'START_MAC_LINUX.sh')]:
        data=file.read_bytes(); archive.writestr(relative,data)
        checksum.append(f"{hashlib.sha256(data).hexdigest()}  {relative}")
    archive.writestr('MANIFEST_SHA256.txt','\n'.join(sorted(checksum))+'\n')
print(f'Created {OUT} ({OUT.stat().st_size:,} bytes)')
