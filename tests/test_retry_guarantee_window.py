"""Verify the exact local practice embedded in the handoff lesson."""
import re
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "labs/ai-ready/video-lessons/safe-multi-agent-handoffs.md"


def program():
    body = PAGE.read_text().split("{: #retry-guarantee-window }", 1)[1]
    return re.search(r"~~~python\n(.*?)\n~~~", body, re.S)[1]


def load(code=None):
    namespace = {"__name__": "__practice__"}
    exec(compile(code or program(), "<retry window exercise>", "exec"), namespace)
    return namespace


def test_embedded_examples(capsys):
    load()
    assert "13 retry-window checks passed" in capsys.readouterr().out


def test_every_preselected_arrival_pair():
    ns = load()
    op = ns["Operation"]("key", "version", 60)
    receiver = ns["Receiver"]
    count = 0
    for first in range(60):
        for repeat in range(first, 121):
            service = receiver(op)
            assert service.arrive(op.key, op.message, first) == "receipt-1"
            expected = "receipt-1" if repeat < 60 else "expired"
            assert service.arrive(op.key, op.message, repeat) == expected
            assert service.sends == 1
            count += 1
    assert count == 5490


@pytest.mark.parametrize("old,new", [
    ("now >= self.operation.deadline", "now > self.operation.deadline"),
    ("now >= self.operation.deadline", "False"),
    ("if (key, message) != (self.operation.key,\n                              self.operation.message):", "if False:"),
    ("if now < accepted + self.retention:", "if True:"),
])
def test_bad_alternatives_fail(old, new):
    original = program()
    assert old in original
    with pytest.raises(AssertionError):
        load(original.replace(old, new, 1))


def test_original_changed_address_example_still_runs(capsys):
    old = PAGE.read_text().split("{: #retry-the-same-action }", 1)[1]
    code = re.search(r"~~~python\n(.*?)\n~~~", old, re.S)[1]
    exec(compile(code, "<existing changed address exercise>", "exec"), {})
    assert "One simulated send, one receipt, two rejected changes." in capsys.readouterr().out
