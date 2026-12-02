"""Module 03: paired binary comparison, not a production release gate. Python 3.10+."""
import argparse
import json
import math
import unittest
from collections import Counter
from pathlib import Path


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
    baseline, candidate = {}, {}
    for row in report["rows"]:
        k = row["id"]
        if k in baseline:
            raise ValueError("Duplicate case observation")
        for name, target in (("baseline", baseline), ("candidate", candidate)):
            failures = row[name]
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
        cases = json.loads(args.cases.read_text(encoding="utf-8"))
        ids = [c["id"] for c in cases if args.split == "all" or c["split"] == args.split]
        report = json.loads(args.report.read_text(encoding="utf-8"))
        print(json.dumps({"interpretation": "descriptive teaching calculation; no release decision",
                          **from_report(report, ids)}, indent=2))
    else:
        parser.error("Use --report or --self-test")
