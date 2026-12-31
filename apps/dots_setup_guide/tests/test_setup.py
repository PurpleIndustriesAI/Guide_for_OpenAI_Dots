"""Offline deterministic source tests. No account or network."""
import json,os,pathlib,subprocess,sys,tempfile,unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import setup_dots as s
class Setup(unittest.TestCase):
 def cfg(self,**over):return {**s.DATA['defaults'],**over}
 def call(self,*args):
  return subprocess.run([sys.executable,'-B',str(ROOT/'setup_dots.py'),*map(str,args)],capture_output=True,text=True)
 def test_dry_run_no_write(self):
  with tempfile.TemporaryDirectory() as tmp:
   old=os.getcwd()
   try:
    os.chdir(tmp);r=self.call('--dry-run');self.assertEqual(r.returncode,0);self.assertEqual(json.loads(r.stdout)['status'],'local_draft_only');self.assertEqual(list(pathlib.Path(tmp).iterdir()),[])
   finally:os.chdir(old)
 def test_all_platforms_roles_and_interface(self):
  for platform in s.DATA['platforms']:
   for role in s.DATA['roles']:
    for client in ['desktop_web','desktop_app']:
     c=self.cfg(platform=platform,role=role,client=client)
     if client=='desktop_app' and platform not in ('windows','macos'):
      with self.assertRaisesRegex(s.Invalid,'select_desktop_web_on_linux'):s.plan(c)
     else:self.assertEqual(s.plan(c)['status'],'local_draft_only')
 def test_exact_schema_and_fields(self):
  for c in [self.cfg(schema=True),self.cfg(schema=2),self.cfg(platform='other'),self.cfg(role='admin'),self.cfg(client='mobile_web'),self.cfg(template='unknown'),{**self.cfg(),'token':'fictional'}]:
   with self.assertRaises(s.Invalid):s.checked(c)
 def test_schedule_detached_and_valid(self):
  c=self.cfg(schedule={'cadence':'daily','time':'09:00','timezone':'UTC','days':7});p=s.plan(c);c['schedule']['days']=2
  self.assertEqual(p['schedule_draft']['duration_days'],7);self.assertTrue(p['schedule_draft']['activation_required']);self.assertEqual(p['schedule_draft']['status'],'draft_not_scheduled')
 def test_invalid_schedule(self):
  good={'cadence':'daily','time':'09:00','timezone':'UTC','days':7}
  for wrong in [{'cadence':'minute'},{'time':'24:00'},{'time':'09:99'},{'timezone':'unknown'},{'days':True},{'days':91},{'days':0},{'password':'fictional'}]:
   with self.assertRaises(s.Invalid):s.checked(self.cfg(schedule={**good,**wrong}))
 def test_duplicate_malformed_and_oversize_config(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=pathlib.Path(tmp)/'config.json'
   for data in [b'{"schema":1,"schema":1}',b'{"schema":NaN}',b'\xff',b'x'*(s.MAX_CONFIG+1)]:
    p.write_bytes(data);r=self.call('--config',p,'--validate');self.assertEqual(r.returncode,2);self.assertEqual(json.loads(r.stderr)['status'],'held')
 def test_explicit_export_no_overwrite(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=pathlib.Path(tmp)/'new.json';r=self.call('--config',ROOT/'example-schedule.json','--export-schedule',p);self.assertEqual(r.returncode,0);raw=p.read_bytes()
   self.assertEqual(json.loads(raw)['status'],'draft_not_scheduled')
   r=self.call('--config',ROOT/'example-schedule.json','--export-schedule',p);self.assertEqual(r.returncode,2);self.assertEqual(p.read_bytes(),raw)
 def test_no_schedule_no_file(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=pathlib.Path(tmp)/'new.json';r=self.call('--export-schedule',p);self.assertEqual(r.returncode,2);self.assertFalse(p.exists())
 def test_guard_link_config(self):
  if not hasattr(os,'symlink'):self.skipTest('symlink not exposed')
  with tempfile.TemporaryDirectory() as tmp:
   p=pathlib.Path(tmp)/'link.json'
   try:p.symlink_to(ROOT/'example-config.json')
   except OSError:self.skipTest('symlink unavailable on this host')
   self.assertEqual(self.call('--config',p,'--validate').returncode,2)
 def test_capabilities_truthful(self):
  r=self.call('--capabilities');c=json.loads(r.stdout)
  for field in ('network_calls','account_access','provisioning','automatic_settings','automatic_schedule_activation','native_host_integration'):self.assertIs(c[field],False)
 def test_default_is_valid(self):self.assertIn(s.default_config()['platform'],s.DATA['platforms'])
if __name__=='__main__':unittest.main()
