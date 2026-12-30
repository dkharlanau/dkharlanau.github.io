"""Check the published prepared approval predicate, not a recording or model."""
from itertools import product
from pathlib import Path
import re

ARTICLE = Path(__file__).resolve().parents[1] / "labs/solution-architecture-bytes/meeting-actions/index.md"


def predicate():
    blocks = re.findall(r"~~~python\n(.*?)\n~~~", ARTICLE.read_text(), re.S)
    assert len(blocks) == 1
    ns = {}
    exec(compile(blocks[0], str(ARTICLE), "exec"), ns)
    return ns["can_accept"]


def test_printed_example():
    predicate()


def test_exact_scope_against_independent_expected_tuple():
    check = predicate()
    current = ("M1", "review", 1)
    proposal = ("M1", "review", "T1", 19, "P1")
    count = 0
    allowed = 0
    for m, a, r, t, s, c, exists in product(
        ("M1", "M2"), ("review", "run"), (1, 2), ("T1", "T2"),
        (19, 12), ("P1", "P2"), (False, True)
    ):
        approval = (m, a, r, t, s, c)
        evidence = {("M1", "T1", 19)} if exists else {("M1", "T2", 19)}
        expected = exists and approval == ("M1", "review", 1, "T1", 19, "P1")
        assert check(current, proposal, approval, evidence) == expected
        count += 1
        allowed += int(expected)
    assert (count, allowed) == (128, 1)


def test_matching_approval_cannot_override_current_identity():
    check = predicate()
    for m, a in product(("M1", "M2"), ("review", "run")):
        proposal = (m, a, "T2", 19, "P2")
        approval = (m, a, 1, "T2", 19, "P2")
        assert check(("M1", "review", 1), proposal, approval, {(m, "T2", 19)}) == (m == "M1" and a == "review")


def test_new_review_approval_is_distinct_from_old_review():
    check = predicate()
    p = ("M1", "review", "T2", 19, "P2")
    e = {("M1", "T1", 19), ("M1", "T2", 19)}
    assert check(("M1", "review", 2), p, ("M1", "review", 2, "T2", 19, "P2"), e)
    assert not check(("M1", "review", 2), p, ("M1", "review", 1, "T1", 19, "P1"), e)
