"""Replay the published coverage contract against independently enumerated obligations."""
import itertools
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def load():
    article = (ROOT / "labs/ai-ready/video-lessons/hybrid-ai-review-for-data-changes.md").read_text()
    practice = article.split("### Check the scope of passing results", 1)[1]
    code = re.search(r"~~~python\n(.*?)\n~~~", practice, re.S).group(1)
    ns = {}
    exec(compile(code, "review_coverage.py", "exec"), ns)
    return ns


def test_published_assertions(capsys):
    load()
    assert "Seven coverage checks passed; no release performed." in capsys.readouterr().out


def test_all_prepared_result_states():
    ns = load()
    gate, result = ns["evidence_gate"], ns["Result"]
    # Independent enumerated obligations rather than the helper under test.
    keys = [("@file", "schema"), ("A", "action_semantics"), ("A", "protected_records"),
            ("B", "action_semantics"), ("B", "protected_records")]
    for states in itertools.product(("pass", "fail", "skipped", "missing", "unknown"), repeat=5):
        reports = [result(*k, state) for k, state in zip(keys, states) if state != "missing"]
        expected = ("FAILED_CHECK" if "fail" in states else
                    "COVERAGE_COMPLETE" if all(s == "pass" for s in states)
                    else "INCOMPLETE_EVIDENCE")
        assert gate(("A", "B"), reports) == expected


def test_obligation_identity_not_result_count():
    ns = load()
    gate, result = ns["evidence_gate"], ns["Result"]
    reports = [result("@file", "schema", "pass"),
               result("A", "action_semantics", "pass"),
               result("A", "protected_records", "pass"),
               result("A", "action_semantics", "pass"),
               result("A", "protected_records", "pass")]
    assert gate(("A", "B"), reports) == "DUPLICATE_RESULT"
    assert gate(("A", "B"), reports[:3] + [
        result("C", "action_semantics", "pass"),
        result("C", "protected_records", "pass"),
    ]) == "UNEXPECTED_SCOPE"


@pytest.mark.parametrize("records", [(), ("A", "A"), ("",), ("@file",)])
def test_invalid_candidate_record_identity(records):
    ns = load()
    with pytest.raises(ValueError):
        ns["expected_keys"](records)


def test_each_required_check_is_independently_required():
    ns = load()
    gate = ns["evidence_gate"]
    for dropped in ns["complete"]:
        assert gate(("A", "B"), [r for r in ns["complete"] if r != dropped]) == "INCOMPLETE_EVIDENCE"
