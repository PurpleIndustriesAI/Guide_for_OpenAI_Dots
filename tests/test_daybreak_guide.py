"""Astra static reference checks; no enrollment, model or security tool calls."""
import json
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
class DaybreakGuide(unittest.TestCase):
 def setUp(self):self.doc=(ROOT/'docs/DAYBREAK_TRUSTED_ACCESS.md').read_text()
 def test_individual_scope_and_physical_security(self):
  for s in ('at least 18','eligible paid personal account','physical FIDO2 security key','second key or passkey','backup options only','physical security key for the session','Individual approval does not include API access','do not assume'):
   self.assertIn(s.lower(),self.doc.lower())
 def test_organization_and_model_tier_boundaries(self):
  for s in ('Red is not an individual upgrade','managed encrypted','SMS and authenticator codes do not meet','GPT 6.3 Astra | Standard | Standard','Additional model approval required','Blue alone outside that organization','Chat Completions uses standard safeguards','Private Safety Processing','does not switch the model'):
   self.assertIn(s,self.doc)
 def test_dated_future_changes_and_costs(self):
  for s in ('January 4, 2027','January 19, 2027','January 30, 2027','February 1, 2027','without an exact UTC activation hour','unknown from the reviewed pages','$20 input, $2 cached input and $100 output','$40 input, $2 cached input and $200 output'):
   self.assertIn(s,self.doc)
 def test_source_navigation_and_bounded_defense(self):
  for p in ('README.md','docs/LLM_WIKI.md','docs/MIND_MAP.md'):self.assertIn('DAYBREAK_TRUSTED_ACCESS.md',(ROOT/p).read_text())
  c=json.loads((ROOT/'catalog.json').read_text());self.assertEqual(next(x for x in c['topics'] if x['id']=='GUIDE32')['document'],'docs/DAYBREAK_TRUSTED_ACCESS.md')
  for s in ('no external request','No program enrollment','not authorization to access another system','Do not resell'):
   self.assertIn(s,self.doc)
if __name__=='__main__':unittest.main()
