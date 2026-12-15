"""Synthetic discrete production order: compare physical and posted records."""
from collections import Counter
import unittest

BOM = {'housing': 1, 'long_clip': 3}
TARGET = 3
# An inspection attempt is not a unique unit. A repaired unit can pass later.
TRACE = [('B1', 'pass'), ('B2', 'rework'), ('B3', 'scrap'), ('B2', 'pass')]
# Independent signed workshop evidence, including an extra clip used in repair.
USED = {'housing': 3, 'long_clip': 10}
ISSUE_DOCS = [('GI1', 'housing', 3), ('GI2', 'long_clip', 9)]
RECEIPTS = {'B1'}  # one finished box received into inventory in this toy model


def reconcile(trace, used, issue_docs, receipts):
    state = {}
    allowed = {None: {'pass', 'rework', 'scrap'}, 'rework': {'pass', 'rework', 'scrap'}}
    for unit, result in trace:
        if result not in allowed.get(state.get(unit), set()):
            raise ValueError(f'Invalid inspection transition: {unit}')
        state[unit] = result
    good = {unit for unit, result in state.items() if result == 'pass'}
    if not receipts <= good:
        raise ValueError('Receipt without final pass in this model')
    posted = Counter()
    seen = set()
    for doc, component, quantity in issue_docs:
        if doc in seen or component not in BOM or type(quantity) is not int or quantity == 0:
            raise ValueError('Invalid or duplicate material document line')
        seen.add(doc)
        posted[component] += quantity
    if set(used) != set(BOM) or any(type(v) is not int or v < 0 for v in used.values()):
        raise ValueError('Invalid consumption evidence')
    plan = {part: qty * TARGET for part, qty in BOM.items()}
    return {
        'attempts': len(trace), 'units': len(state), 'yield': len(good),
        'scrap': sum(v == 'scrap' for v in state.values()),
        'rework_open': sum(v == 'rework' for v in state.values()),
        'yield_gap': max(0, TARGET - len(good)),
        'plan': plan, 'posted': dict(posted),
        'physical_vs_plan': {p: used[p] - plan[p] for p in BOM},
        'physical_vs_posted': {p: used[p] - posted[p] for p in BOM},
        'pending_receipt': sorted(good - receipts),
    }


class OrderTests(unittest.TestCase):
    def test_baseline(self):
        r = reconcile(TRACE, USED, ISSUE_DOCS, RECEIPTS)
        self.assertEqual((r['attempts'], r['units'], r['yield'], r['scrap'], r['rework_open']), (4, 3, 2, 1, 0))
        self.assertEqual(r['yield_gap'], 1)
        self.assertEqual(r['physical_vs_posted'], {'housing': 0, 'long_clip': 1})
        self.assertEqual(r['physical_vs_plan'], {'housing': 0, 'long_clip': 1})
        self.assertEqual(r['pending_receipt'], ['B2'])

    def test_post_issue_does_not_change_yield(self):
        r = reconcile(TRACE, USED, ISSUE_DOCS + [('GI3', 'long_clip', 1)], RECEIPTS)
        self.assertEqual(r['physical_vs_posted']['long_clip'], 0)
        self.assertEqual(r['yield_gap'], 1)
        self.assertEqual(r['physical_vs_plan']['long_clip'], 1)

    def test_reversal(self):
        r = reconcile(TRACE, USED, ISSUE_DOCS + [('REV1', 'long_clip', -3)], RECEIPTS)
        self.assertEqual(r['physical_vs_posted']['long_clip'], 4)

    def test_open_rework(self):
        r = reconcile(TRACE[:-1], USED, ISSUE_DOCS, RECEIPTS)
        self.assertEqual((r['yield'], r['rework_open'], r['yield_gap']), (1, 1, 2))

    def test_receipt_without_pass(self):
        with self.assertRaises(ValueError):
            reconcile(TRACE, USED, ISSUE_DOCS, {'B3'})

    def test_duplicate_document(self):
        with self.assertRaises(ValueError):
            reconcile(TRACE, USED, ISSUE_DOCS + [ISSUE_DOCS[0]], RECEIPTS)

    def test_terminal_state(self):
        with self.assertRaises(ValueError):
            reconcile(TRACE + [('B3', 'pass')], USED, ISSUE_DOCS, RECEIPTS)


if __name__ == '__main__':
    for key, value in reconcile(TRACE, USED, ISSUE_DOCS, RECEIPTS).items():
        print(f'{key}: {value}')
    unittest.main(verbosity=2)
