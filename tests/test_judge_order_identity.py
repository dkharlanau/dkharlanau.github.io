"""Verify the paired-order replay using prepared verdicts, not inference."""
import itertools
import re
from pathlib import Path

import pytest

ARTICLE = Path(__file__).resolve().parents[1] / "labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth.md"


def load():
    section = ARTICLE.read_text().split("### Replay an order-sensitive judge without calling a model", 1)[1]
    code = re.search(r"~~~python\n(.*?)\n~~~", section, re.S).group(1)
    ns = {}
    exec(compile(code, "pair_review.py", "exec"), ns)
    return ns


def test_published_checks(capsys):
    load()
    assert "Eight paired-order checks passed; no model called." in capsys.readouterr().out


def test_all_ordered_verdict_pairs():
    ns = load()
    judge, run = ns["Judgment"], ns["compare_pair"]
    for pair in [("EVENT", "POLL"), ("POLL", "EVENT"), ("X", "Y")]:
        x, y = pair
        for left, right in itertools.product(("first", "second", "tie", "abstain"), repeat=2):
            # Explicit independent decision table for the two arrangements.
            if "abstain" in (left, right):
                expected = ("unresolved", None)
            elif (left, right) == ("tie", "tie"):
                expected = ("tie", None)
            elif (left, right) == ("first", "second"):
                expected = ("consistent_preference", x)
            elif (left, right) == ("second", "first"):
                expected = ("consistent_preference", y)
            else:
                expected = ("conflicting", None)
            results = [judge(pair, left), judge(pair[::-1], right)]
            assert run(pair, results) == run(pair, results[::-1]) == expected


@pytest.mark.parametrize("pair", [(), ("A",), ("A", "A"), ("", "B"), ("A", None), ("A", 2)])
def test_bad_proposal_ids(pair):
    with pytest.raises(ValueError):
        load()["compare_pair"](pair, [])


def test_incomplete_and_conflicting_are_not_winners():
    ns = load()
    run, judge = ns["compare_pair"], ns["Judgment"]
    pair = ("A", "B")
    assert run(pair, []) == ("incomplete", None)
    assert run(pair, [judge(pair[::-1], "second")]) == ("incomplete", None)
    with pytest.raises(ValueError):
        run(pair, [judge(pair, "first"), judge(pair, "second")])
    with pytest.raises(ValueError):
        run(pair, [judge(pair[::-1], "winner")])
    with pytest.raises(ValueError):
        run(pair, [judge(("A", "C"), "first")])
