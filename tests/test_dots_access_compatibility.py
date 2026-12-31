"""Astra public documentation checks only. No app or update is executed."""
from pathlib import Path
import json
import unittest
from test_guide_privacy import findings

ROOT = Path(__file__).resolve().parents[1]

class Compatibility(unittest.TestCase):
    def test_exact_current_nonrelease_record(self):
        data = json.loads((ROOT/'docs/dots_access_compatibility.json').read_text())
        self.assertEqual(data, {
            'schema_version': 1, 'product': 'Dots Access', 'checked': '2026-12-31',
            'publication_state': 'public_release_unverified', 'release': None,
            'compatibility': [], 'native_acceptance': 'public_release_unverified',
            'distribution': 'no_verified_public_route', 'automatic_update': False,
            'automatic_deregistration': False,
        })
        self.assertIs(type(data['schema_version']), int)
        self.assertIs(data['automatic_update'], False)
        self.assertIs(data['automatic_deregistration'], False)
    def test_no_public_route_or_false_acceptance(self):
        text=(ROOT/'docs/DOTS_ACCESS.md').read_text().casefold()
        for s in ('no verified public dots access release', 'not an installer',
                  'exact current and intended versions', 'sha256', 'signer verification',
                  'do not automatically retry or deregister', 'no third party companion is required',
                  'not dots access, a hosted scheduling connection'):
            self.assertIn(s,text)
        self.assertFalse(findings(text))
    def test_catalog_compatibility_entry_is_unique(self):
        topics=json.loads((ROOT/'catalog.json').read_text())['topics']
        entries=[t for t in topics if t['document']=='docs/DOTS_ACCESS.md']
        self.assertEqual(len(entries),1)
        self.assertEqual(entries[0]['id'],'GUIDE20')
    def test_public_release_checklist_requires_actual_acceptance(self):
        text=(ROOT/'docs/DOTS_ACCESS.md').read_text().casefold()
        for s in ('publication date','architecture','minimum supported protocol','known limitations',
                  'rollback procedure','public distribution','loaded runtime version',
                  'one harmless scoped operation','keep the public package record empty'):
            self.assertIn(s,text)

if __name__=='__main__':unittest.main()
