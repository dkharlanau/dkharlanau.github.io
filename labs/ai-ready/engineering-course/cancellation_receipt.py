"""Offline Responses API-shaped snapshots; no API calls or credentials."""
import unittest

ACTIVE = ('queued', 'in_progress')
FINAL = ('completed', 'cancelled', 'failed', 'incomplete')


def reconcile(response_id, previous, snapshot):
    """Return (status, usage tuple or None) for one trusted background response."""
    if snapshot.get('id') != response_id or snapshot.get('background') is not True:
        raise ValueError('IDENTITY')
    status = snapshot.get('status')
    if status not in ACTIVE + FINAL:
        raise ValueError('STATUS')
    usage = snapshot.get('usage')
    counts = None
    if usage is not None and status in FINAL:
        if not isinstance(usage, dict):
            raise ValueError('USAGE')
        counts = tuple(usage.get(k) for k in ('input_tokens', 'output_tokens', 'total_tokens'))
        if any(type(n) is not int or n < 0 for n in counts) or counts[0] + counts[1] != counts[2]:
            raise ValueError('USAGE')
    old_status, old_counts = previous
    if old_status in FINAL:
        if status in ACTIVE:  # delayed poll: do not reopen a terminal request
            return previous
        if status != old_status or (old_counts is not None and counts is not None and old_counts != counts):
            raise ValueError('CONFLICT')
        return status, old_counts if old_counts is not None else counts
    if old_status == 'in_progress' and status == 'queued':
        return previous
    return status, counts


def fixture(status, usage=None, **changes):
    return {'id': 'resp_fixture', 'background': True, 'status': status,
            'usage': usage, **changes}


class Tests(unittest.TestCase):
    def test_cancelled_unknown_usage(self):
        state = reconcile('resp_fixture', ('in_progress', None), fixture('cancelled'))
        self.assertEqual(state, ('cancelled', None))
        self.assertEqual(reconcile('resp_fixture', state, fixture('in_progress')), state)

    def test_completion_wins_race_and_replay_is_not_additive(self):
        usage = dict(input_tokens=30, output_tokens=4, total_tokens=34)
        state = reconcile('resp_fixture', ('in_progress', None), fixture('completed', usage))
        self.assertEqual(state, ('completed', (30, 4, 34)))
        self.assertEqual(reconcile('resp_fixture', state, fixture('completed', usage)), state)
        self.assertEqual(reconcile('resp_fixture', state, fixture('completed')), state)
        with self.assertRaisesRegex(ValueError, 'CONFLICT'):
            reconcile('resp_fixture', state, fixture('cancelled'))

    def test_reject_invalid_receipts(self):
        for snapshot, reason in ((fixture('cancelled', id='resp_other'), 'IDENTITY'),
                                 (fixture('cancelled', background=False), 'IDENTITY'),
                                 (fixture('unknown'), 'STATUS'),
                                 (fixture('completed', dict(input_tokens=True, output_tokens=0, total_tokens=1)), 'USAGE'),
                                 (fixture('completed', dict(input_tokens=30, output_tokens=4, total_tokens=3)), 'USAGE')):
            with self.subTest(snapshot=snapshot), self.assertRaisesRegex(ValueError, reason):
                reconcile('resp_fixture', ('in_progress', None), snapshot)

    def test_later_receipt_and_conflict(self):
        usage = dict(input_tokens=30, output_tokens=4, total_tokens=34)
        state = reconcile('resp_fixture', ('cancelled', None), fixture('cancelled', usage))
        self.assertEqual(state, ('cancelled', (30, 4, 34)))
        with self.assertRaisesRegex(ValueError, 'CONFLICT'):
            reconcile('resp_fixture', state, fixture('cancelled', dict(input_tokens=30, output_tokens=5, total_tokens=35)))


if __name__ == '__main__':
    unittest.main()
