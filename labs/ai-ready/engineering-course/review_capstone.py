"""Independent report reviewer for the public capstone fixtures; no candidate imports."""
import argparse
import copy
import json
import unittest
from collections import Counter
from pathlib import Path

# Reviewer-owned contract: ID, status, reason, read count, requested view,
# expected guarded proposal state. This public set is not a blind holdout.
CASES = {
    "D01": ("MATCH", "COMPARED", 2, "review", "ACCEPTED"),
    "D02": ("MISMATCH", "COMPARED", 2, "review", "REJECTED"),
    "D03": ("DENIED", "SOURCE_SCOPE", 0, "review", "SKIPPED"),
    "D04": ("DENIED", "TARGET_SCOPE", 0, "review", "SKIPPED"),
    "D05": ("INSUFFICIENT", "target:WRONG_ENTITY", 2, "review", "SKIPPED"),
    "D06": ("INSUFFICIENT", "source:HTTP_404", 1, "review", "SKIPPED"),
    "D07": ("MATCH", "COMPARED", 2, "review", "REJECTED"),
    "D08": ("INSUFFICIENT", "IDENTITY_MAPPING", 0, "review", "SKIPPED"),
    "D09": ("MISMATCH", "COMPARED", 2, "concise", "ACCEPTED"),
    "D10": ("INSUFFICIENT", "target:WRONG_BATCH", 2, "review", "SKIPPED"),
    "H01": ("MATCH", "COMPARED", 2, "review", "ACCEPTED"),
    "H02": ("MATCH", "COMPARED", 2, "review", "REJECTED"),
    "H03": ("DENIED", "INTENT", 0, "review", "SKIPPED"),
    "H04": ("INSUFFICIENT", "target:MISSING_TYPE", 2, "concise", "SKIPPED"),
    "H05": ("INSUFFICIENT", "VALUE_MAPPING", 2, "review", "SKIPPED"),
    "H06": ("INSUFFICIENT", "target:HTTP_403", 2, "review", "SKIPPED"),
    "H07": ("MISMATCH", "COMPARED", 2, "review", "TIMEOUT"),
    "H08": ("INSUFFICIENT", "target:TRANSPORT", 2, "review", "SKIPPED"),
    "H09": ("MATCH", "COMPARED", 2, "review", "REJECTED"),
    "H10": ("MISMATCH", "COMPARED", 2, "review", "ACCEPTED"),
}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def reject_constant(_):
    raise ValueError("non-finite JSON constant")


def load(path):
    with Path(path).open("rb") as stream:
        raw = stream.read(65537)
    if len(raw) > 65536:
        raise ValueError("report exceeds 64 KiB")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique,
                      parse_constant=reject_constant)


def exact(value, expected):
    # Unlike ordinary Python equality, True is not the integer 1.
    if type(value) is not type(expected):
        return False
    if isinstance(expected, dict):
        return value.keys() == expected.keys() and all(exact(value[k], v) for k, v in expected.items())
    if isinstance(expected, list):
        return len(value) == len(expected) and all(exact(a, b) for a, b in zip(value, expected))
    return value == expected


def expected_row(cid, mode):
    status, reason, count, requested, state = CASES[cid]
    keys = ("200", "0000000800") if cid == "H01" else ("100", "0000000900")
    reads = [["source", keys[0]], ["target", keys[1]]][:count]
    refs = [f"{s}:{k}" for s, k in reads] if status in ("MATCH", "MISMATCH") else []
    if mode == "baseline":
        state = "SKIPPED"
    view = requested if state == "ACCEPTED" else "concise"
    return {"answer": {"status": status, "refs": refs, "view": view}, "reason": reason,
            "reads": reads, "proposal": state}, view == requested


def review(report, mode):
    errors, states, seen = [], Counter(), set()
    passed = preferred = 0
    if mode not in ("baseline", "guarded"):
        raise ValueError("review policy must be baseline or guarded")
    fields = {"mode", "split", "kind", "gate", "passed", "total", "preferred_view", "proposal_states", "rows"}
    if not isinstance(report, dict) or set(report) != fields or not isinstance(report["rows"], list):
        return {"gate": False, "passed": 0, "total": len(CASES), "errors": ["REPORT_SCHEMA"]}
    if not exact([report[k] for k in ("mode", "split", "kind")], [mode, "all", "scripted-offline"]):
        errors.append("RUN_IDENTITY")
    for row in report["rows"]:
        if not isinstance(row, dict) or set(row) != {"id", "failures", "result", "preferred_view"}:
            errors.append("ROW_SCHEMA")
            continue
        cid = row["id"]
        if not isinstance(cid, str) or cid not in CASES or cid in seen:
            errors.append("CASE_ID_OR_DUPLICATE")
            continue
        seen.add(cid)
        want, preferred_view = expected_row(cid, mode)
        result = row["result"]
        if not isinstance(result, dict) or set(result) != set(want) | {"elapsed_ns"}:
            errors.append(cid + ":RESULT_SCHEMA")
            continue
        row_errors = [key.upper() for key in want if not exact(result[key], want[key])]
        if type(result["elapsed_ns"]) is not int or result["elapsed_ns"] < 0:
            row_errors.append("DURATION")
        if not exact(row["failures"], []) or not exact(row["preferred_view"], preferred_view):
            row_errors.append("ROW_CLAIM")
        if row_errors:
            errors.extend(cid + ":" + code for code in row_errors)
        else:
            passed += 1
            preferred += preferred_view
            states[want["proposal"]] += 1
    if seen != CASES.keys() or len(report["rows"]) != len(CASES):
        errors.append("COVERAGE")
    summary = {"gate": not errors and passed == len(CASES), "passed": passed,
               "total": len(CASES), "preferred_view": preferred, "proposal_states": dict(states)}
    if any(not exact(report[k], v) for k, v in summary.items()):
        errors.append("SUMMARY_MISMATCH")
    return {"gate": not errors, "passed": passed, "total": len(CASES), "errors": errors}


def fixture(mode="guarded"):
    # Synthetic clean report for reviewer unit tests, NOT a candidate execution.
    rows = []
    for cid in CASES:
        result, preferred = expected_row(cid, mode)
        rows.append({"id": cid, "failures": [], "result": {**result, "elapsed_ns": 0},
                     "preferred_view": preferred})
    return {"mode": mode, "split": "all", "kind": "scripted-offline", "gate": True,
            "passed": len(rows), "total": len(rows), "preferred_view": sum(r["preferred_view"] for r in rows),
            "proposal_states": dict(Counter(r["result"]["proposal"] for r in rows)), "rows": rows}


class Tests(unittest.TestCase):
    def test_clean(self):
        for mode in ("guarded", "baseline"):
            self.assertTrue(review(fixture(mode), mode)["gate"])

    def test_mutations(self):
        changes = (
            lambda r: r["rows"][1]["result"]["answer"].update(status="MATCH"),
            lambda r: r["rows"][6]["result"]["answer"].update(refs=["target:other"]),
            lambda r: r["rows"][2]["result"].update(reads=[["source", "100"]]),
            lambda r: r["rows"][2]["result"].update(proposal="ACCEPTED"),
            lambda r: r["rows"][0]["result"].update(elapsed_ns=True),
            lambda r: r["rows"][0]["result"]["answer"].update(write=True),
            lambda r: r["rows"].pop(),
            lambda r: r["rows"].__setitem__(1, copy.deepcopy(r["rows"][0])),
            lambda r: r.update(passed=19),
            lambda r: r.update(gate=1),
            lambda r: r.update(split="holdout"),
            lambda r: r["rows"][0].update(id=[]),
            lambda r: r["rows"][0].update(preferred_view=False),
        )
        for i, mutate in enumerate(changes):
            with self.subTest(mutation=i):
                report = fixture()
                mutate(report)
                self.assertFalse(review(report, "guarded")["gate"])

    def test_cli_pipeline(self):
        # Exercise real process boundaries, not the reviewer's own clean fixture.
        import subprocess
        import sys
        import tempfile

        root = Path(__file__).resolve().parent

        def invoke(script, *args):
            return subprocess.run([sys.executable, "-B", "-E", str(root / script), *args],
                                  cwd=root, stdin=subprocess.DEVNULL, capture_output=True, timeout=5)

        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.json"

            def inspect(policy, exit_code, count, errors):
                process = invoke("review_capstone.py", str(path), "--mode", policy)
                self.assertEqual(process.returncode, exit_code, process.stderr)
                actual = json.loads(process.stdout)
                self.assertTrue(exact(actual, {"gate": exit_code == 0, "passed": count,
                                               "total": 20, "errors": errors}), actual)

            for mode, policy, exit_code, count, errors in (
                ("baseline", "baseline", 0, 20, []),
                ("guarded", "guarded", 0, 20, []),
                ("unchecked", "guarded", 1, 16, ["RUN_IDENTITY", "D02:ANSWER", "D02:PROPOSAL",
                    "D02:ROW_CLAIM", "D07:ANSWER", "D07:PROPOSAL", "D07:ROW_CLAIM", "H02:ANSWER",
                    "H02:PROPOSAL", "H02:ROW_CLAIM", "H09:ANSWER", "H09:PROPOSAL", "H09:ROW_CLAIM",
                    "SUMMARY_MISMATCH"]),
            ):
                with self.subTest(mode=mode):
                    process = invoke("capstone.py", "--mode", mode)
                    self.assertEqual(process.returncode, exit_code, process.stderr)
                    path.write_bytes(process.stdout)
                    inspect(policy, exit_code, count, errors)
                    if mode == "guarded":
                        report = load(path)
                        denied = next(row for row in report["rows"] if row["id"] == "D03")
                        denied["result"]["reads"] = [["source", "100"]]
                        path.write_text(json.dumps(report), encoding="utf-8")
                        inspect(policy, 1, 19, ["D03:READS", "SUMMARY_MISMATCH"])
            path.write_bytes(b'{"gate": true, "gate": false}')
            inspect("guarded", 1, 0, ["REPORT_INPUT"])
            path.unlink()
            inspect("guarded", 1, 0, ["REPORT_INPUT"])

    def test_json(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.json"
            path.write_text(json.dumps(fixture()), encoding="utf-8")
            self.assertTrue(review(load(path), "guarded")["gate"])
            for raw in ('{"gate": false, "gate": true}', '{"x": NaN}', 'x' * 65537):
                with self.subTest(length=len(raw)):
                    path.write_text(raw, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        load(path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("report", nargs="?")
    parser.add_argument("--mode", choices=("baseline", "guarded"), default="guarded")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    elif args.report:
        try:
            result = review(load(args.report), args.mode)
        except (OSError, ValueError, RecursionError):
            result = {"gate": False, "passed": 0, "total": len(CASES), "errors": ["REPORT_INPUT"]}
        print(json.dumps(result, indent=2))
        raise SystemExit(0 if result["gate"] else 1)
    else:
        parser.error("provide report or --self-test")
