"""Check the exact local release roster and bytes; not publisher authentication."""
from pathlib import Path
import hashlib, re, stat, sys

ROOT=Path(__file__).resolve().parent
EXPECTED=frozenset({
 'CAPABILITIES.json','CHANGELOG.md','LICENSE','QWEN.md','README.md','VERSION',
 'app.js','build_data.py','data.js','data.json','example-config.json',
 'example-schedule.json','index.html','setup.js','setup_dots.py','style.css',
 'tests/browser_fixture.py','tests/test_setup.py','tests/test_setup_js.mjs','verify_release.py',
})
MANIFEST='CHECKSUMS.sha256'

def ordinary(path, directory=False):
 info=path.lstat()
 return (not stat.S_ISLNK(info.st_mode)
         and not (getattr(info,'st_file_attributes',0)&getattr(stat,'FILE_ATTRIBUTE_REPARSE_POINT',0x400))
         and (stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode))
         and path.resolve().is_relative_to(ROOT))

def exact_roster():
 """One declared directory and exactly 21 regular members; no link traversal."""
 if not ordinary(ROOT,True):return False
 if {p.name for p in ROOT.iterdir()} != ({p for p in EXPECTED if '/' not in p}|{MANIFEST,'tests'}):return False
 tests=ROOT/'tests'
 if not ordinary(tests,True):return False
 if {p.name for p in tests.iterdir()} != {p.split('/')[1] for p in EXPECTED if p.startswith('tests/')}:return False
 return all(ordinary(ROOT/name) for name in EXPECTED|{MANIFEST})

def verify():
 try:
  if not exact_roster():return False
  manifest=ROOT/MANIFEST
  if manifest.stat().st_size>8192:return False
  rows=manifest.read_text(encoding='ascii').splitlines()
  if len(rows)!=len(EXPECTED):return False
  seen=set()
  for row in rows:
   m=re.fullmatch(r'([0-9a-f]{64})  ([A-Za-z0-9_./-]+)',row)
   if not m:return False
   digest,name=m.groups()
   if name not in EXPECTED or name in seen:return False
   seen.add(name)
   p=ROOT/name
   if not ordinary(p):return False
   if hashlib.sha256(p.read_bytes()).hexdigest()!=digest:return False
  return seen==EXPECTED and exact_roster()
 except (OSError,ValueError,RuntimeError):return False

if __name__=='__main__':
 ok=verify();print('Exact local release files verified.' if ok else 'Release verification held.');raise SystemExit(0 if ok else 2)
