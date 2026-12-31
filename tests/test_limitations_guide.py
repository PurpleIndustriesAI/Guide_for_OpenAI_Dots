"""Static documentation and fictional limitation register checks; no product actions."""
from pathlib import Path
import copy
import json
import re
import unittest
from test_guide_privacy import findings

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs/LIMITATIONS.md"
EXAMPLE = ROOT / "docs/limitations.example.json"
RECORD_FIELDS = {"id", "category", "tags", "requested_behavior", "actual_behavior",
                 "practical_impact", "classification", "reason", "disclosure",
                 "source_locator", "status", "evidence", "next_action",
                 "supported_alternative", "rollback_reference", "owner", "model"}
LABEL_FIELDS = {"label", "placement", "style", "text_required"}
EVIDENCE_FIELDS = {"source_revision", "regression_fixture", "native_acceptance"}


def validate_example(data):
    """Validate only this public fictional sample, not actual authorization."""
    if type(data) is not dict or set(data) != {"schema_version", "scope", "records"}:
        raise ValueError("invalid example shape")
    if type(data["schema_version"]) is not int or data["schema_version"] != 1:
        raise ValueError("unknown schema")
    if data["scope"] != "fictional_example_only" or type(data["records"]) is not list:
        raise ValueError("not a fictional example")
    if not data["records"]:
        raise ValueError("no records")
    ids = set()
    for row in data["records"]:
        if type(row) is not dict or set(row) != RECORD_FIELDS:
            raise ValueError("invalid record shape")
        for key in RECORD_FIELDS - {"disclosure", "evidence", "tags"}:
            if type(row[key]) is not str or not row[key].strip():
                raise ValueError("missing record text")
        rid = row["id"]
        if not re.fullmatch(r"LIMIT[0-9]{3,}", rid) or rid in ids:
            raise ValueError("invalid or duplicate ID")
        ids.add(rid)
        tags = row["tags"]
        if type(tags) is not list or not tags or any(type(t) is not str or not t.strip() for t in tags):
            raise ValueError("missing searchable tags")
        loc = row["source_locator"]
        if not re.fullmatch(r"example_app/[A-Za-z0-9_]+[.]py#[A-Za-z0-9_]+", loc):
            raise ValueError("not a fictional relative source locator")
        disclosure = row["disclosure"]
        if type(disclosure) is not dict or set(disclosure) != LABEL_FIELDS:
            raise ValueError("invalid disclosure")
        if (type(disclosure["label"]) is not str
                or not disclosure["label"].startswith(f"Limitation [{rid}]: ")
                or not disclosure["label"].split(": ", 1)[1].strip()
                or disclosure["text_required"] is not True
                or disclosure["placement"] != "affected_view_and_documentation"
                or disclosure["style"] != "bold_red_where_supported"):
            raise ValueError("missing accessible disclosure")
        evidence = row["evidence"]
        if type(evidence) is not dict or set(evidence) != EVIDENCE_FIELDS:
            raise ValueError("invalid evidence")
        if (evidence["source_revision"] != "fictional_revision"
                or type(evidence["regression_fixture"]) is not str
                or not re.fullmatch(r"DEMO_FIXTURE_[0-9]+", evidence["regression_fixture"])
                or evidence["native_acceptance"] != "not_verified"):
            raise ValueError("fictional record cannot claim native verification")
        valid_status = {"avoidable_unrequested_constraint": {"under_investigation", "removal_planned"},
                        "necessary_boundary": {"retained_documented"}}
        if row["classification"] not in valid_status or row["status"] not in valid_status[row["classification"]]:
            raise ValueError("inconsistent decision and boundary")
    return ids


class LimitationGuide(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        self.doc = DOC.read_text(encoding="utf-8")

    def test_fictional_register_shape_and_ids(self):
        self.assertEqual(validate_example(self.data), {"LIMIT001", "LIMIT002"})
        self.assertFalse(findings(EXAMPLE.read_text(encoding="utf-8")))

    def test_negative_register_examples(self):
        changes = (
            lambda x: x["records"].append(copy.deepcopy(x["records"][0])),
            lambda x: x["records"][0].update(source_locator="../private"),
            lambda x: x["records"][0]["disclosure"].update(text_required=False),
            lambda x: x["records"][0]["disclosure"].update(label="red icon"),
            lambda x: x["records"][0]["disclosure"].update(label="Limitation [LIMIT001]: "),
            lambda x: x["records"][1].update(status="removal_planned"),
            lambda x: x["records"][0].update(status="removed_verified"),
            lambda x: x["records"][0]["evidence"].update(native_acceptance="verified"),
            lambda x: x["records"][0].update(tags=[]),
            lambda x: x.update(scope="live"),
            lambda x: x.update(schema_version=True),
            lambda x: x["records"][0].update(unreviewed_field="fictional"),
        )
        for change in changes:
            candidate = copy.deepcopy(self.data)
            change(candidate)
            with self.subTest(change=change), self.assertRaises(ValueError):
                validate_example(candidate)

    def test_accessible_disclosure_and_protected_boundaries(self):
        text = self.doc.casefold()
        for phrase in ("bold red limitation badge", "color alone", "screen reader",
                       "keyboard navigation", "contrast", "github", "do not rely on custom markdown color css",
                       "not itself a defect", "must not be removed", "permission denial",
                       "uncertain writes remain binding", "do not disguise the issue",
                       "distinct, reasonable alternatives", "exact supported entry point",
                       "not proof of a deployed policy"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)
        for row in self.data["records"]:
            self.assertIn(row["disclosure"]["label"], self.doc)

    def test_topic_and_navigation(self):
        topics = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))["topics"]
        found = [t for t in topics if t["id"] == "GUIDE22"]
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["document"], "docs/LIMITATIONS.md")
        for path in ("README.md", "docs/DEVELOPER_PLAYBOOK.md", "docs/RELIABILITY.md",
                     "docs/TROUBLESHOOTING.md", "docs/LLM_WIKI.md", "docs/MIND_MAP.md",
                     "docs/SETUP_RELEASE.md", "docs/WORKFLOW.md"):
            with self.subTest(path=path):
                self.assertIn("LIMITATIONS.md", (ROOT / path).read_text(encoding="utf-8"))
        self.assertIn("Qwen 4 35B", self.doc)
        self.assertFalse(findings(self.doc))


if __name__ == "__main__":
    unittest.main()
