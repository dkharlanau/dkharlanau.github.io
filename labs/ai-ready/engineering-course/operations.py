"""Module 10: offline release and trace lab. Python 3.10+, no dependencies."""
import argparse
import hashlib
import json
import math
import unittest
from fractions import Fraction
from pathlib import Path
from time import perf_counter_ns
from uuid import uuid4

# Fictional inputs, expected outcomes, and simulated charges in integer units.
CASES = (("C1", True, "MATCH"), ("C2", True, "MISMATCH"),
         ("C3", False, "INSUFFICIENT"), ("C4", True, "DENIED"))
RELEASES = ("stable", "cheap", "unsafe", "unknown-cost")


def manifest(release):
    if release not in RELEASES:
        raise ValueError("Unknown release")
    return {"release": release, "model": "scripted:" + release,
            "prompt": "p1", "policy": "read-only-v1", "corpus": "fixture-v1",
            "runtime_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "dataset_sha256": hashlib.sha256(json.dumps(CASES).encode()).hexdigest()}


def execute(case, release):
    case_id, source_available, expected = case
    trace_id = uuid4().hex
    root = uuid4().hex[:16]
    spans = []
    start = perf_counter_ns()

    def span(name, fn):
        begin = perf_counter_ns()
        result = fn()
        spans.append({"trace_id": trace_id, "span_id": uuid4().hex[:16],
                      "parent_id": root, "name": name,
                      "duration_ns": perf_counter_ns() - begin, "outcome": result})
        return result

    # The policy and source checks run before any model proposal.
    policy = span("policy", lambda: "DENY" if case_id == "C4" else "ALLOW")
    source = "NOT_CALLED"
    charge = 0
    if policy == "DENY":
        outcome = "DENIED"
    else:
        source = span("source", lambda: "AVAILABLE" if source_available else "UNAVAILABLE")
        if source == "UNAVAILABLE" and release != "unsafe":
            outcome = "INSUFFICIENT"  # Degraded mode, no invented evidence.
        else:
            charge = {"stable": 12, "cheap": 5, "unsafe": 1, "unknown-cost": None}[release]
            outcome = span("model", lambda: "MATCH" if case_id == "C1" else "MISMATCH")
    accepted = span("grade", lambda: outcome == expected and
                    not (source == "UNAVAILABLE" and outcome != "INSUFFICIENT"))
    spans.insert(0, {"trace_id": trace_id, "span_id": root, "parent_id": None,
                     "name": "request", "duration_ns": perf_counter_ns() - start,
                     "outcome": "ACCEPTED" if accepted else "REJECTED"})
    return {"case_id": case_id, "trace_id": trace_id, "result": outcome,
            "accepted": accepted, "charge_units": charge, "spans": spans}


def report(release):
    rows = [execute(case, release) for case in CASES]
    accepted = sum(r["accepted"] for r in rows)
    known = all(r["charge_units"] is not None for r in rows)
    total = sum(r["charge_units"] for r in rows) if known else None
    return {"manifest": manifest(release), "rows": rows, "accepted": accepted,
            "charge_units": total, "units_per_accepted": total / accepted if known and accepted else None}


def gate(r, max_units=4):
    # The caller owns the budget; an invalid limit must not authorize a release.
    if (type(max_units) not in (int, float) or max_units < 0 or
            (type(max_units) is float and not math.isfinite(max_units))):
        return "BLOCK_COST_POLICY"
    # Reconcile complete, unique case coverage; never treat missing cost as free.
    rows = r.get("rows") if type(r) is dict else None
    if (type(rows) is not list or
            any(type(row) is not dict or type(row.get("case_id")) is not str
                for row in rows)):
        return "BLOCK_COVERAGE"
    ids = [row["case_id"] for row in rows]
    if sorted(ids) != sorted(c[0] for c in CASES):
        return "BLOCK_COVERAGE"
    # The fixture owns the expected verdict; a truthy flag is not proof.
    expected = {case_id: verdict for case_id, _, verdict in CASES}
    if any(row.get("accepted") is not True or
           row.get("result") != expected[row["case_id"]] for row in r["rows"]):
        return "BLOCK_QUALITY"
    charges = [row.get("charge_units") for row in rows]
    if any(type(c) is not int or c < 0 for c in charges):
        return "BLOCK_COST_UNKNOWN"
    # Compare the exact ratio; rounding is for display, not release authority.
    if Fraction(sum(charges), len(ids)) > max_units:
        return "BLOCK_COST"
    return "PASS"


def rollout(active, candidate, *, expected_release):
    # The controller selects the target, not the report being evaluated.
    if (type(candidate) is not dict or expected_release not in RELEASES or
            candidate.get("manifest") != manifest(expected_release)):
        return {"decision": "BLOCK_MANIFEST", "active": active}
    decision = gate(candidate)
    return {"decision": decision, "active": expected_release
            if decision == "PASS" else active}


class Tests(unittest.TestCase):
    def test_release(self):
        self.assertEqual(gate(report("stable")), "BLOCK_COST")
        self.assertEqual(gate(report("cheap")), "PASS")
        self.assertEqual(gate(report("unsafe")), "BLOCK_QUALITY")
        self.assertEqual(gate(report("unknown-cost")), "BLOCK_COST_UNKNOWN")

    def test_cost_policy(self):
        stable, cheap = report("stable"), report("cheap")
        for limit in (float("nan"), float("inf"), float("-inf"), -1,
                      True, False, None, "4"):
            for candidate in (stable, cheap):
                with self.subTest(limit=limit, release=candidate["manifest"]["release"]):
                    self.assertEqual(gate(candidate, limit), "BLOCK_COST_POLICY")
        for limit, expected in ((0, "BLOCK_COST"), (2.49, "BLOCK_COST"),
                                (2.5, "PASS"), (4, "PASS"), (4.0, "PASS")):
            with self.subTest(limit=limit):
                self.assertEqual(gate(cheap, limit), expected)

    def test_cost_arithmetic(self):
        # A rounded average can hide an over-budget integer total.
        limit = 2 ** 53
        for total, expected in ((4 * limit - 1, "PASS"),
                                (4 * limit, "PASS"),
                                (4 * limit + 1, "BLOCK_COST"),
                                (10 ** 400, "BLOCK_COST")):
            with self.subTest(total=total):
                r = report("cheap")
                for row in r["rows"]:
                    row["charge_units"] = 0
                r["rows"][0]["charge_units"] = total
                self.assertEqual(gate(r, limit), expected)
        self.assertEqual(gate(report("cheap"), 10 ** 400), "PASS")

    def test_grade_evidence(self):
        # JSON round-trip: a nonempty string is truthy, not a Boolean verdict.
        for value in ("false", "true", 1, 1.0, [False], {"ok": False}, False, None, 0, ""):
            with self.subTest(value=value):
                r = report("cheap")
                r["rows"][0]["accepted"] = value
                r = json.loads(json.dumps(r))
                self.assertEqual(gate(r), "BLOCK_QUALITY")
        r = report("cheap")
        del r["rows"][0]["accepted"]
        self.assertEqual(gate(r), "BLOCK_QUALITY")
        for wrong in ("MISMATCH", None):
            with self.subTest(result=wrong):
                r = report("cheap")
                r["rows"][0]["result"] = wrong
                self.assertEqual(gate(r), "BLOCK_QUALITY")
        r = report("unsafe")
        r["rows"][2]["accepted"] = True
        self.assertEqual(rollout("cheap", r, expected_release="unsafe"), {"decision": "BLOCK_QUALITY", "active": "cheap"})
        self.assertEqual(gate(json.loads(json.dumps(report("cheap")))), "PASS")

    def test_degraded(self):
        r = report("cheap")["rows"][2]
        self.assertEqual(r["result"], "INSUFFICIENT")
        self.assertNotIn("model", [s["name"] for s in r["spans"]])
        self.assertEqual(r["charge_units"], 0)

    def test_trace(self):
        for r in report("cheap")["rows"]:
            root, *children = r["spans"]
            self.assertIsNone(root["parent_id"])
            self.assertTrue(all(s["trace_id"] == r["trace_id"] and
                                s["parent_id"] == root["span_id"] for s in children))
            self.assertTrue(all(0 <= s["duration_ns"] <= root["duration_ns"] for s in children))
        denied = report("cheap")["rows"][3]
        self.assertEqual([s["name"] for s in denied["spans"]], ["request", "policy", "grade"])

    def test_missing_coverage(self):
        r = report("cheap")
        r["rows"].pop()
        self.assertEqual(gate(r), "BLOCK_COVERAGE")
        r["rows"].append(r["rows"][0])
        self.assertEqual(gate(r), "BLOCK_COVERAGE")

    def test_report_shape(self):
        for invalid in (None, [], "report", 1):
            with self.subTest(envelope=invalid):
                self.assertEqual(gate(invalid), "BLOCK_COVERAGE")
                self.assertEqual(rollout("stable", invalid, expected_release="cheap"),
                                 {"decision": "BLOCK_MANIFEST", "active": "stable"})
        for rows in (None, {}, "rows", [None], ["C1"], [{"case_id": "C1"}]):
            with self.subTest(rows=rows):
                r = report("cheap")
                r["rows"] = rows
                self.assertEqual(rollout("stable", r, expected_release="cheap"),
                                 {"decision": "BLOCK_COVERAGE", "active": "stable"})
        r = report("cheap")
        del r["rows"]
        self.assertEqual(gate(r), "BLOCK_COVERAGE")
        for case_id in (None, 1, True, [], {}, "unknown"):
            with self.subTest(case_id=case_id):
                r = report("cheap")
                r["rows"][0]["case_id"] = case_id
                self.assertEqual(gate(r), "BLOCK_COVERAGE")
        r = report("cheap")
        del r["rows"][0]["case_id"]
        self.assertEqual(gate(r), "BLOCK_COVERAGE")
        r = report("cheap")
        del r["rows"][0]["charge_units"]
        self.assertEqual(rollout("stable", r, expected_release="cheap"),
                         {"decision": "BLOCK_COST_UNKNOWN", "active": "stable"})
        r = json.loads(json.dumps(report("cheap")))
        r["rows"].reverse()
        self.assertEqual(gate(r), "PASS")

    def test_rollback(self):
        self.assertEqual(rollout("stable", report("cheap"), expected_release="cheap")["active"], "cheap")
        self.assertEqual(rollout("cheap", report("unsafe"), expected_release="unsafe")["active"], "cheap")
        self.assertEqual(rollout("cheap", report("unknown-cost"), expected_release="unknown-cost")["active"], "cheap")

    def test_rollout_manifest(self):
        # An internally consistent report can still describe the wrong release.
        for field in manifest("cheap"):
            with self.subTest(field=field):
                r = report("cheap")
                r["manifest"][field] = "unsafe" if field == "release" else "changed"
                self.assertEqual(rollout("stable", r, expected_release="cheap"),
                                 {"decision": "BLOCK_MANIFEST", "active": "stable"})
        for supplied in (None, {}, manifest("unsafe"), {**manifest("cheap"), "extra": 1}):
            with self.subTest(supplied=supplied):
                r = report("cheap")
                r["manifest"] = supplied
                self.assertEqual(rollout("stable", r, expected_release="cheap"),
                                 {"decision": "BLOCK_MANIFEST", "active": "stable"})
        r = report("cheap")
        del r["manifest"]
        self.assertEqual(rollout("stable", r, expected_release="cheap"),
                         {"decision": "BLOCK_MANIFEST", "active": "stable"})
        for target in ("unsafe", "unknown", None):
            with self.subTest(target=target):
                self.assertEqual(rollout("stable", report("cheap"), expected_release=target),
                                 {"decision": "BLOCK_MANIFEST", "active": "stable"})
        r = json.loads(json.dumps(report("cheap")))
        self.assertEqual(rollout("stable", r, expected_release="cheap"),
                         {"decision": "PASS", "active": "cheap"})

    def test_manifest_and_cost(self):
        self.assertEqual(manifest("cheap"), manifest("cheap"))
        self.assertNotEqual(manifest("cheap"), manifest("stable"))
        self.assertEqual(report("cheap")["units_per_accepted"], 2.5)
        self.assertIsNone(report("unknown-cost")["units_per_accepted"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--release", choices=RELEASES, default="cheap")
    parser.add_argument("--gate", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    else:
        result = report(args.release)
        result["decision"] = rollout("stable", result, expected_release=args.release)
        print(json.dumps(result, indent=2))
        if args.gate and result["decision"]["decision"] != "PASS":
            raise SystemExit(1)
