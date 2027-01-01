"""Astra, exact model unavailable. Static public source and scope controls only."""
from pathlib import Path
import copy
import hashlib
import json
import unittest
from test_guide_privacy import nested_findings

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "docs/limitation_register.example.json"
FIELDS = {"id", "classification", "status", "category", "tags", "requested_behavior",
          "actual_behavior", "practical_impact", "development_impact", "reason", "provenance",
          "owner_approval", "source", "alternative", "acceptance", "native_acceptance", "label"}
SOURCE = {
    "LIMIT003": {"kind":"fictional","locator":"example_app/export.py#sort_rows"},
    "LIMIT004": {"kind":"project_source","locator":"apps/local_schedule_manager/dots_schedule/store.py#L152-L166",
                 "revision":"7258088b370fe0c42bf1d623de50c7dd79f4879d",
                 "git_blob":"181b9b774d5a74c94edc1a203494db3a504d5e0f","symbol":"provider_plan"},
    "LIMIT005": {"kind":"public_platform_document",
                 "locator":"https://learn.chatgpt.com/docs/dots/computers-and-apps",
                 "section":"Connect your computers","checked":"2027-01-01"},
    "LIMIT006": {"kind":"unknown","locator":"not_verified"}
}
DECISIONS = {
    "LIMIT003": ("unrequested_addition","review_required","pending","Unrequested addition"),
    "LIMIT004": ("unsupported_capability","retained_documented","not_applicable_documenting_existing_behavior","Material limitation"),
    "LIMIT005": ("necessary_boundary","retained_documented","required_for_connection","Material limitation"),
    "LIMIT006": ("unresolved_cause","under_investigation","not_applicable_investigation_only","Material limitation")
}

def load_register(raw):
    def pairs(items):
        result = {}
        for k,v in items:
            if k in result: raise ValueError("duplicate key")
            result[k] = v
        return result
    def reject(_): raise ValueError("not finite JSON")
    return json.loads(raw, object_pairs_hook=pairs, parse_constant=reject)

def validate_register(value):
    """Validate this fixed reviewed example roster, not live policy or approval."""
    if type(value) is not dict or set(value) != {"schema_version","scope","checked","records"}:
        raise ValueError("invalid register")
    if type(value["schema_version"]) is not int or value["schema_version"] != 1:
        raise ValueError("unsupported schema")
    if (value["scope"] != "documented_examples_and_public_source_only"
            or value["checked"] != "2027-01-01" or type(value["records"]) is not list):
        raise ValueError("wrong scope")
    ids = set()
    for row in value["records"]:
        if type(row) is not dict or set(row) != FIELDS:
            raise ValueError("invalid fields")
        for name in FIELDS - {"source","tags"}:
            if type(row[name]) is not str or not row[name].strip():
                raise ValueError("missing text")
        rid = row["id"]
        if rid not in SOURCE or rid in ids:
            raise ValueError("unreviewed or duplicate ID")
        ids.add(rid)
        tags = row["tags"]
        if (type(tags) is not list or not tags or any(type(t) is not str or not t.strip() for t in tags)
                or len(set(tags)) != len(tags)):
            raise ValueError("invalid tags")
        expected = SOURCE[rid]
        if type(row["source"]) is not dict or row["source"] != expected:
            raise ValueError("source does not match exact reviewed locator")
        classification,status,approval,label = DECISIONS[rid]
        if (row["classification"],row["status"],row["owner_approval"]) != (classification,status,approval):
            raise ValueError("unreviewed decision")
        if row["native_acceptance"] != "not_verified" or not row["label"].startswith(f"{label} [{rid}]: "):
            raise ValueError("unsupported acceptance or disclosure")
        if not row["label"].split(": ",1)[1].strip():
            raise ValueError("missing visible text")
    if ids != set(SOURCE) or nested_findings(value):
        raise ValueError("missing reviewed records or public privacy finding")
    canonical = json.dumps(value,sort_keys=True,ensure_ascii=True,separators=(",",":")).encode()
    if hashlib.sha256(canonical).hexdigest() != "fa95b84aef2f09f2a91f6ab3621ca795dc5e9811e78c6d70bbe2ce1098c0e4b6":
        raise ValueError("example changed; require a reviewed new snapshot")
    return ids

class RegisterTests(unittest.TestCase):
    def setUp(self):
        self.data = load_register(REGISTER.read_text())
    def test_exact_sample_scope(self):
        self.assertEqual(validate_register(self.data),set(SOURCE))
    def test_actual_project_source(self):
        p=ROOT/"apps/local_schedule_manager/dots_schedule/store.py"
        b=p.read_bytes()
        actual=hashlib.sha1(b"blob "+str(len(b)).encode()+bytes([0])+b).hexdigest()
        self.assertEqual(actual,SOURCE["LIMIT004"]["git_blob"])
        lines=b.decode().splitlines()[151:166]
        self.assertIn("def provider_plan(",lines[0])
        self.assertIn('"state":"local_draft_only"',chr(10).join(lines))
        self.assertIn('"external_delivery":False',chr(10).join(lines))
    def test_new_scope_requires_review(self):
        for change in (
            lambda x:x["records"][0].update(owner_approval="approved"),
            lambda x:x["records"][0].update(status="removed_verified"),
            lambda x:x["records"][0].update(development_impact=""),
            lambda x:x["records"][0].update(classification="necessary_boundary"),
            lambda x:x["records"][0].update(provenance=""),
            lambda x:x["records"][0].update(label="red icon"),
            lambda x:x["records"][0].update(native_acceptance="verified"),
            lambda x:x["records"][0].update(tags=["scope","scope"]),
            lambda x:x["records"][1]["source"].update(locator="example_app/export.py#sort_rows"),
            lambda x:x["records"][1]["source"].update(revision="fictional"),
            lambda x:x["records"][2]["source"].update(locator="https://example.invalid"),
            lambda x:x["records"][3]["source"].update(locator="unverified.py#L1"),
            lambda x:x["records"].pop(),
            lambda x:x["records"].append(copy.deepcopy(x["records"][0])),
            lambda x:x.update(schema_version=True),
            lambda x:x["records"][0].update(extra_field="unknown"),
            lambda x:x["records"][0].update(reason="sample"+chr(64)+"example.invalid"),
            lambda x:x["records"][1].update(actual_behavior="A reminder was registered."),
            lambda x:x["records"][0].update(provenance="Owner approved."),
        ):
            sample=copy.deepcopy(self.data);change(sample)
            with self.subTest(change=change),self.assertRaises(ValueError):
                validate_register(sample)
    def test_duplicate_json_and_nonfinite(self):
        for raw in ('{"x":1,"x":2}', '{"x":NaN}', '{"x":Infinity}'):
            with self.assertRaises(ValueError):load_register(raw)
    def test_prominent_navigation_and_label(self):
        doc=(ROOT/"docs/LIMITATIONS.md").read_text()
        for row in self.data["records"]:
            self.assertIn(row["label"],doc)
        for path in ("README.md","docs/WORKFLOW.md","docs/LLM_WIKI.md"):
            self.assertIn("limitation_register.example.json",(ROOT/path).read_text())
        self.assertIn("scope_review", (ROOT/"catalog.json").read_text())
        for phrase in ("unrequested addition","owner approved","development impact","bold red","screen reader"):
            self.assertIn(phrase,(doc+(ROOT/"README.md").read_text()).lower())
    def test_prose_cues_are_scope_review_not_permission(self):
        doc=(ROOT/"docs/LIMITATIONS.md").read_text().lower()
        workflow=(ROOT/"docs/WORKFLOW.md").read_text().lower()
        for phrase in ("keep separate", "distinguish", "only", "rather than", "requires approval"):
            self.assertIn(phrase,doc)
            self.assertIn(phrase,workflow)
        for phrase in ("review triggers", "not proof of a defect", "cue001", "cue002",
                       "must never automatically change code or permissions", "no product behavior changed"):
            self.assertIn(phrase,doc)
    def test_numeric_claims_observed_not_cost(self):
        doc=(ROOT/"docs/USAGE_BENCHMARK.md").read_text()
        self.assertAlmostEqual((7-2)/7*100,71.43,places=2)
        for phrase in ("71.43 percentage points","65.193 seconds","0 visible percentage points",
                       "dollar comparison and usage savings percentage remain unknown"):
            self.assertIn(phrase,doc)

if __name__ == "__main__":unittest.main()
