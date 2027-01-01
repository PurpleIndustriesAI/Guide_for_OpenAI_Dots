"""OpenAI source assistant, exact served model unavailable: document checks."""
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class PreferencesAndTaskMessages(unittest.TestCase):
    def test_category_profile(self):
        s=(ROOT/'docs/MODEL_ROUTING.md').read_text()
        for v in ('Save your preferred model for each kind of work','GPT 6.3 Astra for resumes tailored from my confirmed facts','GPT 6.2 Sol at Low effort when offered','actual alternative','A saved instruction is not a model selector','separately authorized scope','record unknown'):
            self.assertIn(v,s)
    def test_actual_delivery_and_one_trigger(self):
        s=(ROOT/'docs/EXTERNAL_REMINDERS.md').read_text()
        for v in ('In my experience','The exact cause remains unknown','occurrence CHECK01','one active trigger per logical checkpoint','exact destination receipt','actual work receipts separately','not establish that a Dot received','Only local simulation evidence'):
            self.assertIn(v,s)
        self.assertIn('explicitly supports that authorized sending operation',s)
        self.assertIn('requires the address that owns the Dot',s)
    def test_observed_reports_remain_distinct(self):
        s=(ROOT/'docs/EXTERNAL_REMINDERS.md').read_text()
        for v in ('delivered exactly once','composer was read back empty','stalled during typing or zoom','internal scheduled 15 minute review','A fair comparison would use the same request and project state','These historical observations still need independent reproduction'):
            self.assertIn(v,s)
    def test_matched_comparison_is_proposed(self):
        s=(ROOT/'docs/EXTERNAL_REMINDERS.md').read_text()
        for v in ('two equivalent fictional job records','same task text','model, effort','fresh isolated records','No paid trial or actual comparison is reported here','Do not execute the same real effect twice'):
            self.assertIn(v,s)
        s=(ROOT/'docs/SCHEDULING.md').read_text()
        for v in ('does not establish an internal parser difference','one logical checkpoint identity','actual delivery, actual work receipt','proposed controlled test'):
            self.assertIn(v,s)
    def test_plain_outcome_cue(self):
        for path in ('LIMITATIONS.md','AI_PROSE_USER_ADVOCACY.md'):
            s=(ROOT/'docs'/path).read_text()
            self.assertIn('Rather than claiming...',s)
            self.assertIn('The patch passed the source tests. Next, test the installed app.',s)
        s=(ROOT/'docs/LIMITATIONS.md').read_text()
        self.assertIn('CUE004',s);self.assertIn('A cue alone is not proof of an antifeature',s)
        self.assertIn('Preserve necessary safeguards',s)
    def test_index_and_edition(self):
        d=json.loads((ROOT/'catalog.json').read_text()); self.assertEqual(d['edition'],'1.5.0')
        rows={x['id']:x for x in d['topics']}
        self.assertIn('task_message',rows['GUIDE08']['tags'])
        self.assertIn('matched_comparison',rows['GUIDE37']['tags'])
        self.assertIn('category_preferences',rows['GUIDE45']['tags'])
        self.assertIn('](docs/EXTERNAL_REMINDERS.md)',(ROOT/'README.md').read_text())
if __name__=='__main__':unittest.main()
