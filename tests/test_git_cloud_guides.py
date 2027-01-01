"""Astra: deterministic documentation boundary checks, no live operations."""
from pathlib import Path
import json
import unittest
ROOT = Path(__file__).resolve().parents[1]
class GuideRoutes(unittest.TestCase):
    def test_git_boundaries(self):
        text = (ROOT / "docs/GIT_KNOWLEDGE_STORE.md").read_text()
        for cue in ("GitHub remains authoritative", "Origin is authoritative", "not a secret vault", "do not untrack", "revoke or rotate", "git diff --cached", "git ls-remote", "no force push", "optional repository setting", "Lauren Tan"):
            self.assertIn(cue, text)
    def test_cloud_boundaries(self):
        text = (ROOT / "docs/CLOUD_BROWSER_LOCAL_AUTOMATION.md").read_text()
        for cue in ("does not inherit", "Allow access", "Return control", "Saving is optional", "Personal or Private vaults", "does not handle passkeys", "does not inherit the cloud session", "never repeat", "No live account authentication"):
            self.assertIn(cue, text)
    def test_catalog_and_prose(self):
        topics = {r["id"]:r["document"] for r in json.loads((ROOT/"catalog.json").read_text())["topics"]}
        for id_, path in (("GUIDE33","docs/GIT_KNOWLEDGE_STORE.md"),("GUIDE34","docs/CLOUD_BROWSER_LOCAL_AUTOMATION.md")):
            self.assertEqual(topics[id_],path)
            self.assertIn(path,(ROOT/"README.md").read_text())
            text=(ROOT/path).read_text()
            self.assertNotIn(chr(0x2013),text)
            self.assertNotIn(chr(0x2014),text)
if __name__ == "__main__": unittest.main()
