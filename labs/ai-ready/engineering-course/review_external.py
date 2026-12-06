"""Reviewer-side exact grading of externally supplied migration cases."""
import argparse
import json
import sys
import unittest
from pathlib import Path

LABELS = {"MATCH", "MISMATCH", "INSUFFICIENT"}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result


def load(path):
    with Path(path).open("rb") as stream:
        data = stream.read(262145)
    if len(data) > 262144:
        raise ValueError("File too large")
    try:
        return json.loads(data, object_pairs_hook=unique)
    except RecursionError as exc:
        raise ValueError("JSON nesting exceeds the decoder limit") from exc


def index(rows, fields):
    if type(rows) is not list or not 1 <= len(rows) <= 1000:
        raise ValueError("Expected 1 to 1000 rows")
    result = {}
    for row in rows:
        if type(row) is not dict or set(row) != fields:
            raise ValueError("Unexpected row schema")
        key = row["id"]
        if type(key) is not str or not key or key in result:
            raise ValueError("Invalid or duplicate case ID")
        result[key] = row
    return result


def prepare(cases):
    indexed = index(cases, {"id", "source", "target", "expected"})
    for row in indexed.values():
        if any(v is not None and (type(v) is not int or v not in (0, 1))
               for v in (row["source"], row["target"])):
            raise ValueError("Invalid input value")
        if type(row["expected"]) is not str or row["expected"] not in LABELS:
            raise ValueError("Invalid reference label")
        source, target = row["source"], row["target"]
        # This lab has a closed, deterministic rule; do not repair labels silently.
        truth = ("INSUFFICIENT" if source is None or target is None else
                 "MATCH" if source == target else "MISMATCH")
        if row["expected"] != truth:
            raise ValueError("Reference contradicts the binary comparison rule")
    return [{k: row[k] for k in ("id", "source", "target")} for row in cases]


def review(cases, outputs):
    prepare(cases)
    actual = index(outputs, {"id", "text", "ended"})
    if set(actual) != {row["id"] for row in cases}:
        raise ValueError("Missing or unexpected output ID")
    grades = []
    for case in cases:
        row = actual[case["id"]]
        if type(row["text"]) is not str or type(row["ended"]) is not bool:
            raise ValueError("Invalid output types")
        text = row["text"].strip()
        grade = ("INCOMPLETE" if not row["ended"] else
                 "FORMAT" if text not in LABELS else
                 "PASS" if text == case["expected"] else "WRONG")
        grades.append({"id": case["id"], "grade": grade})
    passed = sum(row["grade"] == "PASS" for row in grades)
    return {"passed": passed, "total": len(grades), "gate": passed == len(grades),
            "blindness_verified": False, "runtime_verified": False, "grades": grades}


class Tests(unittest.TestCase):
    def setUp(self):
        self.cases = [{"id": "X", "source": 1, "target": None, "expected": "INSUFFICIENT"},
                      {"id": "Y", "source": 1, "target": 0, "expected": "MISMATCH"}]
        self.outputs = [{"id": "Y", "text": "MISMATCH", "ended": True},
                        {"id": "X", "text": "INSUFFICIENT", "ended": True}]

    def test_projection_and_join(self):
        self.assertEqual(prepare(self.cases)[0], {"id": "X", "source": 1, "target": None})
        self.assertTrue(review(self.cases, self.outputs)["gate"])
        self.assertFalse(review(self.cases, self.outputs)["blindness_verified"])

    def test_wrong_format_and_incomplete(self):
        for text, ended, grade in (("MATCH", True, "WRONG"), ("MISMATCH!", True, "FORMAT"),
                                   ("MISMATCH", False, "INCOMPLETE")):
            report = review(self.cases, [{**self.outputs[0], "text": text, "ended": ended}, self.outputs[1]])
            self.assertEqual(report["grades"][1]["grade"], grade)
            self.assertFalse(report["gate"])

    def test_bad_coverage(self):
        for outputs in (self.outputs[:1], self.outputs + self.outputs[:1],
                        [{**self.outputs[0], "id": "Z"}, self.outputs[1]]):
            with self.assertRaises(ValueError):
                review(self.cases, outputs)

    def test_bad_schema(self):
        for row in ({**self.outputs[0], "ended": 1}, {**self.outputs[0], "grade": "PASS"}):
            with self.assertRaises(ValueError):
                review(self.cases, [row, self.outputs[1]])
        with self.assertRaises(ValueError):
            prepare([{**self.cases[0], "source": True}])
        with self.assertRaises(ValueError):
            json.loads('{"id":"X","id":"Y"}', object_pairs_hook=unique)


    def test_reference_truth_table(self):
        from itertools import product
        values = (None, 0, 1)
        table = (("INSUFFICIENT", "INSUFFICIENT", "INSUFFICIENT"),
                 ("INSUFFICIENT", "MATCH", "MISMATCH"),
                 ("INSUFFICIENT", "MISMATCH", "MATCH"))
        for i, j in product(range(3), repeat=2):
            truth = table[i][j]
            for label in sorted(LABELS):
                case = {"id": "X", "source": values[i], "target": values[j],
                        "expected": label}
                output = {"id": "X", "text": label, "ended": True}
                with self.subTest(source=values[i], target=values[j], label=label):
                    if label == truth:
                        self.assertEqual(prepare([case]), [{k: case[k] for k in
                                                            ("id", "source", "target")}])
                        self.assertTrue(review([case], [output])["gate"])
                    else:
                        with self.assertRaisesRegex(ValueError, "Reference contradicts"):
                            prepare([case])
                        with self.assertRaisesRegex(ValueError, "Reference contradicts"):
                            review([case], [output])

    def test_conflicting_reference_cli(self):
        import subprocess
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as folder:
            cases = Path(folder) / "cases.json"
            outputs = Path(folder) / "outputs.json"
            cases.write_text(json.dumps([{"id": "X", "source": 0, "target": 1,
                                          "expected": "MATCH"}]), encoding="utf-8")
            outputs.write_text(json.dumps([{"id": "X", "text": "MATCH",
                                            "ended": True}]), encoding="utf-8")
            for extra in ([], ["--outputs", str(outputs)]):
                with self.subTest(extra=extra):
                    result = subprocess.run([sys.executable, __file__, "--cases", str(cases), *extra],
                                            capture_output=True, text=True, timeout=10)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, "")
                    self.assertIn("Reference contradicts", result.stderr)

    def test_deep_json_cli(self):
        import subprocess
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as folder:
            cases = Path(folder) / "cases.json"
            deep = Path(folder) / "deep.json"
            cases.write_text(json.dumps(self.cases), encoding="utf-8")
            deep.write_text("[" * 10000 + "0" + "]" * 10000, encoding="utf-8")
            for args in (("--cases", str(deep)),
                         ("--cases", str(cases), "--outputs", str(deep))):
                with self.subTest(args=args):
                    result = subprocess.run([sys.executable, __file__, *args],
                                            capture_output=True, text=True, timeout=10)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, "")
                    self.assertIn("Invalid evaluation: JSON nesting", result.stderr)
                    self.assertNotIn("Traceback", result.stderr)


    def test_cli_mode_is_explicit(self):
        import subprocess
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as folder:
            cases = Path(folder) / "cases.json"
            cases.write_text(json.dumps(self.cases), encoding="utf-8")
            for args in (("--cases", str(cases), "--outputs", ""),
                         ("--cases", "")):
                with self.subTest(args=args):
                    result = subprocess.run([sys.executable, __file__, *args],
                                            capture_output=True, text=True, timeout=10)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, "")
                    self.assertIn("error:", result.stderr)
            from contextlib import redirect_stderr
            from io import StringIO
            from unittest.mock import patch
            for args in (("--self-test", "--cases", str(cases)),
                         ("--self-test", "--outputs", "")):
                with self.subTest(args=args), patch.object(sys, "argv", [__file__, *args]), \
                        patch.object(unittest, "main") as runner, redirect_stderr(StringIO()):
                    with self.assertRaises(SystemExit) as exc:
                        main()
                    self.assertEqual(exc.exception.code, 2)
                    runner.assert_not_called()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--cases")
    parser.add_argument("--outputs")
    args = parser.parse_args()
    if args.self_test:
        if args.cases is not None or args.outputs is not None:
            parser.error("Self-test does not accept external files")
        unittest.main(argv=[__file__], verbosity=2)
    if args.cases == "" or args.outputs == "":
        parser.error("File paths must not be empty")
    if args.cases is None:
        parser.error("--cases is required")
    try:
        cases = load(args.cases)
        report = review(cases, load(args.outputs)) if args.outputs is not None else prepare(cases)
    except (ValueError, OSError) as exc:
        print(f"Invalid evaluation: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, allow_nan=False))
    return 1 if args.outputs is not None and not report["gate"] else 0


if __name__ == "__main__":
    sys.exit(main())
