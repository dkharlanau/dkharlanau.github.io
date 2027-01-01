"""Exercise the local normalized response boundary, not the MCP wire protocol."""
import itertools
import re
from pathlib import Path

import pytest

ARTICLE = Path(__file__).resolve().parents[1] / "labs/ai-ready/video-lessons/work-oriented-mcp-and-code-mode.md"


def example():
    section = ARTICLE.read_text().split("### Verify the tool result before asking the model to explain it", 1)[1]
    return re.search(r"~~~python\n(.*?)\n~~~", section, re.S).group(1)


def load():
    ns = {}
    exec(compile(example(), "result_boundary.py", "exec"), ns)
    return ns


def test_public_fixture(capsys):
    load()
    assert "Eighteen result-boundary checks passed" in capsys.readouterr().out


def test_business_status_and_observations():
    ns = load()
    interpret, reply = ns["interpret"], ns["Reply"]
    for delivery, change, value, wh_change, status in itertools.product(
        ("D204", "D205"), ("C8", "C7"), (24, 42, None),
        ("C8", "C7", None), ("confirmed", "different", "value_only", "unverified"),
    ):
        d = dict(delivery=delivery, change=change, source_number=24,
                 warehouse_number=value, warehouse_change=wh_change, status=status)
        actual = interpret("D204", "C8", reply("complete", False, d))
        if delivery != "D204" or change != "C8":
            expected = "wrong_request"
        elif status == "unverified":
            expected = "destination_unverified" if value is None and wh_change is None else "invalid_result"
        elif value is None:
            expected = "invalid_result"
        else:
            correct = "different" if value != 24 else ("confirmed" if wh_change == "C8" else "value_only")
            expected = correct if status == correct else "inconsistent_result"
        assert actual == expected, (d, actual, expected)


@pytest.mark.parametrize("before,after", [
    ('if reply.is_error:', 'if False:'),
    ('if (d.get("delivery"), d.get("change")) != (delivery, change):', 'if False:'),
    ('return status if status == expected else "inconsistent_result"', 'return status'),
    ('if reply.outcome != "complete":', 'if False:'),
    ('if type(source) is not int:', 'if not isinstance(source, int):'),
    ('if wh_change is not None and (not isinstance(wh_change, str) or not wh_change):',
     'if False:'),
])
def test_mutant_is_rejected(before, after):
    src = example()
    assert src.count(before) == 1
    with pytest.raises(AssertionError):
        exec(compile(src.replace(before, after), "result_boundary_mutant.py", "exec"), {})
