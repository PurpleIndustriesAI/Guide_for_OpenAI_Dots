"""Orion: public page attribution coverage, no inferred model identity."""
import json
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
class Attribution(unittest.TestCase):
    def test_complete_page_attributions(self):
        data=json.loads((ROOT/"docs/SECTION_ATTRIBUTION.json").read_text())
        entries={x["path"]:x for x in data["pages"]}
        expected={str(p.relative_to(ROOT)) for p in (ROOT/"docs").glob("*.md")}
        expected|={str(p.relative_to(ROOT)) for p in (ROOT/"apps").rglob("*.md")}
        expected|={"README.md","SECURITY.md","CONTRIBUTING.md"}
        self.assertEqual(set(entries),expected)
        self.assertEqual(len(entries),len(data["pages"]))
        for item in entries.values():
            self.assertTrue(item["body_writer"] and item["opening_writer"])
            self.assertTrue(all(s["section"] and s["writer"] for s in item["sections"]))
            if not item["path"].startswith("apps/"):
                self.assertIn("SECTION_ATTRIBUTION.json",(ROOT/item["path"]).read_text())
    def test_actual_models_are_not_page_authors_by_assumption(self):
        data=json.loads((ROOT/"docs/SECTION_ATTRIBUTION.json").read_text())
        case=next(x for x in data["pages"] if x["path"]=="docs/AUTOMATION_BOT_CASE_STUDY.md")
        self.assertIn("exact served",case["body_writer"])
        self.assertTrue(any("Qwen" in x["model"] for x in case["actual_workers"]))
        benchmark=next(x for x in data["pages"] if x["path"]=="docs/USAGE_BENCHMARK.md")
        self.assertTrue(any("GPT 6.2 Sol" in x["model"] for x in benchmark["actual_workers"]))
        self.assertTrue(any("GPT 6.3 Astra" in x["model"] for x in benchmark["actual_workers"]))
    def test_reader_context_prose(self):
        human=(ROOT/"docs/Product_Evaluation.md").read_text().split("## Context and usage",1)[1].split("## A repeatable improvement loop",1)[0]
        prose=(ROOT/"docs/AI_PROSE_USER_ADVOCACY.md").read_text()
        for leaked in ("Report actual context telemetry only when it is exposed.","Do not infer billing from a successful computer operation.","Source checks are documentation checks, not native deployment."):
            self.assertNotIn(leaked,(ROOT/"docs/Product_Evaluation.md").read_text())
            self.assertIn(leaked,prose)
        for product in ("Dots","Codex","ChatGPT Classic"):
            self.assertIn(product,human)
    def test_initial_interview_autonomy(self):
        a=(ROOT/"docs/AUTONOMY_AND_APPROVALS.md").read_text()
        j=(ROOT/"docs/AUTONOMOUS_JOB_APPLICATIONS.md").read_text()
        r=(ROOT/"README.md").read_text()
        self.assertLess(a.index("## Start with an interview"),a.index("## Choose how much"))
        for v in ("save the confirmed answers","approved reasonable defaults","continue independent work"):
            self.assertIn(v,a)
        self.assertIn("private profile with the confirmed facts",j)
        self.assertIn("personal declaration",j)
        self.assertIn("initial interview and autonomy guide",r)
    def test_persistent_cost_and_payment_approval(self):
        cost=(ROOT/"docs/COST_MINIMIZATION.md").read_text()
        autonomy=(ROOT/"docs/AUTONOMY_AND_APPROVALS.md").read_text()
        for value in ("Persistent Astra in Codex", "While Resting", "25 minutes", "7 minutes", "`/persistent`"):
            self.assertIn(value,cost)
        for value in ("Use this for any ongoing goal","Each Wallet payment requires your review and biometric approval","temporary Wallet service interruption"):
            self.assertIn(value,autonomy)
    def test_link_onboarding_route(self):
        text=(ROOT/"docs/AI_GUIDE_BOOTSTRAP.md").read_text()
        self.assertIn("20.173 seconds",text)
        self.assertIn("5da744c2a3869b0812a2528190ad510c45ae5f83",text)
        self.assertIn("no real mailbox or messages",text)
        readme=(ROOT/"README.md").read_text()
        self.assertLess(readme.index("## Use this guide directly"),readme.index("## What can you do"))
        self.assertIn("attach the relevant guide files",readme)
    def test_link_welcome_offers_immediate_contextual_routines(self):
        boot=(ROOT/"docs/AI_GUIDE_BOOTSTRAP.md").read_text()
        readme=(ROOT/"README.md").read_text()
        self.assertIn("Introduce the guide to me now",readme)
        for v in ("First response: explain what the guide does","up to three relevant routines","If no project context is available","start the supported work immediately","Do not search unrelated accounts"):
            self.assertIn(v,boot)
        self.assertIn("Do not invent projects",boot)
        self.assertIn("11.501 seconds",boot)
        self.assertIn("All three proposed welcome behaviors were observed",boot)
if __name__=="__main__":
    unittest.main()
