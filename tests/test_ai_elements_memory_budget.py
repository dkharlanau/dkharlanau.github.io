from itertools import product
from pathlib import Path
import re

import pytest


SOURCE = Path(__file__).resolve().parents[1] / "labs/ai-ready/engineering/ai-elements.md"


def program():
    section = SOURCE.read_text().split("### After listening: estimate a local inference memory budget", 1)[1]
    return re.search(r"~~~python\n(.*?)\n~~~", section, re.S).group(1)


def load(code=None):
    ns = {}
    exec(compile(program() if code is None else code, str(SOURCE), "exec"), ns)
    return ns


def test_ideal_bit_packing_against_explicit_bit_stream():
    pack = load()["packed_weight_bytes"]
    checked = 0
    for count, bits in product(range(1, 32), range(1, 17)):
        stream = bytearray(count * bits)
        expected = len([stream[i:i+8] for i in range(0, len(stream), 8)])
        assert pack(count, bits) == expected
        checked += 1
    assert checked == 496


def test_budget_against_independent_byte_slots():
    budget = load()["budget"]
    checked = 0
    for capacity, model, reserve, a, b in product(
        range(1, 9), (1, 3), (0, 2), (0, 1, 4), (0, 2, 5)
    ):
        remaining = list(range(capacity))
        # Independent explicit allocation: track occupied slots, even beyond capacity.
        occupied = [True] * model + [True] * reserve + [True] * a + [True] * b
        expected_total = len(occupied)
        assert budget(capacity, model, reserve, (a, b)) == (
            expected_total, len(remaining)-expected_total, len(occupied)<=len(remaining)
        )
        checked += 1
    assert checked == 288


@pytest.mark.parametrize("old,new", [
    ("(parameters * bits + 7) // 8", "(parameters * bits) // 8"),
    ("resident + reserve + sum(active)", "resident + sum(active)"),
    ("resident + reserve + sum(active)", "resident + reserve + max(active, default=0)"),
    ("total <= capacity", "total < capacity"),
])
def test_known_wrong_alternatives_rejected(old, new):
    code = program()
    assert old in code
    with pytest.raises(AssertionError):
        load(code.replace(old, new, 1))


def test_unknown_and_invalid_representations():
    ns = load()
    for args in [(False, 4), (0, 4), (2, None), (1, 0)]:
        with pytest.raises(ValueError):
            ns["packed_weight_bytes"](*args)
    for args in [(10, 3, 1, (False,)), (10, 3, -1, ()), (10, None, 2, ())]:
        with pytest.raises(ValueError):
            ns["budget"](*args)
