"""Astra source role, exact served model unavailable: documentation checks."""
import json
import re
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class NativeCapabilityCycle(unittest.TestCase):
    def setUp(self):
        self.text=(ROOT/'docs/DOTS_ACCESS.md').read_text().split('## Three hour native capability cycle\n',1)[1].split('## What is public today',1)[0]
    def test_three_distinct_native_oracles(self):
        for token in ('| Browser |','| Inference |','| Computer control |','actual Dots Access browser route','separate deterministic oracle','action specific effect receipt and restoration readback','A successful browser read does not establish input control'):
            self.assertIn(token,self.text)
    def test_cadence_and_one_ledger(self):
        for token in ('every three hours','six hour Core Bot and Analyze regression battery','one shared job ledger','one owner and one active correction','actually saved the requested interval','Do not stack schedules','not an active schedule'):
            self.assertIn(token,self.text)
    def test_routing_and_uncertain_effect(self):
        for token in ('Orion reproduces','Astra prepares','distinct reviewer','Codex installs and tests','Orion independently repeats','qualified Core Bot','Never replay an uncertain live action','missing route is a specific dependency','Do not install, change registration or repeat effects on your own'):
            self.assertIn(token,self.text)
    def test_navigation_and_technical_punctuation(self):
        for filename in ('README.md','docs/WORKFLOW.md','docs/SCHEDULING.md','docs/MIND_MAP.md','docs/LLM_WIKI.md'):
            self.assertIn('DOTS_ACCESS.md#three-hour-native-capability-cycle',(ROOT/filename).read_text())
        row=next(x for x in json.loads((ROOT/'catalog.json').read_text())['topics'] if x['document']=='docs/DOTS_ACCESS.md')
        self.assertTrue({'three_hour_battery','browser','inference','computer_control'}<=set(row['tags']))
        human=re.sub(r'\]\([^)]*\)',']',self.text)
        human=re.sub(r'^\| ---.*$','',human,flags=re.M)
        self.assertNotRegex(human,r'[\u2010-\u2015-]')
