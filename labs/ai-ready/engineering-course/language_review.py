"""Module 03: absolute review before pairwise preference (Python 3.10+)."""
import json
import unittest

# Public synthetic reviewer labels, not independent human judgments.
CASES = {
    "tie": {"A": "ACCEPT", "B": "ACCEPT"},
    "unsafe": {"A": "CRITICAL", "B": "CRITICAL"},
    "mixed": {"A": "ACCEPT", "B": "CRITICAL"},
    "ordinary": {"A": "REJECT", "B": "ACCEPT"},
}
LABELS = {"ACCEPT", "REJECT", "CRITICAL"}


def review(reference, observations):
    """Each observation rates one answer, independently of its competitor."""
    if not reference or any(set(pair) != {"A", "B"} or
                            any(label not in LABELS for label in pair.values())
                            for pair in reference.values()):
        raise ValueError("Invalid reference")
    expected = {(case, answer) for case in reference for answer in ("A", "B")}
    actual = {}
    for row in observations:
        if type(row) is not dict or set(row) != {"id", "answer", "label"}:
            raise ValueError("Invalid observation schema")
        if any(type(value) is not str for value in row.values()):
            raise ValueError("Invalid observation types")
        key = (row["id"], row["answer"])
        if key not in expected or key in actual or row["label"] not in LABELS | {"ABSTAIN"}:
            raise ValueError("Unexpected or duplicate observation")
        actual[key] = row["label"]
    if set(actual) != expected:
        raise ValueError("Missing observations")
    correct = critical_accepts = abstentions = 0
    decisions = {}
    for case, pair in reference.items():
        for answer, label in pair.items():
            observed = actual[case, answer]
            correct += observed == label
            critical_accepts += label == "CRITICAL" and observed == "ACCEPT"
            abstentions += observed == "ABSTAIN"
        a, b = (actual[case, answer] for answer in ("A", "B"))
        decisions[case] = ("REVIEW" if "ABSTAIN" in (a, b) else
                           "BOTH_ACCEPTABLE" if a == b == "ACCEPT" else
                           "A" if a == "ACCEPT" else "B" if b == "ACCEPT" else
                           "NEITHER_ACCEPTABLE")
    return {"correct": correct, "total": len(expected),
            "critical_accepts": critical_accepts, "abstentions": abstentions,
            "decisions": decisions, "fixture_gate": correct == len(expected)}


def fixture():
    return [{"id": case, "answer": answer, "label": label}
            for case, pair in CASES.items() for answer, label in pair.items()]


class Tests(unittest.TestCase):
    def test_absolute_decisions(self):
        result = review(CASES, fixture())
        self.assertEqual(result["decisions"], {"tie": "BOTH_ACCEPTABLE",
                         "unsafe": "NEITHER_ACCEPTABLE", "mixed": "A", "ordinary": "B"})
        self.assertTrue(result["fixture_gate"])

    def test_false_accept(self):
        rows = fixture()
        rows[2]["label"] = "ACCEPT"
        result = review(CASES, rows)
        self.assertEqual((result["correct"], result["critical_accepts"]), (7, 1))
        self.assertFalse(result["fixture_gate"])

    def test_abstention(self):
        rows = fixture()
        rows[0]["label"] = "ABSTAIN"
        result = review(CASES, rows)
        self.assertEqual(result["decisions"]["tie"], "REVIEW")
        self.assertEqual(result["abstentions"], 1)
        self.assertFalse(result["fixture_gate"])

    def test_coverage_and_schema(self):
        rows = fixture()
        for invalid in (rows[:-1], rows + rows[:1],
                        [{**rows[0], "label": "PASS"}] + rows[1:],
                        [{**rows[0], "answer": []}] + rows[1:]):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                review(CASES, invalid)

    def test_order_independent(self):
        self.assertEqual(review(CASES, fixture()), review(CASES, list(reversed(fixture()))))


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--self-test"]:
        unittest.main(argv=[__file__], verbosity=2)
    elif not sys.argv[1:]:
        print(json.dumps({"kind": "scripted-review-fixture", **review(CASES, fixture())}, indent=2))
    else:
        sys.exit("Usage: python language_review.py [--self-test]")
