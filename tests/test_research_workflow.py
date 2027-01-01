"""Orion: deterministic public documentation and scope checks."""
import json,re,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ResearchWorkflow(unittest.TestCase):
 def test_index_routes(self):
  c=json.loads((ROOT/'catalog.json').read_text());ids={x['id']:x for x in c['topics']}
  self.assertEqual(c['edition'],'1.5.0')
  self.assertEqual(ids['GUIDE46']['document'],'docs/CAD_MACHINING_LIVE.md')
  self.assertEqual(ids['GUIDE47']['document'],'docs/DEEP_RESEARCH_PLAYBOOK.md')
  for f in ('README.md','docs/AI_GUIDE_BOOTSTRAP.md','docs/LLM_WIKI.md','docs/PROMPTS.md','docs/MIND_MAP.md'):
   v=(ROOT/f).read_text()
   self.assertIn('CAD_MACHINING_LIVE.md',v); self.assertIn('DEEP_RESEARCH_PLAYBOOK.md',v)
 def test_reader_and_agent(self):
  s=(ROOT/'docs/DEEP_RESEARCH_PLAYBOOK.md').read_text()
  self.assertLess(s.index('## Find authoritative sources'),s.index('## Machine instructions'))
  for x in ('gh search repos','gh search code','gh search issues','gh release list','older GitHub search engine','publication or revision date','stronger available model','/model','/status','observed in a test','independent work'):
   self.assertIn(x,s)
  self.assertIn('192.0.2.1',s);self.assertNotIn('127.0.0.1',s)
 def test_model_correction(self):
  s=(ROOT/'docs/MODEL_ROUTING.md').read_text()
  for x in ('When your AI needs a stronger model','Speak up when observed evidence','failed check','cost or usage implication','retest','tool access as a reasoning problem','Pro in ChatGPT Work'):
   self.assertIn(x,s)
 def test_cad_preview_available(self):
  self.assertTrue((ROOT/'docs/CAD_PLATE_PREVIEW.svg').exists())
  s=(ROOT/'docs/CAD_MACHINING_LIVE.md').read_text();self.assertIn('CAD_PLATE_PREVIEW.svg',s);self.assertIn('135 and 150 degrees',s)
if __name__=='__main__':unittest.main()
