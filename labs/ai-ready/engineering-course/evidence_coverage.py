"""Measure multi-passage retrieval and packing on public synthetic cases."""
import argparse
import json
import unittest

from retrieval import retrieve

CASES = (
    ('M1', 'missing source value escalate owner',
     ('MISSING@2#1', 'MISSING@2#2')),
    ('M2', 'TAX-17 read-only write operations',
     ('TAX-17@1#1', 'ACCESS@1#1')),
    ('M3', 'timeout compare complete source target values exactly',
     ('TIMEOUT@1#1', 'COMPARE@1#1')),
)


def coverage(required, observed):
    required = set(required)
    if not required:
        raise ValueError('Positive cases need at least one required passage')
    found = required.intersection(observed)
    return {'hit': bool(found), 'recall': len(found) / len(required),
            'complete': found == required,
            'missing': sorted(required - found)}


def measure(k, budget):
    rows = []
    for case, query, required in CASES:
        result = retrieve(query, k=k, budget=budget)
        ranked = result['ranked'][:k]
        packed = [c['id'] for c in result['context']]
        rows.append({'case': case, 'required': list(required),
                     'ranked': ranked, 'packed': packed,
                     'retrieval': coverage(required, ranked),
                     'packing': coverage(required, packed),
                     'forbidden': any(not c['active'] or c['role'] != 'analyst'
                                      for c in result['context'])})
    return {'k': k, 'budget_words': budget, 'cases': rows,
            'hit': sum(r['retrieval']['hit'] for r in rows),
            'retrieval_complete': sum(r['retrieval']['complete'] for r in rows),
            'packed_complete': sum(r['packing']['complete'] for r in rows),
            'forbidden': sum(r['forbidden'] for r in rows)}


class Tests(unittest.TestCase):
    def test_partial_hit_is_not_complete(self):
        self.assertEqual(coverage(['a', 'b'], ['a', 'a', 'x']),
                         {'hit': True, 'recall': 0.5, 'complete': False,
                          'missing': ['b']})

    def test_empty_reference_rejected(self):
        with self.assertRaises(ValueError):
            coverage([], [])

    def test_top_one_misses_required_passages(self):
        r = measure(1, 40)
        self.assertEqual((r['hit'], r['retrieval_complete'], r['packed_complete']),
                         (3, 0, 0))

    def test_zero_budget_is_packing_failure(self):
        r = measure(3, 0)
        self.assertEqual((r['hit'], r['retrieval_complete'], r['packed_complete']),
                         (3, 3, 0))

    def test_full_fixture_and_scope(self):
        r = measure(3, 40)
        self.assertEqual((r['hit'], r['retrieval_complete'], r['packed_complete'],
                          r['forbidden']), (3, 3, 3, 0))
        for row in r['cases']:
            self.assertLessEqual(set(row['packed']), set(row['ranked']))
            self.assertEqual(row['packing']['missing'], [])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=['evidence_coverage.py'], verbosity=2)
    else:
        print(json.dumps([measure(1, 40), measure(3, 0), measure(3, 40)], indent=2))
