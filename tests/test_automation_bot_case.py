"""Astra case receipt consistency tests; no real model, account or device calls."""
import json
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
class Case(unittest.TestCase):
 def setUp(self):
  self.r=json.loads((ROOT/'docs/AUTOMATION_BOT_CASE_STUDY.json').read_text());self.rows={x['id']:x for x in self.r['observations']};self.doc=(ROOT/'docs/AUTOMATION_BOT_CASE_STUDY.md').read_text()
 def test_exact_native_facts_are_distinct(self):
  a,b,c=(self.rows[x] for x in ('AB01','AB02','AB03'))
  self.assertEqual((a['passed'],a['total'],b['passed'],b['total']),(2,8,7,7));self.assertNotEqual(a['task'],b['task']);self.assertIsNone(a['elapsed_seconds']);self.assertIsNone(b['elapsed_seconds']);self.assertEqual(b['timing_resolution'],'UI minutes only')
  self.assertEqual((c['failed_calls'],c['total_calls'],c['timeout_seconds']),(3,10,120.338));self.assertTrue(c['interrupt_readback']);self.assertTrue(c['original_state_unchanged']);self.assertEqual(c['acceptance'],'held')
 def test_fixture_and_source_scores_do_not_promote_model(self):
  self.assertEqual([self.rows[x]['controls'] for x in ('AB04','AB05')],[54,73]);self.assertTrue(all(self.rows[x]['model_score'] is None and self.rows[x]['native_acceptance'] is False for x in ('AB04','AB05')))
  x=self.rows['AB06'];self.assertEqual(x['passing_by_iteration'],[2,6,7]);self.assertEqual((x['total'],x['elapsed_seconds']),(7,65.193));self.assertFalse(x['native_acceptance']);self.assertFalse(self.r['promotion']['native_program_qualified']);self.assertFalse(self.r['promotion']['model_weights_edited'])
 def test_missing_resource_and_cost_data_not_inferred(self):
  x=self.rows['AB07'];self.assertTrue(x['process_sample']);self.assertTrue(x['windows_gpu_sample']);self.assertFalse(x['nvml_sample']);self.assertFalse(x['new_inference']);self.assertFalse(x['weight_edits'])
  b=self.r['earlier_public_benchmark'];self.assertTrue(b['rounded_meter']);self.assertEqual(b['visible_shared_allowance_delta_percentage_points'],0);self.assertIsNone(b['attributable_task_cost']);self.assertIsNone(b['cost_savings_percentage'])
 def test_harness_and_weight_boundary(self):
  self.assertEqual(self.r['method'],'Recursive Harness Improvement');self.assertFalse(self.r['instruction_scaling']['model_weight_edits']);self.assertFalse(self.r['instruction_scaling']['parameter_count_alone_predicts_capability']);self.assertIn('proposed comparison',self.r['instruction_scaling']['status']);self.assertIn('Instruction scaling example',self.doc)
 def test_fresh_native_reasoning_receipt(self):
  x=self.rows['AB08'];self.assertEqual((x['passed'],x['total']),(8,8));self.assertEqual(x['exact_expected_and_observed'],[2,0,2,-1,2,-1,0,-1]);self.assertEqual((x['last_working_observed_seconds_after_send'],x['first_finished_exact_readback_seconds_after_send']),(7.513,27.521));self.assertIsNone(x['exact_inference_latency_seconds']);self.assertTrue(x['single_send'] and x['input_readback_verified']);self.assertFalse(x['weight_edits'] or x['external_effects']);self.assertIsNone(x['attributable_task_cost']);self.assertEqual(x['visible_shared_allowance_delta_percentage_points'],0)
 def test_reproduce_fresh_prefix_oracle(self):
  x=self.rows['AB08'];cases=x['synthetic_cases'];self.assertEqual(cases,[[[2,-4,5],3],[[4,-8,6,1],4],[[-3,1,5],0],[[],0],[[1,1,1],3],[[3,-1,-1],4],[[-2,-2,-2],-3],[[0,0,0],1]])
  def first(case):
   values,target=case;total=0
   for index,value in enumerate(values):
    total+=value
    if total>=target:return index
   return -1
  self.assertEqual([first(case) for case in cases],x['exact_expected_and_observed'])
 def test_seen_and_unseen_ladder(self):
  self.assertEqual((self.rows["AB09"]["passed"],self.rows["AB10"]["passed"],self.rows["AB10"]["prefix_groups_passed"]),(8,3,8))
  self.assertIn("not a controlled improvement delta",self.doc)
  self.assertIn("clean sessions",self.doc)
 def test_navigation_and_public_scope(self):
  c=json.loads((ROOT/'catalog.json').read_text());entry=next(x for x in c['topics'] if x['id']=='GUIDE27');self.assertEqual(entry['document'],'docs/AUTOMATION_BOT_CASE_STUDY.md')
  for path in ('README.md','docs/WORKFLOW.md','docs/LLM_WIKI.md','docs/MIND_MAP.md','docs/MEASUREMENT.md','docs/USAGE_BENCHMARK.md'):self.assertIn('AUTOMATION_BOT_CASE_STUDY.md',(ROOT/path).read_text())
  for phrase in ('2 of 8','7 of 7','120.338 seconds','54 controls','73 controls','65.193 seconds','No weights were edited','Minute resolution','Never replay an uncertain action'):
   self.assertIn(phrase,self.doc)
if __name__=='__main__':unittest.main()
