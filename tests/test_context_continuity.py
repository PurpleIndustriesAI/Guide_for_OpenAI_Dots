"""Astra fictional board validation controls; no live telemetry, reminder or job access."""
import copy
from datetime import datetime
import json
from pathlib import Path
import re
import unittest
from test_guide_privacy import findings, nested_findings

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / 'docs/context_board.example.json'
ID = re.compile(r'[A-Z][A-Z0-9]{2,23}\Z')
STATES = {'ready', 'running', 'candidate', 'reviewed', 'published', 'installed', 'verified', 'held', 'failed', 'unknown'}


def require(value):
    if not value:
        raise ValueError('invalid fictional board')


def shape(value, keys):
    require(type(value) is dict and set(value) == set(keys.split()))


def nonempty(value):
    return type(value) is str and bool(value.strip()) and len(value) <= 200


def stable_id(value):
    require(type(value) is str and ID.fullmatch(value) is not None)
    return value


def utc(value):
    require(type(value) is str and re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z', value) is not None)
    return datetime.strptime(value, '%Y-%m-%dT%H:%M:%SZ')


def unknown_or_observed(row, fields, board, positive):
    shape(row, 'state ' + ' '.join(fields))
    if row['state'] == 'unknown':
        require(all(row[key] is None for key in fields))
        return False
    require(row['state'] == positive and nonempty(row['source']))
    require(utc(row['observed_at_utc']) <= board)
    return True


def validate(data):
    shape(data, 'schema_version scope board_at_utc transition telemetry message_estimate carry_forward reminders jobs new_verified_outcomes')
    require(type(data['schema_version']) is int and data['schema_version'] == 1 and data['scope'] == 'fictional_example')
    board = utc(data['board_at_utc'])
    t, tele, est = data['transition'], data['telemetry'], data['message_estimate']
    transition = unknown_or_observed(t, ('observed_at_utc', 'source'), board, 'observed')
    telemetry = unknown_or_observed(tele, ('remaining_percent', 'remaining_tokens', 'observed_at_utc', 'source', 'sample_scope'), board, 'measured')
    if telemetry:
        require(type(tele['remaining_percent']) is int and 0 <= tele['remaining_percent'] <= 100)
        require(tele['remaining_tokens'] is None or (type(tele['remaining_tokens']) is int and tele['remaining_tokens'] >= 0))
        require(tele['sample_scope'] in ('before_transition', 'after_transition', 'current_session'))
        if tele['sample_scope'] in ('before_transition', 'after_transition'):
            require(transition)
            sample, event = utc(tele['observed_at_utc']), utc(t['observed_at_utc'])
            require(sample < event if tele['sample_scope'] == 'before_transition' else sample >= event)
        elif transition:
            require(utc(tele['observed_at_utc']) >= utc(t['observed_at_utc']))
    estimate = unknown_or_observed(est, ('messages', 'observed_at_utc', 'source', 'method', 'sample_count', 'sample_tokens_per_message', 'limits'), board, 'estimated')
    if estimate:
        require(type(est['messages']) is int and est['messages'] >= 0 and nonempty(est['limits']))
        if est['method'] == 'observed_consumption':
            require(telemetry and tele['sample_scope'] != 'before_transition' and tele['remaining_tokens'] is not None and type(est['sample_count']) is int and est['sample_count'] > 0 and utc(est['observed_at_utc']) >= utc(tele['observed_at_utc']))
            require(type(est['sample_tokens_per_message']) is int and est['sample_tokens_per_message'] > 0 and est['messages'] == tele['remaining_tokens'] // est['sample_tokens_per_message'])
        else:
            require(est['method'] == 'provider_estimate' and est['sample_count'] is None and est['sample_tokens_per_message'] is None)
    for k in ('jobs', 'carry_forward', 'reminders', 'new_verified_outcomes'):
        require(type(data[k]) is list)
    jobs = {}
    for j in data['jobs']:
        shape(j, 'id state evidence_kind evidence owner next_action blocker')
        key = stable_id(j['id'])
        require(key not in jobs and j['state'] in STATES and nonempty(j['owner']) and nonempty(j['next_action']))
        require(j['blocker'] is None or nonempty(j['blocker']))
        require(j['state'] not in ('held', 'failed', 'unknown') or nonempty(j['blocker']))
        require(j['evidence_kind'] in ('source_test', 'attempt_receipt', 'destination_acceptance', 'publication_receipt', 'installation_receipt', 'none'))
        if j['evidence_kind'] == 'none':
            require(j['evidence'] is None)
        else:
            stable_id(j['evidence'])
        if j['state'] == 'verified':
            require(j['evidence_kind'] == 'destination_acceptance' and j['blocker'] is None)
        jobs[key] = j
    carry = [stable_id(i) for i in data['carry_forward']]
    require(len(carry) == len(set(carry)) and set(carry) == {i for i,j in jobs.items() if j['state'] != 'verified'})
    new = [stable_id(i) for i in data['new_verified_outcomes']]
    require(len(new) == len(set(new)) and all(i in jobs and jobs[i]['state'] == 'verified' for i in new))
    reminders = set()
    for r in data['reminders']:
        shape(r, 'id state next_at_utc receipt')
        key = stable_id(r['id']); require(key not in reminders); reminders.add(key)
        if r['state'] == 'unknown':
            require(r['next_at_utc'] is None and r['receipt'] is None)
        else:
            require(r['state'] == 'verified' and utc(r['next_at_utc']) > board)
            stable_id(r['receipt'])
    require(not nested_findings(data))
    return data


class TestContextContinuity(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(EXAMPLE.read_text())

    def bad(self, edit):
        value = copy.deepcopy(self.data)
        edit(value)
        with self.assertRaises((ValueError, TypeError)):
            validate(value)

    def test_example_and_privacy(self):
        self.assertEqual(validate(self.data), self.data)
        self.assertFalse(findings(EXAMPLE.read_text()))
        self.assertFalse(findings((ROOT/'docs/CONTEXT_CONTINUITY.md').read_text()))

    def test_unknown_not_zero(self):
        self.bad(lambda d: d['telemetry'].update(remaining_percent=0))
        self.bad(lambda d: d['transition'].update(observed_at_utc='2000-01-01T11:00:00Z'))
        self.bad(lambda d: d['message_estimate'].update(messages=0))

    def test_observed_telemetry_and_staleness(self):
        self.data['transition'].update(state='observed', observed_at_utc='2000-01-01T11:00:00Z', source='fictional event')
        self.data['telemetry'].update(state='measured', remaining_percent=42, observed_at_utc='2000-01-01T11:01:00Z', source='fictional meter', sample_scope='after_transition')
        validate(self.data)
        self.bad(lambda d: d['telemetry'].update(remaining_percent=True))
        self.bad(lambda d: d['telemetry'].update(observed_at_utc='2000-01-01T10:59:59Z'))
        self.bad(lambda d: d['telemetry'].update(observed_at_utc='2000-01-01T12:00:01Z'))
        self.bad(lambda d: d['telemetry'].update(remaining_percent=101))

    def test_estimates_require_supported_sources(self):
        self.data['message_estimate'].update(state='estimated', messages=3, observed_at_utc='2000-01-01T11:00:00Z', source='fictional estimator', method='observed_consumption', sample_count=4, sample_tokens_per_message=100, limits='fictional range')
        with self.assertRaises(ValueError):validate(self.data)
        self.data['telemetry'].update(state='measured', remaining_percent=20, remaining_tokens=350, observed_at_utc='2000-01-01T10:59:00Z', source='fictional meter', sample_scope='current_session')
        validate(self.data)
        self.bad(lambda d: d['message_estimate'].update(sample_count=0))
        self.bad(lambda d: d['telemetry'].update(remaining_tokens=None))
        self.bad(lambda d: d['message_estimate'].update(messages=99))
        self.bad(lambda d: d['message_estimate'].update(method='generic_maximum_window'))
        self.bad(lambda d: d['message_estimate'].update(limits=None))
        self.data['message_estimate'].update(method='provider_estimate',sample_count=None,sample_tokens_per_message=None)
        validate(self.data)

    def test_no_synthetic_completion(self):
        self.bad(lambda d: d.update(new_verified_outcomes=['DEMO01']))
        self.bad(lambda d: d['jobs'][0].update(state='verified'))
        self.bad(lambda d: d['jobs'][1].update(blocker=None))
        self.data['jobs'][0].update(state='verified',evidence_kind='destination_acceptance')
        self.data['carry_forward']=['DEMO02'];self.data['new_verified_outcomes']=['DEMO01']
        validate(self.data)

    def test_duplicate_and_carry_forward(self):
        self.bad(lambda d: d['jobs'].append(d['jobs'][0]))
        self.bad(lambda d: d['carry_forward'].append('DEMO01'))
        self.bad(lambda d: d['carry_forward'].remove('DEMO02'))
        self.bad(lambda d: d['reminders'].append(d['reminders'][0]))
        self.bad(lambda d: d['reminders'][0].update(next_at_utc='2000-01-02T12:00:00Z'))
        self.data['reminders'][0].update(state='verified',next_at_utc='2000-01-02T12:00:00Z',receipt='FIXTURE03')
        validate(self.data)

    def test_free_text_public_privacy(self):
        tokens=('fictional'+chr(64)+'example.invalid', 'password'+'='+'fictional-value', '000'+'-00-0000', 'api_key'+': '+chr(34)+'fictional-value'+chr(34), 'libfile_'+'x'*24)
        for token in tokens:
            self.bad(lambda d: d['jobs'][0].update(next_action=token))
            self.bad(lambda d: d['jobs'][1].update(blocker=token))
            self.bad(lambda d: d['jobs'][0].update(owner=token))
        self.data['transition'].update(state='observed',observed_at_utc='2000-01-01T11:00:00Z',source='fictional event')
        validate(self.data)
        for token in tokens:self.bad(lambda d: d['transition'].update(source=token))

    def test_timestamp_and_unknown_schema(self):
        self.bad(lambda d: d.update(board_at_utc='2000-02-30T00:00:00Z'))
        self.bad(lambda d: d.update(schema_version=True))
        self.bad(lambda d: d.update(scope='live_account'))
        self.bad(lambda d: d['telemetry'].update(unreviewed=True))


if __name__ == '__main__':
    unittest.main()
