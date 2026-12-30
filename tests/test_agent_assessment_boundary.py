"""Prepared evaluation provenance only; no model or production system."""
import itertools
import re
from pathlib import Path

ARTICLE = Path(__file__).resolve().parents[1] / "labs/ai-ready/video-lessons/self-improving-agents-eval-gates.md"


def load():
    section = ARTICLE.read_text().split("### Decide whether the next assessment has independent cases", 1)[1]
    code = re.search(r"~~~python\n(.*?)\n~~~", section, re.S).group(1)
    ns = {}
    exec(compile(code, "assessment_boundary.py", "exec"), ns)
    return ns


def test_published_fixture(capsys):
    load()
    assert "Six assessment-boundary checks passed" in capsys.readouterr().out


def test_all_family_memberships():
    ns = load()
    final, scope = ns["FinalSet"], ns["determine_scope"]
    universe = ("A", "B", "C", "D")
    masks = [frozenset(x for x, bit in zip(universe, bits) if bit)
             for bits in itertools.product((False, True), repeat=4)]
    for reserved, exposed, complete in itertools.product(masks, masks, (False, True)):
        expected = (
            "unknown provenance" if not complete else
            "no final cases" if not reserved else
            "reserve different cases" if any(x in exposed for x in reserved) else
            "eligible to assess"
        )
        assert scope(final("original", reserved), exposed, complete) == expected
        assert scope(final("renamed", reserved), exposed, complete) == expected


def test_aggregate_feedback_consumes_entire_set():
    ns = load()
    final, scope = ns["FinalSet"], ns["determine_scope"]
    old = final("v13", frozenset({"C", "D"}))
    development = frozenset({"A", "B"})
    assert scope(old, development, True) == "eligible to assess"
    used = development | old.families
    assert scope(final("v14", frozenset({"D", "E"})), used, True) == "reserve different cases"
    assert scope(final("v14", frozenset({"E", "F"})), used, True) == "eligible to assess"
    assert scope(final("v14", frozenset({"E", "F"})), used, False) == "unknown provenance"
