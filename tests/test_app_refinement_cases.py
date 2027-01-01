"""Static use case source controls; no voice, browser, model or account calls."""
from pathlib import Path
import json
import re
import unittest
from test_guide_privacy import findings, nested_findings
ROOT=Path(__file__).resolve().parents[1]
CASES=json.loads((ROOT/"docs/APP_REFINEMENT_CASES.json").read_text())
class Cases(unittest.TestCase):
    def test_scope_and_cost_unknown(self):
        self.assertEqual(CASES["method"],"Recursive Harness Improvement")
        self.assertEqual(CASES["checked_utc"],"2027-01-01T05:41:00Z")
        self.assertEqual(CASES["published_us_monthly_usd"],{"plus":20,"pro_100":100,"pro_200":200,"pro_500":500})
        for c in CASES["cases"]:
            self.assertEqual(c["status"],"proposed")
            self.assertIsNone(c["actual_cost"]);self.assertIsNone(c["actual_duration_seconds"])
            self.assertIs(c["new_native_effect"],False);self.assertIs(c["new_voice_session"],False)
            self.assertTrue(set(c["routes"])<=CASES["routes"].keys())
            recipe=c["recipe"]
            self.assertTrue(all(recipe[x] for x in ("title","user_prompt","owner_role","expected_result","execution_steps","positive_and_negative_controls")))
            self.assertTrue(set(recipe["stage_routes"].values())<=CASES["routes"].keys())
            self.assertIs(recipe["one_writer"],True);self.assertIs(recipe["uncertain_effect_replay"],False)
    def test_actual_observations_are_not_invented(self):
        a,b=CASES["cases"][1]["prior_observations"]
        source=json.loads((ROOT/"docs"/a["reference"]).read_text())
        o=next(x for x in source["observations"] if x["id"]==a["id"])
        self.assertEqual((a["passed"],a["total"],a["last_working_seconds_after_send"],a["first_finished_readback_seconds_after_send"]),(o["passed"],o["total"],o["last_working_observed_seconds_after_send"],o["first_finished_exact_readback_seconds_after_send"]))
        self.assertIsNone(a["pure_inference_seconds"]);self.assertIs(a["same_input_comparison"],False)
        self.assertEqual((b["original_source_failed"],b["original_source_passed"],b["same_witness_passed"],b["fresh_controller_passed"]),(3,2,5,5))
        self.assertEqual((b["original_readiness_timeout_seconds"],b["separate_browser_fixture_seconds"],b["local_gallery_seconds"]),(41.232,5.867,3.491))
        self.assertIs(b["voice_session"],False);self.assertIs(b["installed_product_acceptance"],False);self.assertIs(b["controlled_speed_comparison"],False)
    def test_youtube_explicit_scope(self):
        c=CASES["cases"][2];self.assertEqual(c["tests"],["YT01"+x for x in "ABCDEFG"])
        text=(ROOT/"docs"/c["document"]).read_text()
        for phrase in ["No real YouTube playback","fake player","one actor","authorization","view","reconcile"]:
            self.assertIn(phrase.casefold(),text.casefold())
    def test_email_field_scope(self):
        c=CASES["cases"][3];self.assertEqual(c["tests"],["EM01"+x for x in "ABCDEF"])
        self.assertEqual(c["expected_fields"],["sender_account","recipient","subject","body"])
        self.assertEqual(c["expected_fixture_sends"],0)
        t=(ROOT/"docs"/c["document"]).read_text()
        for phrase in ["wrong account","body into the subject","fictional draft","Do not press Send","separately authorize","read back","do not resend"]:
            self.assertIn(phrase.casefold(),t.casefold())
    def test_voice_and_feedback_scope(self):
        t=(ROOT/"docs/VOICE_GUIDED_APP_REFINEMENT.md").read_text()
        for p in ["phone button","voice call alone does not","Windows","owner consent","raw recording","ask the owner","unknown","actual","permission"]:
            self.assertIn(p.casefold(),t.casefold())
        self.assertIs(CASES["feedback"]["consent_required_for_private_feedback_record"],True)
        for k in ("publish_raw_audio","publish_private_prompts","publish_personal_records"):
            self.assertIs(CASES["feedback"][k],False)
    def test_public_scope_and_navigation(self):
        self.assertFalse(nested_findings(CASES))
        index=json.loads((ROOT/"catalog.json").read_text())
        for c in CASES["cases"]:
            p="docs/"+c["document"]
            self.assertIn(p,[x["document"] for x in index["topics"]])
            text=(ROOT/p).read_text()
            self.assertFalse(findings(text));self.assertIn("2027",text)
            self.assertIn("Published US monthly",text)
            self.assertIn("Owner role:",text);self.assertIn("Expected result:",text)
            self.assertIn("OpenAI assistant, exact served variant unavailable",text)
            self.assertIn(p,(ROOT/"README.md").read_text())
    def test_review_cue_not_behavior(self):
        t=(ROOT/"docs/LIMITATIONS.md").read_text()
        for s in ["CUE003","I won’t","I can only","I will not","no behavior changed","Required protections remain in force"]:
            self.assertIn(s,t)
        self.assertIn("The rounded meter remained unchanged; attributable cost is unknown.",t)
if __name__=="__main__":unittest.main()
