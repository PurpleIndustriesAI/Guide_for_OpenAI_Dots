"""Astra documentation continuity checks. No live setup or account changes."""
import json
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
def read(path):return (ROOT/path).read_text(encoding="utf8")
class DesktopWebGuide(unittest.TestCase):
    def test_prominent_desktop_web_choice(self):
        s=read("README.md")
        self.assertLess(s.index("## Website or desktop app?"),s.index("## Save usage"))
        for phrase in ("Install the ChatGPT desktop app","website alone cannot control your computer","Computer Use enabled","Codex and This computer","previously connected computer","https://chatgpt.com/download/","BEGINNER_QUICK_START.md"):
            self.assertIn(phrase,s)
    def test_explicit_connection_and_read_before_install(self):
        s=read("docs/GETTING_STARTED.md")
        for phrase in ("same account","Allow access","Keep the app open","harmless file read","before granting a worker installation work","Mobile web is not supported","Linux is not listed","January 15, 2027"):
            self.assertIn(phrase,s)
        self.assertIn("does not itself grant local computer access",read("docs/COMPUTERS_AND_PERMISSIONS.md"))
    def test_independent_cloud_and_model_acceptance(self):
        s=read("docs/WORKFLOW.md")
        for phrase in ("Prepared Codex Cloud tasks","Qwen 4 35B setup and acceptance prompt","Do not install anything or change permissions","Never retry an uncertain effect","hold local"):
            self.assertIn(phrase,s)
        self.assertIn("read permission as write permission",read("docs/COMPUTERS_AND_PERMISSIONS.md"))
    def test_index_and_official_sources(self):
        c=json.loads(read("catalog.json"))
        for id in ("GUIDE02","GUIDE14","GUIDE16"):
            topic=next(t for t in c["topics"] if t["id"]==id)
            self.assertTrue({"desktop_app","website","mobile","device_acceptance"}<=set(topic["tags"]))
        for url in ("https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app","https://help.openai.com/en/articles/9275200-downloading-the-chatgpt-macos-app","https://chatgpt.com/download/"):
            self.assertIn(url,read("docs/SOURCES.md"))
        self.assertIn("Website or desktop app",read("docs/MIND_MAP.md"))
if __name__=="__main__":unittest.main()
