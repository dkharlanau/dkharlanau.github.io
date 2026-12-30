"""Execute the lesson's printed diagnostic, not a trained classifier."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import re

import pytest

ARTICLE = Path(__file__).resolve().parents[1] / "labs/ai-ready/video-lessons/decision-models-before-llms.md"


def exercises():
    blocks = re.findall(r"~~~python\n(.*?)\n~~~", ARTICLE.read_text(), re.S)
    assert len(blocks) == 3
    result = []
    for block in blocks:
        namespace = {}
        exec(compile(block, str(ARTICLE), "exec"), namespace)
        result.append(namespace)
    return result


def test_all_three_printed_exercises():
    exercises()


def test_group_frequencies_and_weighted_pool_against_independent_counts():
    ns = exercises()[0]
    check = ns["one_score"]
    count = 0
    for n_a, n_b in product(range(1, 7), repeat=2):
        for a, b in product(range(n_a + 1), range(n_b + 1)):
            observations = ([("warehouse", 80, i < a) for i in range(n_a)]
                            + [("portal", 80, j < b) for j in range(n_b)])
            pool, groups = check(observations, 80)
            assert pool == (a + b, n_a + n_b, Fraction(a + b, n_a + n_b))
            assert groups == {
                "warehouse": (a, n_a, Fraction(a, n_a)),
                "portal": (b, n_b, Fraction(b, n_b)),
            }
            # A different score has no effect on the 80% diagnostic.
            assert check(observations + [("portal", 81, False)], 80) == (pool, groups)
            count += 1
    assert count == 729


@pytest.mark.parametrize("bad", [
    ("", 80, True), (" ", 80, True), (None, 80, True),
    ("warehouse", -1, True), ("warehouse", 101, True),
    ("warehouse", True, True), ("warehouse", 80, None),
    ("warehouse", 80, 1), ("warehouse", 80, "yes"),
])
def test_invalid_or_unreviewed_records_cannot_enter_denominator(bad):
    with pytest.raises(ValueError):
        exercises()[0]["one_score"]([bad], 80)


@pytest.mark.parametrize("bad", [-1, 101, 0.8, False, None])
def test_invalid_requested_probability(bad):
    with pytest.raises(ValueError):
        exercises()[0]["one_score"]([], bad)


def test_empty_actual_score_distinct_from_zero_correct():
    check = exercises()[0]["one_score"]
    assert check([], 80) == (None, {})
    assert check([("portal", 80, False)], 80)[0] == (0, 1, Fraction(0))


def test_same_aggregate_masks_group_difference():
    check = exercises()[0]["one_score"]
    a = [("warehouse", 80, i < 45) for i in range(50)]
    b = [("portal", 80, i < 35) for i in range(50)]
    pool, groups = check(a + b, 80)
    same_pool, uniform_groups = check(
        [("warehouse", 80, i < 40) for i in range(50)]
        + [("portal", 80, i < 40) for i in range(50)], 80)
    assert pool == same_pool
    assert groups != uniform_groups
    assert check(a * 3 + b, 80)[0][2] == Fraction(17, 20)
    assert check(a + b * 3, 80)[0][2] == Fraction(3, 4)
