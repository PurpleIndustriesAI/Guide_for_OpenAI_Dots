"""Author perspective and linked navigation checks. GPT 6.2 Chat Thinking."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class AuthorPerspective(unittest.TestCase):
    def test_personal_experience_and_reported_status(self):
        for name in ('README.md', 'docs/Product_Evaluation.md',
                     'docs/AUTONOMY_AND_APPROVALS.md', 'docs/EXTERNAL_REMINDERS.md'):
            text = (ROOT / name).read_text()
            self.assertIn('my experience', text.lower())
            self.assertNotRegex(text.lower(), r'\bowner[ -]reported\b')
        self.assertIn('still need independent reproduction',
                      (ROOT / 'docs/EXTERNAL_REMINDERS.md').read_text())

    def test_chapter_contents_links(self):
        for path in sorted((ROOT / 'docs').glob('*.md')):
            with self.subTest(path=path.name):
                text = path.read_text()
                self.assertIn('## Table of contents\n', text)
                toc = text.split('## Table of contents\n', 1)[1].split('\n## ', 1)[0]
                entries = re.findall(r'^\* \[(.+?)\]\(#([^)]*)\)$', toc, re.M)
                self.assertTrue(entries)
                for title, anchor in entries:
                    self.assertIn('\n## ' + title + '\n', text)
                    self.assertEqual(anchor, re.sub(r'[^\w\- ]', '', title.lower()).replace(' ', '-'))

    def test_original_attribution_retained(self):
        data = json.loads((ROOT / 'docs/SECTION_ATTRIBUTION.json').read_text())
        root = next(x for x in data['pages'] if x['path'] == 'README.md')
        self.assertIn('Orion', root['body_writer'])
        self.assertIn('GPT 6.2', root['editorial_revision']['model'])

if __name__ == '__main__':
    unittest.main()
