"""OpenAI source assistant, exact served model unavailable: contribution source checks."""
import json
import unittest
from pathlib import Path
from test_guide_privacy import findings
ROOT = Path(__file__).resolve().parents[1]
class Contributions(unittest.TestCase):
    def test_public_owner_only_source_mapping(self):
        rows = [s.strip() for s in (ROOT/'.github/CODEOWNERS').read_text().splitlines() if s.strip() and not s.startswith('#')]
        self.assertEqual(rows, ['* @PurpleIndustriesAI'])
        self.assertFalse((ROOT/'.github/workflows').exists())
    def test_available_templates_and_privacy(self):
        templates = [ROOT/'.github/PULL_REQUEST_TEMPLATE.md', *sorted((ROOT/'.github/ISSUE_TEMPLATE').glob('*.md'))]
        self.assertEqual(len(templates),3)
        for file in templates:
            s=file.read_text();self.assertFalse(findings(s));self.assertIn('model if known',s)
            self.assertIn('private',s);self.assertIn('expected',s.lower())
    def test_navigation_and_owner_review(self):
        guide=(ROOT/'CONTRIBUTING.md').read_text();readme=(ROOT/'README.md').read_text()
        self.assertIn('](CONTRIBUTING.md)',readme)
        self.assertIn('I review and approve changes before merging to main',guide)
        self.assertIn('before merging to main',guide)
        self.assertIn('fictional',guide);self.assertIn('Qwen 4 35B',guide)
        self.assertEqual(next(x['document'] for x in json.loads((ROOT/'catalog.json').read_text())['topics'] if x['id']=='GUIDE44'),'CONTRIBUTING.md')
        for page in ('docs/LLM_WIKI.md','docs/MIND_MAP.md'):
            self.assertIn('](../CONTRIBUTING.md)',(ROOT/page).read_text())
    def test_security_reporting_and_no_settings_claim(self):
        guide=(ROOT/'CONTRIBUTING.md').read_text()
        self.assertIn('private reporting option when available',guide)
        self.assertIn('Do not publish, merge or modify repository settings',guide)
        self.assertIn('complete proposed diff',guide)
if __name__=='__main__': unittest.main()
