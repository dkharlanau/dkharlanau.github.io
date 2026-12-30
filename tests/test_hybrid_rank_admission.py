"""Run the published rank-fusion exercise on deterministic prepared candidates."""
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path
import re

import pytest

ARTICLE = Path(__file__).resolve().parents[1] / "labs/ai-ready/video-lessons/retrieval-before-model-upgrade.md"


def load():
    part = ARTICLE.read_text().split("### Rank only evidence that can answer the question", 1)[1]
    block = re.search(r"~~~python\n(.*?)\n~~~", part, re.S).group(1)
    ns = {}
    exec(compile(block, str(ARTICLE), "exec"), ns)
    return ns


def test_published_assertions():
    load()


def test_fusion_against_independent_rank_oracle():
    fuse = load()["fuse"]
    names = ("notice", "address", "old")
    orders = [()] + [(p,) for p in names] + list(permutations(names, 2)) + list(permutations(names))
    count = 0
    for left, right in product(orders, repeat=2):
        candidates = set(left) | set(right)
        expected = sorted(candidates, key=lambda p: (
            -sum((Fraction(1, 61 + group.index(p)) for group in (left, right) if p in group),
                 Fraction(0)), p))
        assert fuse([left, right]) == expected
        assert fuse([right, left]) == expected
        count += 1
    assert count == 256


def test_final_admission_preserves_order_and_required_membership():
    admit = load()["admit"]
    names = ("notice", "address", "old")
    count = 0
    for ranked, flags, limit in product(permutations(names), product((False, True), repeat=3), range(5)):
        allowed = {p for p, flag in zip(names, flags) if flag}
        result = admit(ranked, allowed, limit)
        expected = [p for p in ranked if p in allowed]
        assert result == expected[:limit]
        assert len(result) == min(limit, len(allowed))
        count += 1
    assert count == 240


@pytest.mark.parametrize("bad", [-1, True, 1.0, None, "1"])
def test_invalid_final_limit(bad):
    with pytest.raises(ValueError):
        load()["admit"](["notice"], {"notice"}, bad)


def test_duplicate_within_one_retriever_rejected():
    with pytest.raises(ValueError):
        load()["fuse"]([["notice", "notice"], ["address"]])


def test_bounded_pool_cannot_make_missing_evidence_complete():
    ns = load()
    required = ns["required"]
    ranked = ns["fuse"]([ns["keyword"], ns["semantic"]])
    selected = ns["admit"](ranked, required, 2)
    assert set(selected) == required
    assert set(ns["admit"](ranked[:2], required, 2)) != required
    assert set(ns["admit"](ns["fuse"]([ns["keyword"]]), required, 2)) != required
