"""OpenAI source assistant, exact served model unavailable: documentation controls."""
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ModelRouting(unittest.TestCase):
    def test_human_first_and_navigation(self):
        content=(ROOT/'docs/MODEL_ROUTING.md').read_text()
        self.assertLess(content.index('Think of your AI as a team'),content.index('## Instructions for the coordinating AI'))
        self.assertIn('](docs/MODEL_ROUTING.md)',(ROOT/'README.md').read_text())
        for file in ('docs/LLM_WIKI.md','docs/MIND_MAP.md'):
            self.assertIn('](MODEL_ROUTING.md)',(ROOT/file).read_text())
        self.assertEqual(next(x['document'] for x in json.loads((ROOT/'catalog.json').read_text())['topics'] if x['id']=='GUIDE45'),'docs/MODEL_ROUTING.md')
    def test_routine_noncoding_example(self):
        s=(ROOT/'docs/MODEL_ROUTING.md').read_text()
        for value in ('collection of meme images','direct Dot tools or a qualified small local model','Keep the originals intact','Verify five sample entries'):
            self.assertIn(value,s)
    def test_actual_model_and_effort(self):
        s=(ROOT/'docs/MODEL_ROUTING.md').read_text()
        for text in ('GPT 6.3 Astra Ultra if available','GPT 6.2 Sol at Low effort if offered','Classic chat','Local Qwen 4 35B','/model','/goal','/persistent','/subagents','reasoning effort is fixed','loaded model'):
            self.assertIn(text,s)
    def test_swarm_and_budget_boundaries(self):
        s=(ROOT/'docs/MODEL_ROUTING.md').read_text()
        for text in ('one writer per file','independent reviewer','one native actor','does count','separate provider charges','does not assume separate workers are free','record unknown'):
            self.assertIn(text,s)
    def test_reversible_training_qualification(self):
        s=(ROOT/'docs/MODEL_ROUTING.md').read_text()
        for text in ('held out test','Keep the base weights unchanged','reversible adapter','No training run is claimed','Do not overwrite weights','same tests and fresh unseen tasks'):
            self.assertIn(text,s)
if __name__=='__main__': unittest.main()
