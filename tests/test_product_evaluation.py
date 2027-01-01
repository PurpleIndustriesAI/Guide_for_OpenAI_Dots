"""Astra source checks for candid evaluation, no actual runtime or account access."""
import unittest, pathlib, re, xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).resolve().parents[1]
class Evaluation(unittest.TestCase):
 def test_source_disclosure(self):
  t=(ROOT/'docs/Product_Evaluation.md').read_text()
  for v in ('In my experience','Product wide failure rates and context capacity remain unmeasured here','different from account usage or saved memory','Necessary approval','A separate Work or Codex task','Plan availability and limits change','If the effect is unclear','Qwen 4 35B','exact model versions unavailable'):
   self.assertIn(v,t)
 def test_document_links(self):
  self.assertIn('docs/Product_Evaluation.md',(ROOT/'README.md').read_text())
  self.assertIn('Orchestration.svg',(ROOT/'docs/Product_Evaluation.md').read_text())
 def test_diagram_accessibility(self):
  root=ET.parse(ROOT/'docs/Orchestration.svg').getroot()
  ns={'s':'http://www.w3.org/2000/svg'}
  self.assertEqual(root.attrib['role'],'img')
  self.assertTrue(root.find('s:title',ns).text and root.find('s:desc',ns).text)
  self.assertFalse(any(n.tag.split('}')[-1] in ('script','foreignObject','image','a') for n in root.iter()))
  self.assertFalse(any(k.lower().startswith('on') for n in root.iter() for k in n.attrib))
  self.assertTrue(all(v in ''.join(root.itertext()) for v in ('You describe the goal','Dot tests the live app','Codex reads code','Dot sends the findings','Astra swarm fixes it','Dot checks the patch','Codex installs it','Dot checks installation','Dot retests the app','You guide live tests','Speak or type feedback.','Dot updates the next test.','Goal met','Failed test or new regression')))
 def test_no_authored_dash_prose(self):
  for line in (ROOT/'docs/Product_Evaluation.md').read_text().splitlines():
   if line == '---' or line.startswith('| ---') or line.startswith('<!--'):continue
   prose=re.sub(r'\]\(#[^)]*\)',']',re.sub(r'https://[^\s)]+','',line))
   self.assertFalse(any(x in prose for x in ('—','–','-')),prose)
if __name__=='__main__':unittest.main()
