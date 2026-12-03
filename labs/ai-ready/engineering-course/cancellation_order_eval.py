"""Independent, finite replay matrix for the teaching receipt reducer."""
import json
from itertools import permutations

from cancellation_receipt import reconcile

ID = 'resp_fixture'
TERMINALS = ('completed', 'cancelled', 'failed', 'incomplete')
COUNTS = (30, 4, 34)


def snapshot(status, counts=None, response_id=ID):
    usage = None if counts is None else dict(zip(
        ('input_tokens', 'output_tokens', 'total_tokens'), counts))
    return {'id': response_id, 'background': True, 'status': status, 'usage': usage}


def evaluate(reducer=reconcile):
    failures = []
    orders = prefixes = rejections = 0
    for terminal in TERMINALS:
        events = {'queued': snapshot('queued'), 'active': snapshot('in_progress'),
                  'unknown': snapshot(terminal), 'known': snapshot(terminal, COUNTS)}
        for order in permutations(events):
            orders += 1
            seen = set()
            state = ('queued', None)
            for step, key in enumerate(order + ('known', 'unknown'), 1):
                prefixes += 1
                seen.add(key)
                # Reference from observed facts, not the candidate's prior state.
                expected_status = (terminal if seen & {'known', 'unknown'} else
                                   'in_progress' if 'active' in seen else 'queued')
                expected = (expected_status, COUNTS if 'known' in seen else None)
                try:
                    state = reducer(ID, state, events[key])
                except ValueError as exc:
                    failures.append([terminal, list(order), step, 'UNEXPECTED_REJECTION', str(exc)])
                    break
                if state != expected:
                    failures.append([terminal, list(order), step, 'STATE', expected, state])
                    # Keep following the actual candidate state to expose later failures.
        old = (terminal, COUNTS)
        invalid = [(snapshot(other), 'CONFLICT') for other in TERMINALS if other != terminal]
        invalid += [(snapshot(terminal, (30, 5, 35)), 'CONFLICT'),
                    (snapshot(terminal, COUNTS, response_id='resp_other'), 'IDENTITY')]
        for event, reason in invalid:
            rejections += 1
            try:
                reducer(ID, old, event)
            except ValueError as exc:
                if str(exc) == reason:
                    continue
            failures.append([terminal, event, 'EXPECTED_REJECTION', reason])
    return {'kind': 'synthetic-receipt-order-eval', 'orders': orders,
            'prefix_checks': prefixes, 'rejection_checks': rejections,
            'failures': failures, 'gate': not failures and orders == 96
            and prefixes == 576 and rejections == 20}


if __name__ == '__main__':
    report = evaluate()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report['gate'] else 1)
