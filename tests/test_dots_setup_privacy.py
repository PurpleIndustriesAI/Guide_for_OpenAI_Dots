"""Review the independent public offline companion without external calls."""
from pathlib import Path
from html.parser import HTMLParser
import ast,json,re,unittest,shutil,subprocess,sys,tempfile
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
APP=ROOT/'apps/dots_setup_guide'
OFFICIAL={'help.openai.com','learn.chatgpt.com','status.openai.com'}
class Links(HTMLParser):
 def __init__(self):super().__init__();self.external=[];self.assets=[]
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs)
  if tag=='a' and 'href' in attrs:self.external.append(attrs['href'])
  if tag in ('script','link') and ('src' in attrs or 'href' in attrs):self.assets.append(attrs.get('src',attrs.get('href')))
def official(value):
 p=urlsplit(value)
 return p.scheme=='https' and not p.query and not p.fragment and not p.username and not p.password and (p.netloc in OFFICIAL or p.netloc=='chatgpt.com' and p.path=='/dots')
class PublicSetup(unittest.TestCase):
 def test_catalog_official_only(self):
  d=json.loads((APP/'data.json').read_text());self.assertTrue(all(official(x) for x in d['links'].values()))
 def test_static_html_assets_local(self):
  parser=Links();parser.feed((APP/'index.html').read_text());self.assertTrue(all(official(x) for x in parser.external))
  self.assertTrue(all(re.fullmatch(r'[A-Za-z0-9_.-]+',x) and (APP/x).is_file() for x in parser.assets))
  self.assertIn("connect-src 'none'",(APP/'index.html').read_text())
 def test_no_network_or_persistence_in_planner(self):
  p=ast.parse((APP/'setup_dots.py').read_text())
  names={n.name.split('.')[0] for x in ast.walk(p) if isinstance(x,ast.Import) for n in x.names}|{x.module.split('.')[0] for x in ast.walk(p) if isinstance(x,ast.ImportFrom) and x.module}
  self.assertFalse(names&{'requests','urllib','http','socket','subprocess'})
  for name in ('app.js','setup.js'):
   text=(APP/name).read_text()
   self.assertIsNone(re.search(r'\b(fetch|XMLHttpRequest|WebSocket|sendBeacon|localStorage|sessionStorage|eval)\s*\(',text))
 def test_public_scope_and_release_capabilities(self):
  c=json.loads((APP/'CAPABILITIES.json').read_text())
  for k in ['account_access','provisioning','network_calls','automatic_settings','automatic_schedule_activation','native_host_integration']:self.assertIs(c[k],False)
  self.assertEqual(c['version'],(APP/'VERSION').read_text().strip())
  self.assertIn('local_schedule_manager', (ROOT/'README.md').read_text())
 def test_integrity_verifier_detects_tampered_file(self):
  with tempfile.TemporaryDirectory() as tmp:
   target=Path(tmp)/'package';shutil.copytree(APP,target)
   def run():return subprocess.run([sys.executable,'-B',str(target/'verify_release.py')],capture_output=True)
   self.assertEqual(run().returncode,0)
   with (target/'index.html').open('ab') as f:f.write(b'fictional change')
   self.assertEqual(run().returncode,2)
 def test_integrity_exact_roster(self):
  with tempfile.TemporaryDirectory() as tmp:
   target=Path(tmp)/'package'
   def fresh():
    if target.exists():shutil.rmtree(target)
    shutil.copytree(APP,target)
   def run():return subprocess.run([sys.executable,'-B',str(target/'verify_release.py')],capture_output=True).returncode
   fresh();self.assertEqual(run(),0)
   for name in ('app.js','setup.js','style.css','QWEN.md','tests/test_setup.py'):
    fresh();manifest=target/'CHECKSUMS.sha256'
    manifest.write_text(''.join(row for row in manifest.read_text().splitlines(True) if not row.endswith('  '+name+'\n')))
    (target/name).write_bytes(b'fictional mutation')
    self.assertEqual(run(),2,name)
   fresh();manifest=target/'CHECKSUMS.sha256';rows=manifest.read_text().splitlines(True);manifest.write_text(''.join(rows[:-1])+rows[0]);self.assertEqual(run(),2)
   fresh();(target/'extra.json').write_text('{}');self.assertEqual(run(),2)
   fresh();(target/'tests'/'extra').mkdir();self.assertEqual(run(),2)
   fresh();(target/'style.css').unlink();self.assertEqual(run(),2)
 def test_integrity_rejects_member_and_ancestor_links(self):
  with tempfile.TemporaryDirectory() as tmp:
   target=Path(tmp)/'package';shutil.copytree(APP,target)
   def run():return subprocess.run([sys.executable,'-B',str(target/'verify_release.py')],capture_output=True).returncode
   original=target/'setup.js';saved=Path(tmp)/'setup.js';original.rename(saved)
   try:original.symlink_to(saved)
   except OSError:self.skipTest('symlink unavailable on this host')
   self.assertEqual(run(),2)
   original.unlink();saved.rename(original)
   tests=target/'tests';sub=Path(tmp)/'tests';tests.rename(sub);tests.symlink_to(sub,target_is_directory=True);self.assertEqual(run(),2)
 def test_no_private_identifiers_in_public_docs(self):
  from test_guide_privacy import findings
  for name in ('README.md','CHANGELOG.md','QWEN.md'):
   self.assertFalse(findings((APP/name).read_text()),name)
if __name__=='__main__':unittest.main()
