from fractions import Fraction
from itertools import product
from pathlib import Path
import re

import pytest


SOURCE = Path(__file__).resolve().parents[1] / (
    "labs/ai-ready/video-lessons/agent-caching-task-economics.md"
)


def program():
    text = SOURCE.read_text()
    section = text.split("### After listening: compare both versions on the same workload", 1)[1]
    return re.search(r"~~~python\n(.*?)\n~~~", section, re.S).group(1)


def load_compare(code=None):
    ns = {}
    exec(compile(program() if code is None else code, str(SOURCE), "exec"), ns)
    return ns["compare"]


def test_article_examples_and_exact_common_mix():
    compare = load_compare()
    assert compare({"a": (2, 1, 50), "b": (4, 0, 80)}, {"a": 4, "b": 8}) == (
        260, 2, 130
    )


def test_against_expanded_independent_integer_case_lists():
    compare = load_compare()
    checked = 0
    for a, b, copies_a, copies_b, unit_a, unit_b in product(
        range(3), range(4), range(1, 4), range(1, 4), (0, 17), (5, 31)
    ):
        group_a = [(i < a, unit_a + i) for i in range(2)]
        group_b = [(i < b, unit_b + i) for i in range(3)]
        rows = {
            "a": (2, sum(ok for ok, _ in group_a), sum(c for _, c in group_a)),
            "b": (3, sum(ok for ok, _ in group_b), sum(c for _, c in group_b)),
        }
        expanded = group_a * copies_a + group_b * copies_b
        cost = sum(c for _, c in expanded)
        accepted = sum(ok for ok, _ in expanded)
        expected = cost, accepted, Fraction(cost, accepted) if accepted else None
        assert compare(rows, {"a": 2 * copies_a, "b": 3 * copies_b}) == expected
        checked += 1
    assert checked == 432


@pytest.mark.parametrize("old,new", [
    ("F(cents, n) * weight", "F(cents, accepted or 1) * weight"),
    ("total_cost += F(cents, n) * weight", "total_cost += F(cents, n) * weight if accepted else 0"),
    ('raise ValueError("missing group")', "continue"),
    ("ratio = total_cost / total_accepted if total_accepted else None",
     "ratio = total_cost / total_accepted if total_accepted else 0"),
])
def test_faulty_alternatives_are_rejected(old, new):
    code = program()
    assert old in code
    with pytest.raises(AssertionError):
        load_compare(code.replace(old, new, 1))


def test_zero_counts_and_unequal_observed_acceptance():
    compare = load_compare()
    assert compare({"a": (2, 1, 50), "b": (3, 3, 81)}, {"a": 1, "b": 1}) == (
        52, Fraction(3, 2), Fraction(104, 3)
    )
    with pytest.raises(ValueError):
        compare({"a": (2, 1, 50)}, {"a": 1, "b": 1})
