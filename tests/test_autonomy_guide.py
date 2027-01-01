"""Orion: human approval guide and index coverage."""
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ApprovalGuide(unittest.TestCase):
    def test_contents_before_desktop(self):
        s=(ROOT/'README.md').read_text()
        self.assertLess(s.index("## Table of contents"),s.index("## Website or desktop app?"))
        self.assertIn("AUTONOMY_AND_APPROVALS.md",s)
    def test_complete_index(self):
        entries=json.loads((ROOT/'catalog.json').read_text())['topics']
        idx=(ROOT/'docs/LLM_WIKI.md').read_text().split("## Complete categorized guide index")[1]
        for item in entries:
            self.assertIn("| "+item['id']+" |",idx)
            self.assertIn(item['document'].split('/')[-1],idx)
    def test_real_approval_and_autonomy_distinction(self):
        s=(ROOT/'docs/AUTONOMY_AND_APPROVALS.md').read_text()
        for text in ("Manual approval","Autonomous within a defined scope","frequency has not been measured",
                     "do not override required confirmations","known target","what happened before repeating",
                     "Unrequested restrictions and real guardrails","exact code for project owned behavior"):
            self.assertIn(text,s)
        self.assertLess(s.index("Imagine asking a Dot"),s.index("## Instructions for the AI"))
if __name__=='__main__':unittest.main()
