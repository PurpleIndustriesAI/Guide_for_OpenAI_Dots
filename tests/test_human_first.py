"""Orion: static audit coverage and human reading order, not product behavior."""
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

class HumanFirst(unittest.TestCase):
    def test_audit_covers_markdown(self):
        audit = json.loads((ROOT / "docs/HUMAN_FIRST_AUDIT.json").read_text())
        rows = {r["path"]: r["status"] for r in audit["pages"]}
        actual = {str(p.relative_to(ROOT)) for p in (ROOT / "docs").glob("*.md")}
        actual |= {str(p.relative_to(ROOT)) for p in (ROOT / "apps").rglob("*.md")}
        actual |= {"README.md", "SECURITY.md", "CONTRIBUTING.md"}
        self.assertEqual(set(rows), actual)
        self.assertEqual(len(rows), len(audit["pages"]))
        self.assertEqual(rows["docs/LIMITATIONS.md"], "human_intro_improved")

    def test_example_precedes_agent_instructions(self):
        guide = (ROOT / "docs/LIMITATIONS.md").read_text()
        self.assertLess(guide.index("## What happens and why you should care"),
                        guide.index("## Instructions for the agent"))
        self.assertLess(guide.index("Imagine asking an AI"),
                        guide.index("## Instructions for the agent"))
        self.assertIn("## Qwen 4 35B", guide)
        for p in (ROOT / "README.md", ROOT / "docs/LLM_WIKI.md"):
            self.assertIn("HUMAN_FIRST_AUDIT.json", p.read_text())

if __name__ == "__main__":
    unittest.main()
