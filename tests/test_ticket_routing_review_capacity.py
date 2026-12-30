"""Check the article's deterministic replay against an independent minute-clock queue."""
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import product
from pathlib import Path
import re

import pytest

ROOT = Path(__file__).resolve().parents[1]
ARTICLE = ROOT / 'labs/solution-architecture-bytes/ticket-routing/index.md'


def exercise():
    text = ARTICLE.read_text()
    match = re.search(r'(?ms)^~~~python\n(from fractions import Fraction.*?^print\("11 routing-capacity checks passed"\))\n~~~', text)
    assert match, 'missing exact article exercise'
    namespace = {}
    out = StringIO()
    with redirect_stdout(out):
        exec(compile(match.group(1), str(ARTICLE), 'exec'), namespace)
    assert out.getvalue().strip() == '11 routing-capacity checks passed'
    return namespace


def minute_clock(cases, manual_ids, reviewers, duration, deadline):
    """Advance one minute at a time; finish work before admitting new starts."""
    sorted_cases = sorted(cases, key=lambda c: (c[1], c[0]))
    manual_cases = [c for c in sorted_cases if c[0] in manual_ids]
    auto_cases = [c for c in sorted_cases if c[0] not in manual_ids]
    active = []
    started = []
    minute = 0
    while len(started) < len(manual_cases) or active:
        active = [finish for finish in active if finish > minute]
        while (len(started) < len(manual_cases) and len(active) < reviewers
               and manual_cases[len(started)][1] <= minute):
            case_id, arrival, _ = manual_cases[len(started)]
            finish = minute + duration
            active.append(finish)
            started.append((case_id, minute, finish, finish - arrival))
        minute += 1
    wrong = sum(c[2] for c in auto_cases)
    return {'auto': len(auto_cases), 'wrong': wrong,
            'accepted_error': Fraction(wrong, len(auto_cases)) if auto_cases else None,
            'late_reviews': sum(row[3] > deadline for row in started),
            'review_minutes': len(started) * duration, 'trace': tuple(started)}


def test_exact_worked_examples_and_all_policy_subsets():
    ns = exercise()
    replay, cases = ns['replay'], ns['CASES']
    checked = 0
    for flags in product([False, True], repeat=len(cases)):
        manual = {case[0] for case, flag in zip(cases, flags) if flag}
        for reviewers, duration in product((1, 2, 3), (1, 2, 3)):
            assert replay(cases, manual, reviewers, duration) == minute_clock(cases, manual, reviewers, duration, 5)
            checked += 1
    assert checked == 2304


def test_same_minute_arrivals_and_inclusive_deadline():
    replay = exercise()['replay']
    cases = ((2, 0, False), (0, 0, True), (1, 0, False))
    for reviewers in (1, 2):
        assert replay(cases, {0, 1, 2}, reviewers, 5, 5) == minute_clock(cases, {0, 1, 2}, reviewers, 5, 5)
    assert replay(cases, {0, 1, 2}, 1, 5, 5)['late_reviews'] == 2


@pytest.mark.parametrize('cases,manual,reviewers,duration,deadline', [
    (((0, 0, False),), {1}, 1, 3, 5),
    (((0, 0, False), (0, 1, False)), {0}, 1, 3, 5),
    (((0, 0, False),), {0}, 0, 3, 5),
    (((0, 0, False),), {0}, 1, 0, 5),
    (((0, 0, False),), {0}, 1, 3, -1),
])
def test_invalid_fixture_inputs(cases, manual, reviewers, duration, deadline):
    with pytest.raises(ValueError):
        exercise()['replay'](cases, manual, reviewers, duration, deadline)
