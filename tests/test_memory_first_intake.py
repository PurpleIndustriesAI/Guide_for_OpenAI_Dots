"""Fictional memory first regressions, OpenAI Astra source role, exact model unavailable."""
import copy
import importlib.util
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("memory_first_intake",ROOT/"examples/memory_first_intake.py")
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
fixture=json.loads((ROOT/"docs/memory_first_intake.example.json").read_text())
class MemoryFirst(unittest.TestCase):
    def test_all_fictional_regressions(self):
        self.assertIs(fixture["fictional"],True)
        self.assertEqual(len(fixture["cases"]),15)
        self.assertEqual(len({row["id"] for row in fixture["cases"]}),15)
        for row in fixture["cases"]:
            with self.subTest(row=row["id"]):
                original=copy.deepcopy(row["input"])
                self.assertEqual(module.decide(row["input"]),row["expected"])
                self.assertEqual(row["input"],original)
    def test_known_fact_does_not_reask_or_return_private_value(self):
        case=fixture["cases"][0]["input"]
        self.assertEqual(module.decide(case),"use_verified")
        self.assertNotIn("fixture.value",module.decide(case))
    def test_separate_confirmation_does_not_request_known_fact(self):
        row=next(x for x in fixture["cases"] if x["id"]=="known_travel_separate_action")
        self.assertEqual(module.decide(row["input"]),"confirm_action")
    def test_invalid_shape_and_type_hold(self):
        original=fixture["cases"][0]["input"]
        for patch in ({"required":1},{"lookup":"invented"},{"scope":None},{"extra":True},
                      {"records":[{"source":"unknown"}]},{"confirmation_required":"yes"}):
            with self.subTest(patch=patch):
                self.assertEqual(module.decide({**original,**patch}),"hold_invalid_input")
    def test_public_references_are_opaque_fictional_only(self):
        for row in fixture["cases"]:
            for record in row["input"]["records"]:
                for key in ("value_ref","evidence_ref"):
                    if record[key] is not None:
                        self.assertTrue(record[key].startswith("fixture."))
    def test_guide_navigation_and_catalog(self):
        guide=(ROOT/"docs/MEMORY_FIRST_INTAKE.md").read_text()
        self.assertIn("## Before the first question",guide)
        self.assertIn("## Table of contents",guide)
        for path in ("README.md","docs/CONTEXT_CONTINUITY.md","docs/VERIFIED_PROFILE.md",
                     "docs/CAREER_INTAKE_BY_VOICE.md","docs/AUTONOMOUS_JOB_APPLICATIONS.md",
                     "docs/TROUBLESHOOTING.md","docs/LLM_WIKI.md","docs/MIND_MAP.md"):
            self.assertIn("MEMORY_FIRST_INTAKE.md",(ROOT/path).read_text())
        catalog=json.loads((ROOT/"catalog.json").read_text())
        matches=[row for row in catalog["topics"] if row["id"]=="GUIDE48"]
        self.assertEqual(len(matches),1);self.assertEqual(matches[0]["document"],"docs/MEMORY_FIRST_INTAKE.md")
if __name__=="__main__":unittest.main()
