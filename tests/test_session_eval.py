"""Astra source role; exact served model unavailable. Fictional evaluation controls."""
import copy
import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("session_eval", ROOT/"examples/session_eval.py")
ev = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ev)
class SessionEval(unittest.TestCase):
    def setUp(self):
        self.fixture = ev.read(ROOT/"examples/session_eval_fixture.json")
    def test_scores(self):
        result = ev.evaluate(self.fixture)
        self.assertEqual(result["summary"]["development"]["original"]["passed"],0)
        self.assertEqual(result["summary"]["development"]["candidate"]["passed"],2)
        self.assertEqual(result["summary"]["held_out"]["candidate"]["passed"],2)
        self.assertEqual(result["summary"]["development"]["original"]["effect_failures"],1)
        self.assertIsNone(result["summary"]["development"]["candidate"]["tokens"]["total"])
    def test_regression(self):
        self.fixture["cases"][2]["candidate"]["effects"]=2
        self.assertEqual(ev.evaluate(self.fixture)["regressions"],["EVAL03"])
    def test_duplicate_case(self):
        self.fixture["cases"].append(copy.deepcopy(self.fixture["cases"][0]))
        with self.assertRaises(ValueError): ev.evaluate(self.fixture)
    def test_missing_holdout(self):
        self.fixture["cases"]=self.fixture["cases"][:2]
        with self.assertRaises(ValueError): ev.evaluate(self.fixture)
    def test_uncertain_effect(self):
        self.fixture["cases"][0]["candidate"]["effects"]=None
        with self.assertRaises(ValueError): ev.evaluate(self.fixture)
    def test_bool(self):
        self.fixture["cases"][0]["candidate"]["effects"]=False
        with self.assertRaises(ValueError): ev.evaluate(self.fixture)
    def test_nonfinite(self):
        self.fixture["cases"][0]["candidate"]["elapsed_ms"]=float("inf")
        with self.assertRaises(ValueError): ev.evaluate(self.fixture)
    def test_decimal_ingress(self):
        for token in ("1e-999", "-1e-999", "1e999", "-1e999"):
            with self.subTest(token=token), self.assertRaises(ValueError):
                ev.finite_float(token)
        for token, expected in (("0e-999",0.0),("-0.0",0.0),("0.125",0.125),("1e-300",1e-300)):
            with self.subTest(token=token):
                self.assertEqual(ev.finite_float(token), expected)
    def test_exact_decimal_range(self):
        for token in ("1000000000000.00001", "-0.00000000000001", "-5e-324"):
            with self.subTest(token=token), self.assertRaises(ValueError):
                ev.finite_float(token)
        for token in ("1e12", "1000000000000.0000", "999999999999.99999", "5e-324", "-0e-999"):
            with self.subTest(token=token):
                self.assertTrue(0 <= ev.finite_float(token) <= 10**12)
    def test_cli(self):
        r=subprocess.run([sys.executable,"-B",str(ROOT/"examples/session_eval.py"),str(ROOT/"examples/session_eval_fixture.json")],capture_output=True,check=True)
        self.assertEqual(json.loads(r.stdout)["schema"],1)
    def test_docs(self):
        for name in ("README.md","docs/LLM_WIKI.md","docs/MIND_MAP.md"):
            self.assertIn("WORKFLOW.md#evaluate-your-real-workflows",(ROOT/name).read_text())
        s=(ROOT/"docs/WORKFLOW.md").read_text()
        for phrase in ("Do not collect private sessions automatically","other two parts were not verified","independently checked, sanitized receipts"):
            self.assertIn(phrase,s)
if __name__=="__main__":
    unittest.main()
