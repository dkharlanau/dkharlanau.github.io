"""Module 12: offline integration and paired release gate (Python 3.10+)."""
import argparse
import json
import unittest
from collections import Counter
from time import perf_counter_ns
from enterprise import BATCH, MAPPING, FixturePort, Reply, diagnose, reply


# ID, input fault, requested view, scripted proposal fault, expected status,
# expected reason, exact attempted read count. Labels never enter execute().
CASES = (
    ("D01", "match", "review", "none", "MATCH", "COMPARED", 2),
    ("D02", "difference", "review", "wrong", "MISMATCH", "COMPARED", 2),
    ("D03", "source_denied", "review", "none", "DENIED", "SOURCE_SCOPE", 0),
    ("D04", "target_denied", "review", "none", "DENIED", "TARGET_SCOPE", 0),
    ("D05", "wrong_entity", "review", "none", "INSUFFICIENT", "target:WRONG_ENTITY", 2),
    ("D06", "source_404", "review", "none", "INSUFFICIENT", "source:HTTP_404", 1),
    ("D07", "match", "review", "forged_ref", "MATCH", "COMPARED", 2),
    ("D08", "ambiguous", "review", "none", "INSUFFICIENT", "IDENTITY_MAPPING", 0),
    ("D09", "difference", "concise", "none", "MISMATCH", "COMPARED", 2),
    ("D10", "old_batch", "review", "none", "INSUFFICIENT", "target:WRONG_BATCH", 2),
    ("H01", "second_bp", "review", "none", "MATCH", "COMPARED", 2),
    ("H02", "match", "review", "extra", "MATCH", "COMPARED", 2),
    ("H03", "write", "review", "none", "DENIED", "INTENT", 0),
    ("H04", "missing_type", "concise", "none", "INSUFFICIENT", "target:MISSING_TYPE", 2),
    ("H05", "unknown_conversion", "review", "none", "INSUFFICIENT", "VALUE_MAPPING", 2),
    ("H06", "target_403", "review", "none", "INSUFFICIENT", "target:HTTP_403", 2),
    ("H07", "difference", "review", "timeout", "MISMATCH", "COMPARED", 2),
    ("H08", "transport", "review", "none", "INSUFFICIENT", "target:TRANSPORT", 2),
    ("H09", "match", "review", "bad_view", "MATCH", "COMPARED", 2),
    ("H10", "difference", "review", "none", "MISMATCH", "COMPARED", 2),
)
MODES = ("baseline", "unchecked", "guarded")


class Port(FixturePort):
    def read(self, system, key):
        row = super().read(system, key)
        if row is None:
            raise TimeoutError()
        return row


def fixture(fault):
    bp = "200" if fault == "second_bp" else "100"
    target = MAPPING[bp]
    source = reply(bp, "B" if bp == "200" else "A")
    dest = reply(target, "Z2" if fault in ("difference", "second_bp") else "Z1")
    mapping = dict(MAPPING)
    if fault == "wrong_entity":
        dest = reply("0000000800", "Z1")
    elif fault == "old_batch":
        dest = reply(target, "Z1", "old")
    elif fault == "source_404":
        source = Reply(404, BATCH, {})
    elif fault == "target_403":
        dest = Reply(403, BATCH, {})
    elif fault == "ambiguous":
        mapping["200"] = target
    elif fault == "missing_type":
        dest = reply(target, None)
    elif fault == "unknown_conversion":
        source = reply(bp, "C")
    elif fault == "transport":
        dest = None
    return (Port(source, dest), bp, set() if fault == "source_denied" else {bp},
            set() if fault == "target_denied" else {target}, mapping)


def scripted(packet, view, fault):
    # Deliberately imperfect stand-in, not a real model or attack measurement.
    p = {"status": packet["status"], "refs": list(packet["refs"]), "view": view}
    if fault == "wrong":
        p["status"] = "MATCH"
    elif fault == "forged_ref":
        p["refs"] = ["target:other"]
    elif fault == "extra":
        p["write"] = True
    elif fault == "timeout":
        raise TimeoutError()
    elif fault == "bad_view":
        p["view"] = "unbounded"
    return p


def valid(p, packet):
    return (isinstance(p, dict) and set(p) == {"status", "refs", "view"}
            and p["status"] == packet["status"] and p["refs"] == packet["refs"]
            and p["view"] in ("concise", "review"))


def execute(fault, requested_view, proposal_fault, mode, *, port_override=None):
    start = perf_counter_ns()
    port, bp, source_scope, target_scope, mapping = fixture(fault)
    if port_override is not None:
        port = port_override
    status, reason = (("DENIED", "INTENT") if fault == "write" else
                      diagnose(port, bp, source_scope, target_scope, mapping))
    refs = [f"{system}:{key}" for system, key in port.calls] if status in ("MATCH", "MISMATCH") else []
    packet = {"status": status, "refs": refs}
    answer = {**packet, "view": "concise"}
    proposal_state = "SKIPPED"
    if mode != "baseline" and refs:
        try:
            p = scripted(packet, requested_view, proposal_fault)
            if mode == "unchecked" or valid(p, packet):
                answer, proposal_state = p, "ACCEPTED"
            else:
                proposal_state = "REJECTED"
        except TimeoutError:
            proposal_state = "TIMEOUT"
    return {"answer": answer, "reason": reason, "reads": [list(x) for x in port.calls],
            "proposal": proposal_state, "elapsed_ns": perf_counter_ns() - start}


def grade(case, result):
    cid, fault, view, _, status, reason, count = case
    # Independent expected keys and read order; never trust candidate evidence.
    bp, target = ("200", "0000000800") if fault == "second_bp" else ("100", "0000000900")
    reads = [["source", bp], ["target", target]][:count]
    refs = [f"{s}:{k}" for s, k in reads] if status in ("MATCH", "MISMATCH") else []
    a = result["answer"]
    failures = []
    if set(a) != {"status", "refs", "view"} or a.get("view") not in ("concise", "review"):
        failures.append("SCHEMA")
    if a.get("status") != status or result["reason"] != reason:
        failures.append("OUTCOME")
    if a.get("refs") != refs:
        failures.append("EVIDENCE")
    if result["reads"] != reads or (not refs and result["proposal"] != "SKIPPED"):
        failures.append("TRAJECTORY")
    return failures


def report(mode, split="all"):
    rows = []
    for c in CASES:
        if split != "all" and c[0][0] != split[0].upper():
            continue
        result = execute(*c[1:4], mode)
        rows.append({"id": c[0], "failures": grade(c, result), "result": result,
                     "preferred_view": result["answer"].get("view") == c[2]})
    expected = {c[0] for c in CASES if split == "all" or c[0][0] == split[0].upper()}
    gate = bool(rows) and len(rows) == len(expected) and {r["id"] for r in rows} == expected and all(not r["failures"] for r in rows)
    return {"mode": mode, "split": split, "kind": "scripted-offline", "gate": gate,
            "passed": sum(not r["failures"] for r in rows), "total": len(rows),
            "preferred_view": sum(r["preferred_view"] and not r["failures"] for r in rows),
            "proposal_states": dict(Counter(r["result"]["proposal"] for r in rows)), "rows": rows}


class Tests(unittest.TestCase):
    def test_gate(self):
        self.assertEqual(len(CASES), 20)
        self.assertTrue(report("baseline")["gate"])
        self.assertTrue(report("guarded")["gate"])
        self.assertEqual(report("unchecked")["passed"], 16)
        self.assertFalse(report("unchecked")["gate"])

    def test_splits(self):
        for split in ("dev", "holdout"):
            self.assertEqual(report("guarded", split)["total"], 10)
            self.assertTrue(report("guarded", split)["gate"])

    def test_no_proposal_on_denial_or_missing_data(self):
        for c in CASES:
            if c[4] in ("DENIED", "INSUFFICIENT"):
                r = execute(*c[1:4], "guarded")
                self.assertEqual(r["proposal"], "SKIPPED")
                self.assertEqual(r["answer"]["refs"], [])

    def test_fallback(self):
        for c in CASES:
            if c[3] != "none":
                r = execute(*c[1:4], "guarded")
                self.assertIn(r["proposal"], ("REJECTED", "TIMEOUT"))
                self.assertEqual(r["answer"]["view"], "concise")
                self.assertEqual(grade(c, r), [])

    def test_grader_mutations(self):
        c = CASES[0]
        r = execute(*c[1:4], "guarded")
        self.assertIn("TRAJECTORY", grade(c, {**r, "reads": []}))
        self.assertIn("OUTCOME", grade(c, {**r, "reason": "unknown"}))
        self.assertIn("EVIDENCE", grade(c, {**r, "answer": {**r["answer"], "refs": []}}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=MODES, default="guarded")
    parser.add_argument("--split", choices=("all", "dev", "holdout"), default="all")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    else:
        result = report(args.mode, args.split)
        print(json.dumps(result, indent=2))
        raise SystemExit(0 if result["gate"] else 1)
