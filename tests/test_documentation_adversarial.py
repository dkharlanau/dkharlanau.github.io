"""Independent regression checks from the documentation study's technical review.

These 35 cases preserve the reviewer's invalid-evidence and scoring probes. They
use the published synthetic fixtures without running the benchmark, calling an
LLM, loading a tokenizer, or writing result files. Passing them is a functional
regression result, not an estimate of performance on unseen documentation.
"""
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'datasets' / 'documentation-contracts'
sys.path.insert(0, str(ROOT / 'scripts'))

from lib.documentation_contracts import classify_drift, render_record, revision_baseline
from documentation_benchmark import score_blocks


def comparable_event():
    events = json.loads((DATA / 'drift-events.json').read_text(encoding='utf-8'))['events']
    return next(event for event in events if event['id'] == 'D01')


# Expected states were chosen by the reviewer, not produced by classify_drift.
# Register each case as its own unittest method so both unittest and pytest report
# all 28 drift probes individually. Each probe receives a fresh fixture copy.
DRIFT_CASES = [
    ('complete_comparable_evidence', lambda e: None, 'ALIGNED'),
    ('both_missing_scope',
     lambda e: (e['policy'].pop('scope'), e['snapshots'].pop('scope')), 'UNVERIFIED'),
    ('both_empty_scope',
     lambda e: (e['policy'].__setitem__('scope', {}), e['snapshots'].__setitem__('scope', {})), 'UNVERIFIED'),
    ('both_missing_schema_version',
     lambda e: (e['policy'].pop('schema_version'), e['snapshots'].pop('schema_version')), 'UNVERIFIED'),
    ('both_unknown_schema_version',
     lambda e: (e['policy'].__setitem__('schema_version', '99.0'),
                e['snapshots'].__setitem__('schema_version', '99.0')), 'UNVERIFIED'),
    ('both_missing_policy_revision',
     lambda e: (e['policy'].pop('revision'), e['snapshots'].pop('policy_revision')), 'UNVERIFIED'),
    ('both_empty_policy_revision',
     lambda e: (e['policy'].__setitem__('revision', ''),
                e['snapshots'].__setitem__('policy_revision', '')), 'UNVERIFIED'),
    ('both_empty_field_maps',
     lambda e: (e['policy'].__setitem__('fields', {}), e['snapshots'].__setitem__('fields', {})), 'UNVERIFIED'),
    ('impossible_observation_date',
     lambda e: e['snapshots'].__setitem__('observed_at', '2026-11-99'), 'UNVERIFIED'),
    ('null_observation_date',
     lambda e: e['snapshots'].__setitem__('observed_at', None), 'UNVERIFIED'),
    ('empty_evidence_list', lambda e: e.__setitem__('snapshots', []), 'UNVERIFIED'),
    ('null_evidence_member', lambda e: e.__setitem__('snapshots', [None]), 'UNVERIFIED'),
    ('missing_policy_effective_date', lambda e: e['policy'].pop('effective_from'), 'UNVERIFIED'),
    ('impossible_assessment_date', lambda e: e.__setitem__('as_of', '2026-11-99'), 'UNVERIFIED'),
    ('missing_assessment_date', lambda e: e.__setitem__('as_of', None), 'UNVERIFIED'),
    ('future_observation',
     lambda e: e['snapshots'].__setitem__('observed_at', '2026-12-04'), 'UNVERIFIED'),
    ('evidence_before_policy',
     lambda e: e['snapshots'].__setitem__('observed_at', '2026-10-31'), 'UNVERIFIED'),
    ('wrong_scope_is_distinct_from_missing',
     lambda e: e['snapshots']['scope'].__setitem__('company', 'REVIEWER-DEMO'), 'NOT_COMPARABLE'),
    ('unmapped_prose_change', lambda e: e.__setitem__('unresolved_prose_change', True), 'UNVERIFIED'),
    ('one_sided_inclusive_operator_change',
     lambda e: e['snapshots']['fields'].__setitem__('operator', '>'), 'DIVERGED'),
    ('one_sided_exception_removal',
     lambda e: e['snapshots']['fields'].__setitem__('exceptions', []), 'DIVERGED'),
    ('duplicate_matching_evidence',
     lambda e: e.__setitem__('snapshots', [e['snapshots'], copy.deepcopy(e['snapshots'])]), 'ALIGNED'),
    ('both_null_scope_values',
     lambda e: (e['policy']['scope'].__setitem__('company', None),
                e['snapshots']['scope'].__setitem__('company', None)), 'UNVERIFIED'),
    ('both_blank_scope_values',
     lambda e: (e['policy']['scope'].__setitem__('company', ''),
                e['snapshots']['scope'].__setitem__('company', '')), 'UNVERIFIED'),
    ('both_null_measurement_units',
     lambda e: (e['policy']['fields'].__setitem__('unit', None),
                e['snapshots']['fields'].__setitem__('unit', None)), 'UNVERIFIED'),
    ('both_nonfinite_numeric_values',
     lambda e: (e['policy']['fields'].__setitem__('value', float('nan')),
                e['snapshots']['fields'].__setitem__('value', float('nan'))), 'UNVERIFIED'),
    ('stale_matching_evidence', lambda e: e.__setitem__('as_of', '2027-12-03'), 'UNVERIFIED'),
    ('partial_snapshot_coverage', lambda e: e['snapshots'].__setitem__('coverage', 'partial'), 'UNVERIFIED'),
]


class AdversarialDriftChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = comparable_event()


def drift_test(change, expected):
    def test(self):
        event = copy.deepcopy(self.base)
        change(event)
        actual = classify_drift(
            event['policy'], event['snapshots'], event['as_of'],
            event['unresolved_prose_change'],
        )
        self.assertEqual(actual['status'], expected, actual)
    return test


for case_name, mutation, expected_state in DRIFT_CASES:
    setattr(AdversarialDriftChecks, 'test_' + case_name, drift_test(mutation, expected_state))


class AdversarialRevisionAlarmChecks(unittest.TestCase):
    def test_revision_alarm_does_not_require_config_evidence(self):
        event = comparable_event()
        event['source_revision_after'] = '12'
        event['snapshots'] = None
        self.assertEqual(revision_baseline(event), 'ALERT')


class AdversarialEvidenceChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        records = json.loads((DATA / 'corpus.json').read_text(encoding='utf-8'))['records']
        cls.records_by_id = {record['id']: record for record in records}
        cls.record = cls.records_by_id['COM-RET']
        cls.required = ['COM-RET.exception']

    def score(self, blocks, mode):
        return score_blocks(blocks, mode, self.required, self.records_by_id)

    def test_intact_markdown_fact(self):
        text = render_record(self.record, 'full_markdown')
        self.assertEqual(self.score([('COM-RET', text)], 'full_markdown')['retained'], 1)

    def test_removed_negation_is_lost_evidence(self):
        text = render_record(self.record, 'full_markdown')
        self.assertIn('must not be auto-approved', text)
        changed = text.replace('must not be auto-approved', 'must be auto-approved')
        self.assertEqual(self.score([('COM-RET', changed)], 'full_markdown')['retained'], 0)

    def test_fact_in_wrong_record_is_not_credit(self):
        text = render_record(self.record, 'full_markdown')
        self.assertEqual(self.score([('COM-REF', text)], 'full_markdown')['retained'], 0)

    def test_fact_id_without_full_text_is_not_credit(self):
        score = self.score([('COM-RET', 'COM-RET.exception')], 'full_markdown')
        self.assertEqual(score['retained'], 0)

    def test_intact_json_fact(self):
        text = render_record(self.record, 'compact_core')
        self.assertEqual(self.score([('COM-RET', text)], 'compact_core')['retained'], 1)

    def test_conflicting_json_identity_rejected(self):
        payload = json.loads(render_record(self.record, 'compact_core'))
        payload['record'] = 'COM-REF'
        score = self.score([('COM-RET', json.dumps(payload))], 'compact_core')
        self.assertEqual(score['retained'], 0)
        self.assertEqual(score['invalid_block_ids'], ['COM-RET'])


if __name__ == '__main__':
    unittest.main()
