"""Run the offline course checks. Python 3.10+, standard library only."""
import argparse
import hashlib
import json
import platform
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LABS = ('lab', 'inference', 'application', 'evaluation', 'retrieval', 'mcp_wire',
        'agent_loop', 'harness', 'recovery', 'security_lab', 'serving', 'operations',
        'enterprise', 'capstone')
INPUTS = tuple(name + '.py' for name in LABS) + ('eval_cases.json', 'check_course.py')

# Each gate has a predicted exit code AND a semantic witness. A crash is not a denial.
CHECKS = [(name + '.py', ('--self-test',), 0, ()) for name in LABS] + [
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
]


def witness(payload, dotted, expected):
    for part in dotted.split('.'):
        if not isinstance(payload, dict) or part not in payload:
            return False
        payload = payload[part]
    return type(payload) is type(expected) and payload == expected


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
            payload = json.loads(proc.stdout)
        except (ValueError, UnicodeError):
            return {**row, 'status': 'INVALID_REPORT'}
        if not all(witness(payload, key, value) for key, value in fields):
            return {**row, 'status': 'WITNESS_MISMATCH'}
    return {**row, 'status': 'PASS'}


def manifest(root):
    return {name: hashlib.sha256((root / name).read_bytes()).hexdigest()
            if (root / name).is_file() else None for name in INPUTS}


def suite(root, timeout):
    before = manifest(root)
    rows = [run_check(root, check, timeout) for check in CHECKS]
    after = manifest(root)
    complete = all(value is not None for value in before.values()) and before == after
    return {'kind': 'offline-regression', 'python': platform.python_version(),
            'platform': platform.system(), 'sha256': before, 'inputs_complete_unchanged': complete,
            'passed': sum(r['status'] == 'PASS' for r in rows), 'total': len(rows),
            'gate': complete and all(r['status'] == 'PASS' for r in rows), 'rows': rows}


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

    def test_missing(self):
        self.assertEqual(self.fixture(None), 'MISSING')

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


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--timeout', type=int, default=30, help='seconds per child process')
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error('--timeout must be positive')
    if args.self_test:
        unittest.main(argv=[__file__], verbosity=2)
    else:
        report = suite(ROOT, args.timeout)
        print(json.dumps(report, indent=2))
        raise SystemExit(0 if report['gate'] else 1)
