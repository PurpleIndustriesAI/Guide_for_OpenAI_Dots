"""OpenAI assistant: guide acceptance checks for scoped instruction packs."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class InstructionPacks(unittest.TestCase):
    def test_catalog_and_navigation(self):
        topics = json.loads((ROOT / "catalog.json").read_text())["topics"]
        self.assertEqual(len({item["id"] for item in topics}), len(topics))
        self.assertIn("docs/PROJECT_INSTRUCTION_PACKS.md", {item["document"] for item in topics})
        for item in ("README.md", "docs/WORKFLOW.md", "docs/LLM_WIKI.md", "docs/MIND_MAP.md", "docs/GIT_KNOWLEDGE_STORE.md"):
            self.assertIn("PROJECT_INSTRUCTION_PACKS.md", (ROOT / item).read_text())

    def test_scope_and_durable_requirements(self):
        text = (ROOT / "docs/PROJECT_INSTRUCTION_PACKS.md").read_text()
        for cue in ("retirement condition", "rollback revision", "Read the effective settings", "application types", "not model weight training", "playback and transcripts were not accessed"):
            self.assertIn(cue.lower(), text.lower())

    def test_artist_fixture(self):
        text = (ROOT / "docs/YOUTUBE_ACCEPTANCE_BATTERY.md").read_text()
        for cue in ("Artist A", "official music video page titles", "actual links privately", "without fetching protected music", "same ordered set"):
            self.assertIn(cue, text)
