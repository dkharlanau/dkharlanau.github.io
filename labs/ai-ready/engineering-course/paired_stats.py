"""Module 03: paired binary comparison, not a production release gate. Python 3.10+."""
import argparse
import json
import math
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path


def load_json(path):
    """Reject ambiguous evidence before JSON objects become dictionaries."""
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate JSON key")
            result[key] = value
        return result
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def select_ids(cases, split):
    """Validate the complete case manifest before selecting a cohort."""
    if not isinstance(cases, list) or not cases:
        raise ValueError("Expected a nonempty case manifest")
    seen, selected = set(), []
    for case in cases:
        if not isinstance(case, dict):
            raise ValueError("Invalid case manifest row")
        k, cohort = case.get("id"), case.get("split")
        if not isinstance(k, str) or not k.strip() or k in seen:
            raise ValueError("Expected unique nonempty string case IDs in manifest")
        if cohort not in ("dev", "holdout"):
            raise ValueError("Invalid case split in manifest")
        seen.add(k)
        if split == "all" or cohort == split:
            selected.append(k)
    if not selected:
        raise ValueError("Selected cohort is empty")
    return selected


def summarize(expected_ids, baseline, candidate):
    """One Boolean outcome per expected case and version; reject missing pairs."""
    ids = set(expected_ids)
    if not ids or len(ids) != len(expected_ids):
        raise ValueError("Expected a nonempty set of unique case IDs")
    if set(baseline) != ids or set(candidate) != ids:
        raise ValueError("Case coverage differs")
    if any(type(v) is not bool for v in (*baseline.values(), *candidate.values())):
        raise ValueError("Outcomes must be Boolean")
    pairs = Counter((baseline[k], candidate[k]) for k in ids)
    gains, losses = pairs[False, True], pairs[True, False]
    discordant = gains + losses
    # Under equal marginal pass rates, conditional on discordance,
    # each direction has probability 1/2 (independent case pairs).
    tail = sum(math.comb(discordant, j) for j in range(min(gains, losses) + 1))
    p = min(1.0, 2 * tail / (2 ** discordant))
    return {"cases": len(ids), "both_pass": pairs[True, True],
            "both_fail": pairs[False, False], "gains": gains, "losses": losses,
            "delta": (gains - losses) / len(ids), "discordant": discordant,
            "exact_two_sided_p": p}


def from_report(report, expected_ids):
    """Use case-level grader failures, not self-reported aggregate pass counts."""
    if not isinstance(report, dict) or not isinstance(report.get("rows"), list):
        raise ValueError("Expected a report object with a rows array")
    baseline, candidate = {}, {}
    for row in report["rows"]:
        if not isinstance(row, dict):
            raise ValueError("Invalid report row")
        k = row.get("id")
        if not isinstance(k, str) or not k.strip():
            raise ValueError("Expected a nonempty string case ID in report")
        if k in baseline:
            raise ValueError("Duplicate case observation")
        for name, target in (("baseline", baseline), ("candidate", candidate)):
            failures = row.get(name)
            if not isinstance(failures, list) or any(not isinstance(f, str) or not f for f in failures):
                raise ValueError("Invalid grader failure list")
            target[k] = not failures
    return summarize(expected_ids, baseline, candidate)


class Tests(unittest.TestCase):
    def test_same_delta_different_discordance(self):
        ids = list(range(12))
        a = {k: k < 8 for k in ids}
        b = {k: k < 6 or k >= 8 for k in ids}
        c = {k: k < 10 for k in ids}
        noisy, clean = summarize(ids, a, b), summarize(ids, a, c)
        self.assertEqual((noisy["gains"], noisy["losses"]), (4, 2))
        self.assertEqual((clean["gains"], clean["losses"]), (2, 0))
        self.assertEqual(noisy["delta"], clean["delta"])
        self.assertEqual(noisy["exact_two_sided_p"], 0.6875)
        self.assertEqual(clean["exact_two_sided_p"], 0.5)

    def test_extremes_and_symmetry(self):
        ids = list(range(8))
        a, b = ({k: v for k in ids} for v in (False, True))
        self.assertEqual(summarize(ids, a, a)["exact_two_sided_p"], 1)
        self.assertEqual(summarize(ids, a, b)["exact_two_sided_p"], 2 / 256)
        self.assertEqual(summarize(ids, b, a)["exact_two_sided_p"], 2 / 256)

    def test_bad_coverage(self):
        for ids, a, b in (([], {}, {}), ([1, 1], {1: True}, {1: False}),
                          ([1, 2], {1: True}, {1: False}), ([1], {1: 1}, {1: False})):
            with self.subTest(ids=ids, a=a):
                with self.assertRaises(ValueError):
                    summarize(ids, a, b)

    def test_cli_rejects_ambiguous_evidence(self):
        cases = '[{"id":"D01","split":"dev"}]'
        report = '{"rows":[{"id":"D01","baseline":["OUTCOME"],"candidate":["OUTCOME"]}]}'
        variants = (
            (cases, report, 0, 0),
            (cases, report.replace('"candidate":["OUTCOME"]', '"candidate":[]'), 0, 1),
            (cases, report.replace('"candidate":["OUTCOME"]',
                                   '"candidate":["OUTCOME"],"candidate":[]'), 2, None),
            (cases, report.replace('"candidate":["OUTCOME"]',
                                   r'"candidate":["OUTCOME"],"candid\u0061te":[]'), 2, None),
            (cases.replace('"split":"dev"', '"split":"holdout","split":"dev"'), report, 2, None),
            (cases, '{"rows":[],' + report[1:], 2, None),
        )
        with tempfile.TemporaryDirectory() as tmp:
            case_path, report_path = Path(tmp) / "cases.json", Path(tmp) / "report.json"
            for case_text, report_text, code, gains in variants:
                with self.subTest(case_text=case_text, report_text=report_text):
                    case_path.write_text(case_text, encoding="utf-8")
                    report_path.write_text(report_text, encoding="utf-8")
                    proc = subprocess.run([sys.executable, str(Path(__file__).resolve()),
                                           "--cases", str(case_path), "--report", str(report_path),
                                           "--split", "dev"], capture_output=True, text=True, timeout=10)
                    self.assertEqual(proc.returncode, code, proc.stderr)
                    if code == 0:
                        self.assertEqual(json.loads(proc.stdout)["gains"], gains)
                    else:
                        self.assertEqual(proc.stdout, "")
                        self.assertIn("Duplicate JSON key", proc.stderr)

    def test_cli_validates_manifest_before_filtering(self):
        dev = {"id": "D01", "split": "dev"}
        held = {"id": "H01", "split": "holdout"}
        def row(k):
            return {"id": k, "baseline": ["OUTCOME"], "candidate": []}
        variants = (
            ([dev, held], "dev", ["D01"], 0),
            ([dev, held], "holdout", ["H01"], 0),
            ([dev, held], "all", ["D01", "H01"], 0),
            ([dev, {**held, "id": "D01"}], "dev", ["D01"], 2),
            ([dev, {**held, "split": "holduot"}], "dev", ["D01"], 2),
            ([dev, {"id": "H01"}], "all", ["D01", "H01"], 2),
            ([dev, {**held, "id": ""}], "dev", ["D01"], 2),
            ([dev, {**held, "id": True}], "dev", ["D01"], 2),
            ([held], "dev", [], 2),
            ([dev, None], "dev", ["D01"], 2),
        )
        with tempfile.TemporaryDirectory() as tmp:
            case_path, report_path = Path(tmp) / "cases.json", Path(tmp) / "report.json"
            for cases, split, ids, code in variants:
                with self.subTest(cases=cases, split=split):
                    case_path.write_text(json.dumps(cases), encoding="utf-8")
                    report_path.write_text(json.dumps({"rows": [row(k) for k in ids]}), encoding="utf-8")
                    proc = subprocess.run([sys.executable, str(Path(__file__).resolve()),
                                           "--cases", str(case_path), "--report", str(report_path),
                                           "--split", split], capture_output=True, text=True, timeout=10)
                    self.assertEqual(proc.returncode, code, proc.stderr)
                    if code == 0:
                        self.assertEqual(json.loads(proc.stdout)["gains"], len(ids))
                    else:
                        self.assertEqual(proc.stdout, "")
                        self.assertNotIn("Traceback", proc.stderr)

    def test_cli_distinguishes_invalid_report_from_valid_loss(self):
        row = {"id": "D01", "baseline": [], "candidate": ["OUTCOME"]}
        variants = (
            ({"rows": [row]}, 0, 1),
            ({"rows": [{**row, "candidate": []}]}, 0, 0),
            (None, 2, None),
            ({}, 2, None),
            ({"rows": {}}, 2, None),
            ({"rows": [None]}, 2, None),
            ({"rows": [{**row, "id": []}]}, 2, None),
            ({"rows": [{"id": "D01", "baseline": []}]}, 2, None),
            ({"rows": [{**row, "candidate": None}]}, 2, None),
            ({"rows": [row, row]}, 2, None),
            ({"rows": []}, 2, None),
            ({"rows": [{**row, "id": "H01"}]}, 2, None),
        )
        with tempfile.TemporaryDirectory() as tmp:
            case_path, report_path = Path(tmp) / "cases.json", Path(tmp) / "report.json"
            case_path.write_text('[{"id":"D01","split":"dev"}]', encoding="utf-8")
            for report, code, losses in variants:
                with self.subTest(report=report):
                    report_path.write_text(json.dumps(report), encoding="utf-8")
                    proc = subprocess.run([sys.executable, str(Path(__file__).resolve()),
                                           "--cases", str(case_path), "--report", str(report_path),
                                           "--split", "dev"], capture_output=True, text=True, timeout=10)
                    self.assertEqual(proc.returncode, code, proc.stderr)
                    if code == 0:
                        self.assertEqual(json.loads(proc.stdout)["losses"], losses)
                    else:
                        self.assertEqual(proc.stdout, "")
                        self.assertNotIn("Traceback", proc.stderr)

    def test_report_rows(self):
        row = {"id": "D01", "baseline": ["OUTCOME"], "candidate": []}
        report = {"rows": [row], "candidate_pass": 99}
        self.assertEqual(from_report(report, ["D01"])["gains"], 1)
        for rows in ([row, row], [], [{**row, "candidate": None}]):
            with self.subTest(rows=rows):
                with self.assertRaises(ValueError):
                    from_report({"rows": rows}, ["D01"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--report", type=Path)
    parser.add_argument("--cases", type=Path, default=Path(__file__).with_name("eval_cases.json"))
    parser.add_argument("--split", choices=("dev", "holdout", "all"), default="all")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    elif args.report:
        try:
            cases = load_json(args.cases)
            report = load_json(args.report)
            ids = select_ids(cases, args.split)
            summary = from_report(report, ids)
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
        print(json.dumps({"interpretation": "descriptive teaching calculation; no release decision",
                          **summary}, indent=2))
    else:
        parser.error("Use --report or --self-test")
