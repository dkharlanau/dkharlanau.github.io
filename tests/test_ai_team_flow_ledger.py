"""Test local accounting of approved transitions, not real adoption performance."""
import itertools
import re
from pathlib import Path

import pytest

ARTICLE = Path(__file__).resolve().parents[1] / "labs/ai-ready/video-lessons/scaling-ai-beyond-the-power-user.md"


def example():
    section = ARTICLE.read_text().split("### Reconcile the flow before trusting the dashboard", 1)[1]
    return re.search(r"~~~python\n(.*?)\n~~~", section, re.S).group(1)


def load(src=None):
    ns = {}
    exec(compile(src or example(), "flow_ledger.py", "exec"), ns)
    return ns


def test_article_fixture(capsys):
    load()
    assert "Nine flow-ledger checks passed." in capsys.readouterr().out


def test_case_lifecycles_and_duplicate_delivery():
    ns = load()
    event, reconcile = ns["Event"], ns["reconcile"]
    # Independent alternating sequences; two distinct open-case lifecycles.
    for a, b, cutoff in itertools.product(range(5), range(5), range(9)):
        stream = []
        for case, count in (("A", a), ("B", b)):
            for i in range(count):
                stream.append((i * 2 + (case == "B"), case, i))
        events = [
            event(f"{case}{i}", minute, case,
                  "accepted" if i % 2 == 0 else "reopened", i % 2 == 0)
            for minute, case, i in sorted(stream)
        ]
        expected_counts = {
            case: sum(1 for minute, c, i in stream if c == case and minute <= cutoff)
            for case in ("A", "B")
        }
        end_accepted = {case for case, count in expected_counts.items() if count % 2}
        completions = sum((count + 1) // 2 for count in expected_counts.values())
        reopenings = sum(count // 2 for count in expected_counts.values())
        expected = ({"A", "B"} - end_accepted, end_accepted, (0, completions, reopenings))
        assert reconcile({"A", "B"}, set(), events, cutoff) == expected
        assert reconcile({"A", "B"}, set(), [x for e in events for x in (e, e)], cutoff) == expected


def test_invalid_initial_state_and_out_of_order():
    ns = load()
    event, reconcile = ns["Event"], ns["reconcile"]
    with pytest.raises(ValueError):
        reconcile({"A"}, {"A"}, [], 10)
    with pytest.raises(ValueError):
        reconcile({"A"}, set(), [event("1", 4, "A", "accepted", True),
                                  event("2", 3, "A", "reopened")], 10)


@pytest.mark.parametrize("before,after", [
    ('if e.event_id in seen:', 'if False:'),
    ('and e.evidence_ok):', '):'),
    ('if e.minute > cutoff:', 'if False:'),
    ('reopenings += 1', 'reopenings += 0'),
])
def test_mutant_is_rejected(before, after):
    src = example()
    assert src.count(before) == 1
    with pytest.raises((AssertionError, ValueError)):
        load(src.replace(before, after))
