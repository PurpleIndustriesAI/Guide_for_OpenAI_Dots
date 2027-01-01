"""Astra source role, exact served model unavailable: documentary contract checks."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class RecursiveBotCycle(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT/'docs/WORKFLOW.md').read_text().split('## Core Bot and Analyze improvement cycle\n',1)[1].split('## 6. Instructions',1)[0]

    def test_stage_sequence_and_independence(self):
        expected = ('independently checks the reported result', 'exact revision', 'Astra investigates', 'A distinct reviewer', 'Codex performs', 'Orion verifies', 'same independent oracle')
        positions = [self.text.index(term) for term in expected]
        self.assertEqual(positions, sorted(positions))
        self.assertIn('actual installed version', self.text)
        self.assertIn('specific step', self.text)
        self.assertIn('A source pass does not finish native acceptance.',self.text)

    def test_schedule_and_effect_fence(self):
        for term in ('Every six hours, when enabled within the agreed schedule and budget', 'Reconcile already active jobs first', 'Do not wait six hours', 'Stop or suspend the schedule', 'never sent again', 'reconcile the previous attempt', 'does not start a schedule'):
            self.assertIn(term,self.text)

    def test_metrics_and_examples(self):
        for term in ('actual durations by stage','error category','model and version if observed','source and package revision','Unknown timing or model identity stays unknown','positive, negative and unseen controls','independent corroboration','successive independent successes'):
            self.assertIn(term,self.text)

    def test_qwen_and_routing_history(self):
        for term in ('January 1, 2027','original start date is unavailable','not a current blanket routing rule','Qwen 4 35B steps','Do not create a duplicate','Never\n   promote your own correction'):
            self.assertIn(term,self.text)
        self.assertNotRegex(self.text,r'[\u2010-\u2015-]')

    def test_catalog_attribution_navigation(self):
        row=next(x for x in json.loads((ROOT/'catalog.json').read_text())['topics'] if x['id']=='GUIDE02')
        self.assertTrue({'core_bot','analyze','six_hour_battery','regression_oracle'}<=set(row['tags']))
        for path in ('README.md','docs/MODEL_ROUTING.md','docs/LLM_WIKI.md','docs/MIND_MAP.md','docs/JOB_BOARD.md'):
            self.assertIn('WORKFLOW.md#core-bot-and-analyze-improvement-cycle',(ROOT/path).read_text())
        entry=next(x for x in json.loads((ROOT/'docs/SECTION_ATTRIBUTION.json').read_text())['pages'] if x['path']=='docs/WORKFLOW.md')
        self.assertTrue(any(x['section']=='Core Bot and Analyze improvement cycle' and 'exact served model unavailable' in x['writer'] for x in entry['sections']))
