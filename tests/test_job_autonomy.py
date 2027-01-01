"""Orion: local fictional decision tests, no provider effects."""
import json
import unittest
from datetime import datetime, timezone
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "apps/autonomy_examples"))
from job_gate import decide

class JobGate(unittest.TestCase):
    def setUp(self):
        self.s = json.loads((ROOT / "docs/job_autonomy.example.json").read_text())
        self.j = dict(requisition_id="DEMO_001", site_id="DEMO_EMPLOYER_1",
                      role="Operations Coordinator", salary=95000, profile_fields_verified=True,
                      provider_rules_checked=True, requires_user_confirmation=False)
        self.now = datetime(2030,1,1,tzinfo=timezone.utc)
    def call(self, prior="new", count=0):
        return decide(self.s,self.j,prior,count,self.now)
    def test_eligible_is_not_a_send(self):
        self.assertEqual(self.call(),"eligible_for_supported_operation_review")
    def test_duplicate_and_unknown(self):
        self.assertEqual(self.call("confirmed"),"skip_duplicate")
        self.assertEqual(self.call("unknown"),"check_original_attempt")
        self.assertEqual(self.call("in_flight"),"check_original_attempt")
    def test_scope_or_confirmation_changes(self):
        self.j["requires_user_confirmation"]=True
        self.assertEqual(self.call(),"hold_confirmation")
        self.j["site_id"]="OTHER"
        self.assertEqual(self.call(),"hold_scope")
    def test_missing_evidence_and_limit(self):
        self.j["profile_fields_verified"]=False
        self.assertEqual(self.call(),"hold_missing_evidence")
        self.assertEqual(self.call(count=5),"stop_limit")
    def test_registration_and_prepare_control(self):
        self.j["needs_registration"]=True
        self.s["allow_candidate_registration"]=False
        self.assertEqual(self.call(),"hold_registration")
        self.j["needs_registration"]=False
        self.s["allow_routine_submission"]=False
        self.assertEqual(self.call(),"prepare_only")
    def test_expiry(self):
        self.now=datetime(2030,1,8,tzinfo=timezone.utc)
        self.assertEqual(self.call(),"stop_limit")
    def test_invalid_scope_and_prior(self):
        self.assertEqual(self.call(prior="unrecognized"),"hold_invalid")
        self.s["allow_candidate_registration"]="true"
        self.assertEqual(self.call(),"hold_invalid")
        self.s["allow_candidate_registration"]=True
        self.s["expiration_utc"]="bad"
        self.assertEqual(self.call(),"hold_invalid")
    def test_navigation(self):
        guide=(ROOT/"docs/AUTONOMOUS_JOB_APPLICATIONS.md").read_text()
        self.assertIn("requires the person",guide)
        self.assertIn("local decision example",guide)
        self.assertIn("AUTONOMOUS_JOB_APPLICATIONS.md",(ROOT/"README.md").read_text())
if __name__=="__main__":
    unittest.main()
