"""Astra source role, OpenAI assistant; exact served model unavailable.
Documentation checks only, no live account, CAD or approval effects.
"""
from pathlib import Path
import json
import re
import unittest

ROOT=Path(__file__).resolve().parents[1]
def doc(name):
    return (ROOT/name).read_text(encoding="utf8")

class GuidedHelp(unittest.TestCase):
    def test_general_help_precedes_setup(self):
        readme=doc("README.md")
        self.assertLess(readme.index("Ask the AI for help at any stage"),readme.index("## What can you do"))
        started=doc("docs/GETTING_STARTED.md")
        self.assertLess(started.index("## Ask the AI to guide you"),started.index("## Check access"))
        for value in ("one step at a time","what an approval permits","You make the decision","private details hidden"):
            self.assertIn(value,started)
        beginner=doc("docs/BEGINNER_QUICK_START.md")
        self.assertIn("You can ask the AI to help with every step below",beginner)
    def test_cad_each_stage_has_practical_help(self):
        cad=doc("docs/CAD_MACHINING_LIVE.md")
        stages=[
            ("Work through each step together","Walk me through this guide one step at a time"),
            ("Choose a tool","help you install"),
            ("Show the AI exactly what you mean","walk you through the selection"),
            ("Try a simple plate together","guide you through each numbered step"),
            ("Check the solid, not just its appearance","help you find out why"),
            ("Save an editable design and exchange files","guide you through saving the file"),
            ("Copy this prompt into your AI chat","help me troubleshoot"),
            ("Models, access and cost","ask the AI to explain"),
            ("Instructions for the AI and Qwen 4 35B","Explain each stage in plain language"),
        ]
        for heading,expected in stages:
            with self.subTest(heading=heading):
                content=cad.split("## "+heading+"\n",1)[1].split("\n## ",1)[0]
                self.assertIn(expected,content)
        self.assertIn("No upload, machine connection or manufacturing operation",cad)
        self.assertIn("No CAD app session",cad)
    def test_troubleshooting_and_approvals_are_user_controlled(self):
        trouble=doc("docs/TROUBLESHOOTING.md")
        self.assertIn("one check at a time",trouble)
        self.assertIn("before you decide",trouble)
        self.assertIn("without repeating an action that may already have happened",trouble)
        for name in ("README.md","docs/GETTING_STARTED.md","docs/BEGINNER_QUICK_START.md","docs/TROUBLESHOOTING.md","docs/CAD_MACHINING_LIVE.md"):
            self.assertNotRegex(doc(name).lower(),r"\bowner[ -]reported\b")
    def test_index_tags_and_attribution(self):
        topics=json.loads(doc("catalog.json"))["topics"]
        ids={"GUIDE14","GUIDE18","GUIDE38","GUIDE46"}
        self.assertEqual({x["id"] for x in topics if "guided_help" in x["tags"]},ids)
        wiki=doc("docs/LLM_WIKI.md")
        for topic in ids:
            row=next(x for x in wiki.splitlines() if x.startswith("| "+topic+" |"))
            self.assertIn("guided_help",row)
        self.assertIn("Ask AI for help with setup or any unfamiliar step",doc("docs/MIND_MAP.md"))
        entries=json.loads(doc("docs/SECTION_ATTRIBUTION.json"))["pages"]
        for path in ("README.md","docs/GETTING_STARTED.md","docs/BEGINNER_QUICK_START.md","docs/TROUBLESHOOTING.md","docs/CAD_MACHINING_LIVE.md","docs/LLM_WIKI.md","docs/MIND_MAP.md"):
            entry=next(x for x in entries if x["path"]==path)
            self.assertTrue(any("Ask for AI help at every stage" in x["section"] and "Astra source role" in x["writer"] for x in entry["sections"]))

if __name__=="__main__":unittest.main()
