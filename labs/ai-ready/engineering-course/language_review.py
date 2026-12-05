"""Module 03: absolute review before pairwise preference (Python 3.10+)."""
import argparse
import json
import sys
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
    if type(reference) is not dict or not 1 <= len(reference) <= 1000 or any(
            type(case) is not str or not case.strip() or type(pair) is not dict
            or set(pair) != {"A", "B"} or any(type(label) is not str or label not in LABELS
                                             for label in pair.values())
            for case, pair in reference.items()):
        raise ValueError("Invalid reference")
    if type(observations) is not list or len(observations) != 2 * len(reference):
        raise ValueError("Expected two observations per case")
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


def external_report(reference, observations):
    result = review(reference, observations)
    result["agreement_gate"] = result.pop("fixture_gate")
    result["critical_reference_count"] = sum(
        label == "CRITICAL" for pair in reference.values() for label in pair.values())
    return {"kind": "external-label-comparison", **result,
            "independence_verified": False, "runtime_verified": False}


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

    def test_external_comparison(self):
        report = external_report(CASES, fixture())
        self.assertTrue(report["agreement_gate"])
        self.assertEqual(report["critical_reference_count"], 3)
        self.assertFalse(report["independence_verified"])
        self.assertFalse(report["runtime_verified"])
        self.assertNotIn("fixture_gate", report)
        rows = fixture()
        rows[2]["label"] = "ACCEPT"
        self.assertFalse(external_report(CASES, rows)["agreement_gate"])

    def test_invalid_reference_and_observations(self):
        for reference in ([], {"": CASES["tie"]}, {"x": None},
                          {"x": {"A": [], "B": "ACCEPT"}}):
            with self.subTest(reference=reference), self.assertRaises(ValueError):
                review(reference, [])
        with self.assertRaises(ValueError):
            review(CASES, None)

    def test_external_cli(self):
        from contextlib import redirect_stderr, redirect_stdout
        from io import StringIO
        from pathlib import Path
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as folder:
            ref = Path(folder) / "reference.json"
            obs = Path(folder) / "observations.json"
            ref.write_text(json.dumps(CASES), encoding="utf-8")
            args = ["--reference", str(ref), "--observations", str(obs)]
            rows = fixture()
            for expected, data in ((0, rows), (1, [{**rows[0], "label": "ABSTAIN"}] + rows[1:]),
                                   (2, rows[:-1]), (2, [rows[0]] * len(rows))):
                obs.write_text(json.dumps(data), encoding="utf-8")
                with self.subTest(exit=expected), redirect_stdout(StringIO()), redirect_stderr(StringIO()):
                    self.assertEqual(main(args), expected)
            obs.write_text('[{"id":"X","id":"Y"}]', encoding="utf-8")
            with redirect_stdout(StringIO()), redirect_stderr(StringIO()):
                self.assertEqual(main(args), 2)


    def test_cli_mode_is_explicit(self):
        import subprocess
        for args in (("--reference", "", "--observations", ""),
                     ("--reference", ""), ("--observations", "")):
            with self.subTest(args=args):
                result = subprocess.run([sys.executable, __file__, *args],
                                        capture_output=True, text=True, timeout=10)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("error:", result.stderr)
        from contextlib import redirect_stderr
        from io import StringIO
        from unittest.mock import patch
        for args in (("--self-test", "--reference", ""),
                     ("--self-test", "--observations", "")):
            with self.subTest(args=args), patch.object(unittest, "main") as runner, \
                    redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit) as exc:
                    main(args)
                self.assertEqual(exc.exception.code, 2)
                runner.assert_not_called()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--reference")
    parser.add_argument("--observations")
    args = parser.parse_args(argv)
    if args.self_test:
        if args.reference is not None or args.observations is not None:
            parser.error("Self-test does not accept external files")
        unittest.main(argv=[__file__], verbosity=2)
    if args.reference == "" or args.observations == "":
        parser.error("File paths must not be empty")
    if (args.reference is None) != (args.observations is None):
        parser.error("Supply both --reference and --observations")
    if args.reference is not None:
        from review_external import load
        try:
            result = external_report(load(args.reference), load(args.observations))
        except (ValueError, OSError, RecursionError) as exc:
            print(f"Invalid evaluation: {exc}", file=sys.stderr)
            return 2
        print(json.dumps(result, indent=2))
        return 0 if result["agreement_gate"] else 1
    result = review(CASES, fixture())
    print(json.dumps({"kind": "scripted-review-fixture", **result}, indent=2))
    return 0 if result["fixture_gate"] else 1


if __name__ == "__main__":
    sys.exit(main())
