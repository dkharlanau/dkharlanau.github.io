"""Keep the lesson's local export contract and recording queue honest."""
import json
import sys
import re
from pathlib import Path
from itertools import product

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "labs/ai-ready/engineering/observability.md"
ROUTE = "/labs/ai-ready/engineering/observability/"


def exercise():
    body = SOURCE.read_text().split("### Check the values that can leave the application", 1)[1]
    return re.search(r"~~~python\n(.*?)\n~~~", body, re.S).group(1)


def test_documented_exercise_runs(capsys):
    exec(compile(exercise(), str(SOURCE), "exec"), {"__name__": "__main__"})
    assert "Six checks passed" in capsys.readouterr().out


def test_controlled_values_and_pairs():
    namespace = {"__name__": "lesson"}
    exec(compile(exercise(), str(SOURCE), "exec"), namespace)
    project = namespace["project"]
    valid = {
        ("confirmed", "reservation_confirmed"),
        ("unconfirmed", "reservation_timeout"),
        ("unconfirmed", "missing_evidence"),
        ("denied", "not_authorized"),
    }
    marker = "PRACTICE_MARKER_42"
    outcomes = ["confirmed", "unconfirmed", "denied", "ok", marker, None, [], {}]
    reasons = ["reservation_confirmed", "reservation_timeout", "missing_evidence",
               "not_authorized", marker, None, [marker], {"message": marker}, True, 123]
    for outcome, reason in product(outcomes, reasons):
        actual = project({"outcome": outcome, "reason": reason, "payload": marker,
                          "stage": marker, "exception.message": marker})
        recognized = type(outcome) is str and type(reason) is str and (outcome, reason) in valid
        expected_outcome, expected_reason = (outcome, reason) if recognized else (
            "diagnostic_error", "unrecognized_event")
        assert actual == {"stage": "reservation", "outcome": expected_outcome,
                          "reason": expected_reason}
        assert marker not in json.dumps(actual)
    assert project({})["outcome"] == "diagnostic_error"


def test_reading_list_has_one_existing_route_and_valid_boundary():
    article = SOURCE.read_text()
    assert article.index("## A safe field name is not a safe value") < article.index("### After listening: build a small tracking contract")
    assert article.index("### Check the values that can leave the application") > article.index("### After listening: build a small tracking contract")
    queue = json.loads((ROOT / "_data/podcast_reading_list.json").read_text())
    rows = [i for g in queue["groups"] for i in g["items"] if i["url"] == ROUTE]
    assert len(rows) == 1 and rows[0]["stop_before"] == "After listening"
    sys.path.insert(0, str(ROOT / "scripts"))
    from audit_podcast_manuscripts import spoken_candidate, findings
    body = article.split("\n---\n", 1)[1]
    assert rows[0]["words"] == findings(spoken_candidate(body, rows[0]))["candidate_words_approx"]
