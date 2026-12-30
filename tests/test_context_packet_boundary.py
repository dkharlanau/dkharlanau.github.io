"""Offline checks for the declared complete-evidence packet policy."""
from itertools import combinations, permutations
from pathlib import Path
import re

SOURCE = Path(__file__).resolve().parents[1] / "labs/ai-ready/engineering/prompt-context.md"


def fixture():
    text = SOURCE.read_text().split("### After listening: fit the evidence, not just the request", 1)[1]
    code = re.search(r"~~~python\n(.*?)\n~~~", text, re.S).group(1)
    scope = {}
    exec(code, scope)
    return scope, code


def independent_expected(window, rows):
    # Hand-checked fixture costs. The oracle avoids reading implementation
    # constants and treats all arrangements of the same subset alike.
    names = {r.name for r in rows if r.revision == "r7"}
    if not {"footer", "acceptance"} <= names:
        return "missing evidence", ()
    if window < 1580:
        return "budget", ()
    optional = ("design-note",) if "design-note" in names and window >= 1760 else ()
    return "ready", ("footer", "acceptance") + optional


def test_written_context_examples():
    scope, _ = fixture()
    assert len(scope["checks"]) == 13


def test_permutation_subset_budget_matrix():
    scope, _ = fixture()
    rows = scope["RECORDS"]
    select = scope["select_packet"]
    count = 0
    for size in range(4):
        for subset in combinations(rows, size):
            for order in permutations(subset):
                for window in (899, 900, 1550, 1579, 1580, 1600, 1759, 1760, 2000):
                    assert select(window, order) == independent_expected(window, order)
                    count += 1
    assert count == 144


def test_four_incorrect_variants_are_rejected():
    _, code = fixture()
    variants = (
        ("if used > room:", "if used >= room:"),
        ("room = window - FIXED - RESPONSE - MARGIN", "room = window - FIXED - MARGIN"),
        ("if r.revision == revision", "if True"),
        ("if not all(n in current for n in REQUIRED):", "if not any(n in current for n in REQUIRED):"),
    )
    for old, new in variants:
        changed = code.replace(old, new, 1)
        assert changed != code
        try:
            exec(changed, {})
        except (AssertionError, KeyError):
            continue
        raise AssertionError(f"Undetected incorrect variant: {new}")
