"""OpenAI source assistant, exact served model unavailable: fictional CAD math and scope."""
import json,math,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class CADWorkflow(unittest.TestCase):
 def test_fixture_geometry_independent(self):
  f=json.loads((ROOT/'docs/CAD_PLATE_FIXTURE.json').read_text())
  self.assertEqual(f['units'],'mm');self.assertEqual(f['hole_centers_xy'],[[15,20],[45,20]])
  for state in ('before','after'):
   x,y=f[state]['corner_top_xy'];u,v=f[state]['corner_right_xy'];delta_y=y-v;delta_x=u-x
   angle=math.degrees(math.atan2(delta_y,delta_x))
   volume=(60*40-delta_x*delta_y/2-2*math.pi*3**2)*6
   self.assertAlmostEqual(angle,f[state]['angle_deg'],places=5)
   self.assertAlmostEqual(volume,f[state]['volume_mm3'],places=4)
   for cx,cy in f['hole_centers_xy']:
    self.assertGreater(min(cx,60-cx,cy,40-cy),3)
    # Signed distance from diagonal, toward the retained lower-left polygon.
    self.assertGreater(((u-x)*(y-cy)-(y-v)*(cx-x))/math.hypot(u-x,y-v),3)
  self.assertEqual(f['undo_expected'],'before');self.assertEqual(f['repeat_expected'],'after')
 def test_fixture_no_native_or_manufacturing_claim(self):
  f=json.loads((ROOT/'docs/CAD_PLATE_FIXTURE.json').read_text())
  self.assertIsNone(f['manufacturing_tolerances'])
  for key in ('actual_cad_run','actual_export','actual_manufacturing'):self.assertIs(f[key],False)
 def test_exact_selection_and_reversible_edit(self):
  s=(ROOT/'docs/CAD_MACHINING_LIVE.md').read_text()
  for t in ('CAD selection and measurements are the source of geometry identity','not a model coordinate','one writer','read the actual resulting dimension','undo the exact action','Do not replay an uncertain mutation','reopen each actual file'):
   self.assertIn(t.casefold(),s.casefold())
 def test_exports_and_scope(self):
  s=(ROOT/'docs/CAD_MACHINING_LIVE.md').read_text()
  for t in ('STEP','STL','3MF','No CAD app session','not manufacturing tolerances','No upload, machine connection','virtual check as a manufactured part'):
   self.assertIn(t,s)
 def test_index_human_first(self):
  s=(ROOT/'docs/CAD_MACHINING_LIVE.md').read_text();self.assertLess(s.index('Imagine drawing'),s.index('## Instructions for the AI'))
  self.assertIn('](docs/CAD_MACHINING_LIVE.md)',(ROOT/'README.md').read_text())
  self.assertEqual(next(x['document'] for x in json.loads((ROOT/'catalog.json').read_text())['topics'] if x['id']=='GUIDE46'),'docs/CAD_MACHINING_LIVE.md')
if __name__=='__main__':unittest.main()
