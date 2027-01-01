"""Astra fictional private profile structure controls, never actual personal records."""
import copy
import json
from pathlib import Path
import unittest
from test_context_continuity import require, shape, stable_id, utc, nonempty
from test_guide_privacy import findings, nested_findings

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / 'docs/verified_profile.example.json'
VALUES = {'compact', 'expanded'}
CATEGORIES = {'format_preference', 'document_format'}
SOURCES = {'owner_statement', 'document_observation', 'provider_observation'}


def validate(profile):
    shape(profile, 'schema_version scope checked_at_utc fields')
    require(type(profile['schema_version']) is int and profile['schema_version'] == 1 and profile['scope'] == 'fictional_example')
    checked = utc(profile['checked_at_utc']); require(type(profile['fields']) is list)
    by_id = {}; evidence_ids = set()
    for f in profile['fields']:
        shape(f, 'id category state value updated_at_utc evidence next_action superseded_by')
        key = stable_id(f['id']); require(key not in by_id and f['category'] in CATEGORIES)
        require(f['state'] in ('verified', 'pending', 'conflicted', 'superseded') and nonempty(f['next_action']))
        updated = utc(f['updated_at_utc']); require(updated <= checked)
        require(type(f['evidence']) is list)
        seen = set()
        for e in f['evidence']:
            shape(e, 'id source_class observed_at_utc value')
            eid = stable_id(e['id']); require(eid not in evidence_ids and e['source_class'] in SOURCES)
            evidence_ids.add(eid)
            require(type(e['value']) is str and e['value'] in VALUES and utc(e['observed_at_utc']) <= updated)
            seen.add(e['value'])
        if f['state'] == 'verified':
            require(type(f['value']) is str and f['value'] in VALUES and seen == {f['value']} and f['superseded_by'] is None)
        elif f['state'] == 'pending':
            require(f['value'] is None and len(seen) <= 1 and f['superseded_by'] is None)
        elif f['state'] == 'conflicted':
            require(f['value'] is None and len(seen) >= 2 and f['superseded_by'] is None)
        else:
            require(f['value'] is None and len(seen) == 1)
            stable_id(f['superseded_by'])
        by_id[key] = f
    for f in by_id.values():
        if f['state'] != 'superseded': continue
        successor = by_id.get(f['superseded_by'])
        require(successor is not None and successor['state'] == 'verified' and successor['category'] == f['category'] and utc(successor['updated_at_utc']) > utc(f['updated_at_utc']))
    require(not nested_findings(profile))
    return profile


class TestVerifiedProfile(unittest.TestCase):
    def setUp(self): self.data = json.loads(EXAMPLE.read_text())
    def bad(self, change):
        value = copy.deepcopy(self.data); change(value)
        with self.assertRaises((ValueError,TypeError)): validate(value)
    def test_example_and_public_doc_privacy(self):
        self.assertEqual(validate(self.data), self.data)
        self.assertFalse(findings((ROOT/'docs/VERIFIED_PROFILE.md').read_text()))
    def test_verified_requires_matching_source(self):
        self.bad(lambda d: d['fields'][0].update(evidence=[]))
        self.bad(lambda d: d['fields'][0].update(value='expanded'))
        self.bad(lambda d: d['fields'][0]['evidence'][0].update(source_class='model_guess'))
    def test_temporal_custody(self):
        self.bad(lambda d: d['fields'][0]['evidence'][0].update(observed_at_utc='2000-01-01T11:00:01Z'))
        self.bad(lambda d: d['fields'][0].update(updated_at_utc='2000-01-01T12:00:01Z'))
        self.bad(lambda d: d['fields'][0]['evidence'][0].update(observed_at_utc='2000-02-30T00:00:00Z'))
    def test_conflict_not_collapsed(self):
        self.bad(lambda d: d['fields'][2].update(value='compact'))
        self.bad(lambda d: d['fields'][2].update(state='verified',value='compact'))
        self.bad(lambda d: d['fields'][2]['evidence'].pop())
        self.bad(lambda d: d['fields'][2].update(state='pending'))
    def test_pending_not_verified(self):
        self.bad(lambda d: d['fields'][1].update(value='compact'))
        self.bad(lambda d: d['fields'][1].update(state='verified',value='compact'))
    def test_duplicate_ids_and_secret_fields(self):
        self.bad(lambda d: d['fields'].append(d['fields'][0]))
        self.bad(lambda d: d['fields'][2]['evidence'][0].update(id='EXAMPLE01'))
        self.bad(lambda d: d['fields'][0].update(secret='fictional-only'))
        self.bad(lambda d: d['fields'][0].update(value='private reference'))
        self.bad(lambda d: d['fields'][0].update(next_action='/'+'home'+'/fictional/document'))
    def test_free_text_credential_and_identifier_sentinels(self):
        for token in ('password'+'='+'fictional-value','api_key'+': '+chr(34)+'fictional-value'+chr(34),'000'+'-00-0000','fictional'+chr(64)+'example.invalid','libfile_'+'x'*24):
            self.bad(lambda d: d['fields'][0].update(next_action=token))
        validate(self.data)

    def test_supersession_requires_new_verified_target(self):
        old={'id':'FACT04','category':'format_preference','state':'superseded','value':None,'updated_at_utc':'2000-01-01T10:59:00Z','evidence':[{'id':'EXAMPLE04','source_class':'owner_statement','observed_at_utc':'2000-01-01T10:55:00Z','value':'expanded'}],'next_action':'Retain fictional prior record','superseded_by':'FACT01'}
        self.data['fields'].append(old);validate(self.data)
        self.bad(lambda d: d['fields'][3].update(superseded_by='FACT02'))
        self.bad(lambda d: d['fields'][3].update(updated_at_utc='2000-01-01T11:00:00Z'))
        self.bad(lambda d: d['fields'][3].update(superseded_by='FACT04'))
    def test_unknown_schema_or_actual_scope_held(self):
        self.bad(lambda d: d.update(schema_version=True))
        self.bad(lambda d: d.update(scope='actual_profile'))


if __name__ == '__main__': unittest.main()
