"""Orion documentation controls, no actual applicant or outgoing messages."""
from pathlib import Path
import json
import unittest
ROOT=Path(__file__).resolve().parents[1]
class Advocacy(unittest.TestCase):
    def test_scope_and_examples(self):
        doc=(ROOT/"docs/AI_PROSE_USER_ADVOCACY.md").read_text()
        for cue in ("Immediate user prompt","strongest accurate version","private editorial notes","actual rendered output","required facts","fictional amount","No live writing benchmark"):
            self.assertIn(cue,doc)
        self.assertIn("not permission to fabricate a credential",doc)
        self.assertIn("no private editorial notes",(ROOT/"docs/AI_PROSE_USER_ADVOCACY.md").read_text().lower())
    def test_navigation_and_model_cost(self):
        doc=(ROOT/"docs/AI_PROSE_USER_ADVOCACY.md").read_text()
        data=json.loads((ROOT/"catalog.json").read_text())
        self.assertEqual(next(r["document"] for r in data["topics"] if r["id"]=="GUIDE35"),"docs/AI_PROSE_USER_ADVOCACY.md")
        for role in ("Dot","Astra","Codex","Work","Qwen","cost"):
            self.assertIn(role,doc)
        self.assertIn("AI_PROSE_USER_ADVOCACY.md",(ROOT/"README.md").read_text())
if __name__=="__main__":unittest.main()
