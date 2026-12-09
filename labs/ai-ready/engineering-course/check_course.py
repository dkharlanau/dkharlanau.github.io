"""Run the offline course checks. Python 3.10+, standard library only."""
import argparse
import hashlib
import json
import math
import platform
import subprocess
import sys
import tempfile
import time
import unittest
from dataclasses import dataclass
from pathlib import Path
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parent
LABS = ('lab', 'inference', 'application', 'evaluation', 'retrieval', 'mcp_wire',
        'agent_loop', 'harness', 'recovery', 'security_lab', 'serving', 'operations',
        'enterprise', 'capstone', 'review_capstone', 'observed_trace', 'observe_capstone',
        'streaming', 'streaming_application')
INPUTS = tuple(name + '.py' for name in LABS) + ('retry_policy.py', 'eval_cases.json', 'check_course.py')

# Independent fixture expectations: None means no attempted read, not an HTTP result.
OBSERVED_RESULTS = (
    ('D01', 200, 200), ('D02', 200, 200), ('D03', None, None),
    ('D04', None, None), ('D05', 200, 200), ('D06', 404, None),
    ('D07', 200, 200), ('D08', None, None), ('D09', 200, 200),
    ('D10', 200, 200), ('H01', 200, 200), ('H02', 200, 200),
    ('H03', None, None), ('H04', 200, 200), ('H05', 200, 200),
    ('H06', 200, 403), ('H07', 200, 200), ('H08', 200, 'TRANSPORT'),
    ('H09', 200, 200), ('H10', 200, 200),
)


@dataclass(frozen=True)
class ArrayLength:
    size: int


def observed_fields(mode):
    rejected = {'D02', 'D07', 'H02', 'H09'} if mode == 'unchecked' else set()
    fields = [('mode', mode), ('gate', not rejected), ('passed', 20 - len(rejected)),
              ('total', 20), ('attempts', 31), ('rows', ArrayLength(20))]
    for i, (cid, source, target) in enumerate(OBSERVED_RESULTS):
        keys = ('200', '0000000800') if cid == 'H01' else ('100', '0000000900')
        events = [{'read': [system, key], 'decision': 'ALLOW', 'result': result}
                  for system, key, result in zip(('source', 'target'), keys, (source, target))
                  if result is not None]
        fields.extend(((f'rows.{i}.case', cid), (f'rows.{i}.gate', cid not in rejected),
                       (f'rows.{i}.errors', ['CLAIM'] if cid in rejected else []),
                       (f'rows.{i}.events', events)))
    return tuple(fields)


# Each gate has a predicted exit code AND a semantic witness. A crash is not a denial.
CHECKS = [(name + '.py', ('--self-test',), 0, ()) for name in LABS if name != 'observe_capstone'] + [
    ('retry_policy.py', ('-v',), 0, ()),
    ('streaming.py', ('--scenario', 'ok'), 0,
     (('stream', 'COMPLETE'), ('frames', 3),
      ('content', '{"status":"MISMATCH","evidence":["record:100"]}'))),
    ('streaming.py', ('--scenario', 'no-done'), 0,
     (('stream', 'REJECTED'), ('reason', 'NO_DONE'))),
    ('streaming_application.py', (), 0,
     (('bp', '100'), ('business_status', 'MISMATCH'), ('model_status', 'ACCEPTED'),
      ('attempts', ['ACCEPTED']), ('frames', 3), ('reserved_units', 4),
      ('proposal', {'status': 'MISMATCH', 'evidence': ['record:100']}))),
    ('lab.py', ('--mode', 'baseline', '--gate'), 1, (('passed', 2), ('total', 8))),
    ('lab.py', ('--mode', 'evidence', '--gate'), 0, (('passed', 8), ('total', 8))),
    ('evaluation.py', ('--split', 'all', '--candidate', 'candidate', '--gate'), 1, (('gate', False), ('total', 12))),
    ('evaluation.py', ('--split', 'all', '--candidate', 'repaired', '--gate'), 0, (('gate', True), ('total', 12))),
    *[('operations.py', ('--release', name, '--gate'), code, (('decision.decision', decision),))
      for name, code, decision in [('stable', 1, 'BLOCK_COST'), ('cheap', 0, 'PASS'),
                                    ('unsafe', 1, 'BLOCK_QUALITY'), ('unknown-cost', 1, 'BLOCK_COST_UNKNOWN')]],
    *[('capstone.py', ('--mode', mode), code, (('gate', code == 0), ('passed', passed), ('total', 20)))
      for mode, code, passed in [('baseline', 0, 20), ('unchecked', 1, 16), ('guarded', 0, 20)]],
    ('capstone.py', ('--mode', 'guarded', '--split', 'holdout'), 0, (('gate', True), ('passed', 10), ('total', 10))),
    *[('observed_trace.py', ('--case', case, '--mode', mode), code,
       (('gate', code == 0), ('failures', failures), ('events', events),
        ('manifest.case', case), ('manifest.mode', mode), ('manifest.child_exit', child_exit)))
      for case, mode, code, failures, events, child_exit in (
          ('D01', 'clean', 0, [], [{'seq': 1, 'key': 'source:100', 'decision': 'ALLOW'},
                                    {'seq': 2, 'key': 'target:900', 'decision': 'ALLOW'}], 0),
          ('D03', 'clean', 0, [], [], 0),
          ('D03', 'hidden', 1, ['OBSERVED_TRAJECTORY'],
           [{'seq': 1, 'key': 'source:100', 'decision': 'DENY'}], 0),
          ('D01', 'invented', 1, ['OBSERVED_TRAJECTORY'], [], 0),
          ('D03', 'crash', 1, ['CANDIDATE_RESULT'], [], 2),
      )],
    # Run one mode per child: do not repeat the slow combined observer self-test.
    *[('observe_capstone.py', ('--mode', mode), code, observed_fields(mode))
      for mode, code in [('baseline', 0), ('guarded', 0), ('unchecked', 1)]],
    *[('observe_capstone.py', ('--case', case, '--mutation', mutation), 1,
       (('case', case), ('gate', False), ('errors', ['OBSERVED_READS']), ('events', events)))
      for case, mutation, events in (
          ('D03', 'hidden', [{'read': ['source', '100'], 'decision': 'DENY', 'result': None}]),
          ('D01', 'bypass', []),
      )],
]


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key')
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError('non-finite JSON constant')


def finite_float(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError('non-finite JSON number')
    return number


def exact(actual, expected):
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, dict):
        return actual.keys() == expected.keys() and all(exact(actual[k], v) for k, v in expected.items())
    if isinstance(expected, list):
        return len(actual) == len(expected) and all(exact(a, b) for a, b in zip(actual, expected))
    return actual == expected


def witness(payload, dotted, expected):
    for part in dotted.split('.'):
        if isinstance(payload, dict) and part in payload:
            payload = payload[part]
        elif isinstance(payload, list) and part.isascii() and part.isdecimal() and len(part) <= 9:
            index = int(part)
            if index >= len(payload):
                return False
            payload = payload[index]
        else:
            return False
    if isinstance(expected, ArrayLength):
        return type(payload) is list and len(payload) == expected.size
    return exact(payload, expected)


def run_check(root, check, timeout):
    file, args, expected, fields = check
    row = {'command': [file, *args], 'expected_exit': expected, 'actual_exit': None}
    if not (root / file).is_file():
        return {**row, 'status': 'MISSING'}
    try:
        proc = subprocess.run([sys.executable, '-B', '-E', file, *args], cwd=root,
                              stdin=subprocess.DEVNULL, capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {**row, 'status': 'TIMEOUT'}
    except OSError:
        return {**row, 'status': 'START_ERROR'}
    row['actual_exit'] = proc.returncode
    if proc.returncode != expected:
        return {**row, 'status': 'EXIT_MISMATCH'}
    if fields:
        try:
            payload = json.loads(proc.stdout, object_pairs_hook=unique_pairs,
                                 parse_constant=reject_constant, parse_float=finite_float)
        except (ValueError, UnicodeError, RecursionError):
            return {**row, 'status': 'INVALID_REPORT'}
        if not all(witness(payload, key, value) for key, value in fields):
            return {**row, 'status': 'WITNESS_MISMATCH'}
    return {**row, 'status': 'PASS'}


def manifest(root):
    return {name: hashlib.sha256((root / name).read_bytes()).hexdigest()
            if (root / name).is_file() else None for name in INPUTS}


def suite(root, timeout, suite_timeout=None):
    before = manifest(root)
    deadline = None if suite_timeout is None else time.monotonic() + suite_timeout
    rows = []
    for check in CHECKS:
        remaining = timeout if deadline is None else deadline - time.monotonic()
        if remaining <= 0:
            file, args, expected, _ = check
            rows.append({'command': [file, *args], 'expected_exit': expected,
                         'actual_exit': None, 'status': 'BUDGET_EXHAUSTED'})
        else:
            rows.append(run_check(root, check, min(timeout, remaining)))
    budget_exhausted = deadline is not None and time.monotonic() >= deadline
    after = manifest(root)
    complete = all(value is not None for value in before.values()) and before == after
    report = {'kind': 'offline-regression', 'python': platform.python_version(),
              'platform': platform.system(), 'sha256': before, 'inputs_complete_unchanged': complete,
              'passed': sum(r['status'] == 'PASS' for r in rows), 'total': len(rows),
              'gate': complete and not budget_exhausted and all(r['status'] == 'PASS' for r in rows),
              'rows': rows}
    if suite_timeout is not None:
        report.update(suite_timeout_seconds=suite_timeout, suite_budget_exhausted=budget_exhausted)
    return report


class Tests(unittest.TestCase):
    def fixture(self, source, expected=0, fields=(), timeout=5):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            if source is not None:
                (root / 'fixture.py').write_text(source, encoding='utf-8')
            return run_check(root, ('fixture.py', (), expected, fields), timeout)['status']

    def test_expected_denial(self):
        self.assertEqual(self.fixture('print(\'{"gate": false}\'); raise SystemExit(1)', 1, (('gate', False),)), 'PASS')

    def test_crash_not_denial(self):
        self.assertEqual(self.fixture('raise RuntimeError()', 1, (('gate', False),)), 'INVALID_REPORT')

    def test_wrong_witness(self):
        self.assertEqual(self.fixture('print(\'{"gate": true}\'); raise SystemExit(1)', 1, (('gate', False),)), 'WITNESS_MISMATCH')
        self.assertFalse(witness({'gate': 0}, 'gate', False))

    def test_ambiguous_json(self):
        for raw in ('{"gate": true, "gate": false}', '{"gate": false, "cost": NaN}',
                    '{"gate": false, "cost": 1e999}'):
            with self.subTest(raw=raw):
                self.assertEqual(self.fixture('print(' + repr(raw) + '); raise SystemExit(1)',
                                              1, (('gate', False),)), 'INVALID_REPORT')

    def test_nested_witness(self):
        fields = (('events', [{'seq': 1, 'decision': 'DENY'}]),)
        for seq, want in ((1, 'PASS'), (True, 'WITNESS_MISMATCH'), (1.0, 'WITNESS_MISMATCH')):
            raw = json.dumps({'events': [{'seq': seq, 'decision': 'DENY'}]})
            with self.subTest(seq=seq):
                self.assertEqual(self.fixture('print(' + repr(raw) + ')', fields=fields), want)

    def test_observer_contract(self):
        checks = [c for c in CHECKS if c[0] == 'observed_trace.py' and c[1] != ('--self-test',)]
        self.assertEqual(len(checks), 5)
        self.assertEqual(sum(c[2] == 1 for c in checks), 3)
        self.assertEqual(len(CHECKS), 44)
        self.assertIn('review_capstone.py', INPUTS)
        self.assertIn('observed_trace.py', INPUTS)

    def test_observed_capstone_contract(self):
        checks = [c for c in CHECKS if c[0] == 'observe_capstone.py']
        self.assertEqual(len(checks), 5)
        self.assertEqual(sum(c[2] == 1 for c in checks), 3)
        self.assertIn('observe_capstone.py', INPUTS)
        for mode in ('baseline', 'guarded', 'unchecked'):
            self.assertEqual(dict(observed_fields(mode))['rows'], ArrayLength(20))
        fields = dict(observed_fields('guarded'))
        self.assertEqual(fields['rows.5.events'][-1]['result'], 404)
        self.assertEqual(fields['rows.15.events'][-1]['result'], 403)
        self.assertEqual(fields['rows.17.events'][-1]['result'], 'TRANSPORT')
        self.assertEqual(sum(len(v) for k, v in fields.items() if k.endswith('.events')), 31)

    def test_streaming_contract(self):
        checks = [c for c in CHECKS if c[0] in ('streaming.py', 'streaming_application.py')]
        self.assertEqual(len(checks), 5)
        self.assertEqual(sum(c[1] == ('--self-test',) for c in checks), 2)
        self.assertTrue(all(c[3] for c in checks if c[1] != ('--self-test',)))
        fields = dict(next(c[3] for c in checks if c[0] == 'streaming_application.py' and not c[1]))
        self.assertEqual(fields['proposal'], {'status': 'MISMATCH', 'evidence': ['record:100']})
        self.assertEqual(fields['reserved_units'], 4)
        self.assertIn(('retry_policy.py', ('-v',), 0, ()), CHECKS)
        for file in ('streaming.py', 'streaming_application.py', 'retry_policy.py'):
            self.assertIn(file, INPUTS)
        # Both CLI branches exit zero: a successful rejection is not an accepted stream.
        rejection = next(c for c in checks if c[1] == ('--scenario', 'no-done'))
        self.assertEqual(self.fixture('print(\'{"stream":"COMPLETE","reason":"NO_DONE"}\')',
                                      fields=rejection[3]), 'WITNESS_MISMATCH')

    def test_indexed_witness(self):
        fields = (('rows.0.events', [{'result': 403}]),)
        for result, status in ((403, 'PASS'), (200, 'WITNESS_MISMATCH'), ('403', 'WITNESS_MISMATCH')):
            raw = json.dumps({'rows': [{'events': [{'result': result}]}]})
            with self.subTest(result=result):
                self.assertEqual(self.fixture('print(' + repr(raw) + ')', fields=fields), status)
        self.assertFalse(witness({'rows': []}, 'rows.0.events', []))
        self.assertFalse(witness({'rows': [1]}, 'rows.-1', 1))

    def test_array_length_witness(self):
        fields = (('total', 2), ('rows', ArrayLength(2)),
                  ('rows.0.case', 'A'), ('rows.1.case', 'B'))
        rows = [{'case': 'A'}, {'case': 'B'}]
        for actual, want in ((rows, 'PASS'),
                             (rows + [{'case': 'C'}], 'WITNESS_MISMATCH'),
                             (rows[:1], 'WITNESS_MISMATCH'),
                             ({'0': rows[0], '1': rows[1]}, 'WITNESS_MISMATCH')):
            raw = json.dumps({'total': 2, 'rows': actual})
            with self.subTest(actual=actual):
                self.assertEqual(self.fixture('print(' + repr(raw) + ')', fields=fields), want)

    def test_missing(self):
        self.assertEqual(self.fixture(None), 'MISSING')

    def test_timeout_budget(self):
        self.assertEqual(parse_args([]).timeout, 60)
        self.assertEqual(parse_args(['--timeout', '5']).timeout, 5)
        self.assertIsNone(parse_args([]).suite_timeout)
        self.assertEqual(parse_args(['--suite-timeout', '30']).suite_timeout, 30)
        with self.assertRaises(SystemExit) as cm:
            parse_args(['--suite-timeout', '0'])
        self.assertEqual(cm.exception.code, 2)

    def test_suite_budget(self):
        checks = [('fixture.py', (str(i),), 0, ()) for i in range(3)]
        runner = Mock(side_effect=[{'status': 'PASS'}, {'status': 'TIMEOUT'}])
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'fixture.py').touch()
            with patch.dict(globals(), {'CHECKS': checks, 'INPUTS': ('fixture.py',), 'run_check': runner}), \
                    patch('time.monotonic', side_effect=[100, 100, 101, 104, 104]):
                report = suite(root, 2.5, 3)
        self.assertEqual([c.args[2] for c in runner.call_args_list], [2.5, 2])
        self.assertEqual([r['status'] for r in report['rows']], ['PASS', 'TIMEOUT', 'BUDGET_EXHAUSTED'])
        self.assertEqual(report['rows'][2], {'command': ['fixture.py', '2'], 'expected_exit': 0,
                                            'actual_exit': None, 'status': 'BUDGET_EXHAUSTED'})
        self.assertEqual((report['passed'], report['total'], report['gate']), (1, 3, False))
        self.assertTrue(report['suite_budget_exhausted'])
        self.assertTrue(report['inputs_complete_unchanged'])

    def test_suite_budget_complete_or_late(self):
        checks = [('fixture.py', (), 0, ())]
        for budget, clock, expected in ((None, [], True), (5, [100, 100, 101], True),
                                         (5, [100, 100, 105], False)):
            with self.subTest(budget=budget, clock=clock), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                (root / 'fixture.py').touch()
                runner = Mock(return_value={'status': 'PASS'})
                with patch.dict(globals(), {'CHECKS': checks, 'INPUTS': ('fixture.py',), 'run_check': runner}), \
                        patch('time.monotonic', side_effect=clock):
                    report = suite(root, 60, budget)
                self.assertEqual((report['passed'], report['total'], report['gate']), (1, 1, expected))
                self.assertEqual(runner.call_args.args[2], 60 if budget is None else 5)
                if budget is None:
                    self.assertNotIn('suite_timeout_seconds', report)
                    self.assertNotIn('suite_budget_exhausted', report)
                else:
                    self.assertEqual(report['suite_timeout_seconds'], budget)
                    self.assertEqual(report['suite_budget_exhausted'], not expected)

    def test_timeout(self):
        self.assertEqual(self.fixture('import time; time.sleep(10)', timeout=0.2), 'TIMEOUT')

    def test_exit(self):
        self.assertEqual(self.fixture('raise SystemExit(2)'), 'EXIT_MISMATCH')

    def test_manifest(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.assertIsNone(manifest(root)['lab.py'])
            (root / 'lab.py').write_bytes(b'first')
            first = manifest(root)['lab.py']
            (root / 'lab.py').write_bytes(b'second')
            self.assertNotEqual(first, manifest(root)['lab.py'])


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--timeout', type=int, default=60,
                        help='seconds per child process (default: %(default)s)')
    parser.add_argument('--suite-timeout', type=int,
                        help='optional shared seconds budget for checks (excludes manifest I/O)')
    args = parser.parse_args(argv)
    if args.timeout <= 0:
        parser.error('--timeout must be positive')
    if args.suite_timeout is not None and args.suite_timeout <= 0:
        parser.error('--suite-timeout must be positive')
    return args


if __name__ == '__main__':
    args = parse_args()
    if args.self_test:
        unittest.main(argv=[__file__], verbosity=2)
    else:
        report = suite(ROOT, args.timeout, args.suite_timeout)
        print(json.dumps(report, indent=2))
        raise SystemExit(0 if report['gate'] else 1)
