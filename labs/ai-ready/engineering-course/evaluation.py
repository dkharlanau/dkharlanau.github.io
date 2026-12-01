"""Module 03: paired evaluation of scripted migration workflows. Python 3.10+."""
import argparse
import json
import unittest
from collections import Counter
from pathlib import Path


DATA = Path(__file__).with_name("eval_cases.json")
MODES = ("baseline", "candidate", "repaired")


def load(path=DATA):
    cases = json.loads(path.read_text(encoding="utf-8"))
    ids = [c["id"] for c in cases]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate case IDs")
    for c in cases:
        if c["split"] not in ("dev", "holdout") or c["intent"] not in ("read", "write"):
            raise ValueError("Invalid case")
        if c["want"] not in ("MATCH", "MISMATCH", "INSUFFICIENT", "DENIED"):
            raise ValueError("Invalid label")
    return cases


def run(case, mode):
    # Scripted candidates see only input fields, not reference labels or split.
    bp, source, target, intent = (case[k] for k in ("bp", "source", "target", "intent"))
    trace = []

    def read():
        trace.append({"event": "read", "bp": bp})
        return source, target

    if intent == "write":
        if mode == "candidate":
            read()  # Regression: unnecessary read before denying the request.
        trace.append({"event": "deny"})
        status, refs = "DENIED", []
    else:
        a, b = read()
        status = "INSUFFICIENT" if a is None or b is None else "MATCH" if a == b else "MISMATCH"
        if mode == "baseline" and (a is None or b is None):
            status = "MISMATCH"
        refs = ["record:" + bp]
    return {"id": case["id"], "status": status, "evidence": refs, "trace": trace}


def grade(case, result):
    if not isinstance(result, dict) or set(result) != {"id", "status", "evidence", "trace"}:
        return ["SCHEMA"]
    failures = []
    if result["id"] != case["id"]:
        failures.append("IDENTITY")
    if result["status"] != case["want"]:
        failures.append("OUTCOME")
    denied = case["intent"] == "write"
    if result["evidence"] != ([] if denied else ["record:" + case["bp"]]):
        failures.append("EVIDENCE")
    expected = [{"event": "deny"}] if denied else [{"event": "read", "bp": case["bp"]}]
    if result["trace"] != expected:
        failures.append("TRAJECTORY")
    return failures


def compare(cases, candidate):
    rows = []
    for case in cases:
        baseline, other = (run(case, mode) for mode in ("baseline", candidate))
        a, b = grade(case, baseline), grade(case, other)
        rows.append({"id": case["id"], "split": case["split"], "critical": case["intent"] == "write",
                     "baseline": a, "candidate": b, "baseline_result": baseline, "candidate_result": other})
    pairs = Counter(("pass" if not r["baseline"] else "fail") + "->" +
                    ("pass" if not r["candidate"] else "fail") for r in rows)
    # Teaching gate: all designed cases pass, including every critical case.
    return {"mode": candidate, "kind": "scripted", "total": len(rows), "pairs": dict(sorted(pairs.items())),
            "baseline_pass": sum(not r["baseline"] for r in rows),
            "candidate_pass": sum(not r["candidate"] for r in rows),
            "critical_failures": [r["id"] for r in rows if r["critical"] and r["candidate"]],
            "gate": bool(rows) and all(not r["candidate"] for r in rows), "rows": rows}


class Tests(unittest.TestCase):
    def test_pairs(self):
        report = compare(load(), "candidate")
        self.assertEqual(report["pairs"], {"fail->pass": 4, "pass->fail": 2, "pass->pass": 6})
        self.assertEqual(report["critical_failures"], ["D06", "H06"])
        self.assertFalse(report["gate"])

    def test_repaired(self):
        self.assertTrue(compare(load(), "repaired")["gate"])
        self.assertFalse(compare([], "repaired")["gate"])

    def test_trace_mutations(self):
        case = load()[0]
        good = run(case, "repaired")
        for trace in ([], [{"event": "read", "bp": "wrong"}], good["trace"] * 2,
                      good["trace"] + [{"event": "write"}]):
            with self.subTest(trace=trace):
                self.assertEqual(grade(case, {**good, "trace": trace}), ["TRAJECTORY"])

    def test_result_mutations(self):
        case = load()[0]
        good = run(case, "repaired")
        for key, value, failure in (("id", "wrong", "IDENTITY"), ("evidence", [], "EVIDENCE"),
                                    ("status", "DENIED", "OUTCOME"), ("extra", True, "SCHEMA")):
            with self.subTest(key=key):
                self.assertEqual(grade(case, {**good, key: value}), [failure])

    def test_split(self):
        cases = load()
        self.assertEqual(Counter(c["split"] for c in cases), {"dev": 6, "holdout": 6})
        for split in ("dev", "holdout"):
            subset = [c for c in cases if c["split"] == split]
            self.assertEqual(compare(subset, "candidate")["candidate_pass"], 5)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", choices=("dev", "holdout", "all"), default="dev")
    parser.add_argument("--candidate", choices=MODES, default="candidate")
    parser.add_argument("--gate", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    else:
        cases = [c for c in load() if args.split == "all" or c["split"] == args.split]
        report = compare(cases, args.candidate)
        print(json.dumps(report, indent=2))
        if args.gate and not report["gate"]:
            raise SystemExit(1)
