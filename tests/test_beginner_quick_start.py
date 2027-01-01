"""Orion: plain language onboarding and example coverage."""
import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

class Beginner(unittest.TestCase):
    def test_explains_before_instructions(self):
        s = (ROOT / "docs/BEGINNER_QUICK_START.md").read_text()
        self.assertLess(s.index("## Which tool do I use?"), s.index("## Enable Computer Use"))
        for cue in ("ChatGPT Chat", "Dot", "Codex", "Computer Use", "Cloud computer",
                    "Allow access", "Any App", "Revoke access", "Customize", "Behavior",
                    "Create a simple program", "automatic email reply program",
                    "Discord messages to email", "No real email is sent"):
            self.assertIn(cue, s)
        self.assertIn("cloud tasks", s.lower())
    def test_readability_and_index(self):
        s = (ROOT / "README.md").read_text()
        portion = s.split("## Website or desktop app?")[1].split("## Make your AI")[0]
        self.assertNotIn("local engineering workflow", portion)
        self.assertNotIn("native acceptance", portion)
        self.assertIn("Computer Use", portion)
        self.assertIn("ASD-STE100", (ROOT / "docs/AI_PROSE_USER_ADVOCACY.md").read_text())
        data = json.loads((ROOT / "catalog.json").read_text())
        self.assertIn("docs/BEGINNER_QUICK_START.md", {r["document"] for r in data["topics"]})
if __name__ == "__main__":
    unittest.main()
