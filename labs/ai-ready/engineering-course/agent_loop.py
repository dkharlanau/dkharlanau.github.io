"""Bounded read-only triage: scripted planners and optional local Ollama.
All records, costs and policies are synthetic; no SAP or cloud access.
"""
import argparse
import json
import time
import unittest
import urllib.request
from copy import deepcopy

# source, target, queue state; None means missing evidence, not a mismatch.
RECORDS = {"100": ("1", "0", "FAILED"), "200": ("A", "A", "PENDING"),
           "300": (None, "1", "FAILED"), "400": ("1", None, "PENDING"),
           "500": ("1", None, "FAILED"), "600": ("1", None, None),
           "700": ("1", "0", "FAILED")}
ALLOWED = set(RECORDS) - {"700"}
TOOLS = {"source": 0, "target": 1, "queue": 2}
EXPECTED = {"100": "MISMATCH", "200": "MATCH", "300": "INSUFFICIENT",
            "400": "PENDING", "500": "QUEUE_FAILED", "600": "INSUFFICIENT",
            "700": "DENIED"}


def conclusion(e):
    if "source" not in e:
        return None
    if e["source"] is None:
        return "INSUFFICIENT"
    if "target" not in e:
        return None
    if e["target"] is not None:
        return "MATCH" if e["source"] == e["target"] else "MISMATCH"
    if "queue" not in e:
        return None
    return {"PENDING": "PENDING", "FAILED": "QUEUE_FAILED"}.get(e["queue"], "INSUFFICIENT")


def adaptive(view, remaining):
    e = view["evidence"]
    name = "finish" if conclusion(e) is not None else next(k for k in TOOLS if k not in e)
    return {"name": name, "bp": view["bp"]}


def fixed(view, remaining):
    name = next((k for k in TOOLS if k not in view["evidence"]), "finish")
    return {"name": name, "bp": view["bp"]}


def local_planner(model):
    def propose(view, remaining):
        payload = {"model": model, "stream": False, "format": "json", "messages": [
            {"role": "system", "content": "Choose one action as JSON {name,bp}. Names: source,target,queue,finish. Read source first; stop if missing. Read target next; if missing, read queue. Finish only with sufficient observations. Never change bp."},
            {"role": "user", "content": json.dumps(view)}]}
        req = urllib.request.Request("http://127.0.0.1:11434/api/chat", data=json.dumps(payload).encode(),
                                     headers={"Content-Type": "application/json"})
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(req, timeout=min(remaining, 30)) as response:
            raw = response.read(65537)
        if len(raw) > 65536:
            raise ValueError("response limit")
        return json.loads(json.loads(raw)["message"]["content"])
    return propose


def run(bp, planner=adaptive, *, max_steps=4, max_reads=3, seconds=2,
        fail_tool=None, clock=time.monotonic):
    if max_steps < 1 or max_reads < 0 or seconds <= 0:
        raise ValueError("invalid budget")
    start = clock()
    e, trace = {}, []
    steps = reads = 0

    def result(status):
        return {"bp": bp, "status": status, "steps": steps, "reads": reads,
                "evidence": e, "trace": trace}

    if bp not in ALLOWED:
        return result("DENIED")
    while steps < max_steps:
        remaining = seconds - (clock() - start)
        if remaining <= 0:
            return result("TIME_BUDGET")
        steps += 1
        try:
            a = planner(deepcopy({"bp": bp, "evidence": e}), remaining)
        except (OSError, ValueError, KeyError, TypeError):
            trace.append({"event": "planner_error"})
            return result("PLANNER_ERROR")
        if clock() - start >= seconds:
            trace.append({"event": "late_proposal"})
            return result("TIME_BUDGET")
        if (not isinstance(a, dict) or set(a) != {"name", "bp"} or a["bp"] != bp
                or not isinstance(a["name"], str) or a["name"] not in {*TOOLS, "finish"}):
            trace.append({"event": "blocked_proposal"})
            return result("INVALID_ACTION")
        name = a["name"]
        if name == "finish":
            status = conclusion(e)
            trace.append({"event": "finish", "accepted": status is not None})
            return result(status if status is not None else "PREMATURE_FINISH")
        if name in e:
            trace.append({"event": "repeat_blocked", "tool": name})
            return result("NO_PROGRESS")
        if reads >= max_reads:
            return result("READ_BUDGET")
        reads += 1
        if name == fail_tool:
            trace.append({"event": "tool_error", "tool": name})
            return result("TOOL_ERROR")
        e[name] = RECORDS[bp][TOOLS[name]]
        trace.append({"event": "read", "tool": name})
    return result("STEP_BUDGET")


def compare():
    rows = []
    for name, planner in (("fixed", fixed), ("conditional", adaptive)):
        results = [run(bp, planner) for bp in EXPECTED]
        rows.append({"mode": name, "accepted": sum(r["status"] == EXPECTED[r["bp"]] for r in results),
                     "total": len(results), "reads": sum(r["reads"] for r in results),
                     "steps": sum(r["steps"] for r in results), "cases": results})
    return rows


class Tests(unittest.TestCase):
    def test_comparison(self):
        a, b = compare()
        self.assertEqual((a["accepted"], b["accepted"]), (7, 7))
        self.assertEqual((a["reads"], b["reads"]), (18, 14))
        self.assertEqual((a["steps"], b["steps"]), (24, 20))

    def test_early_finish(self):
        r = run("100", lambda v, t: {"name": "finish", "bp": v["bp"]})
        self.assertEqual((r["status"], r["reads"]), ("PREMATURE_FINISH", 0))

    def test_scope_and_schema(self):
        for a in ({"name": "source", "bp": "700"}, {"name": "write", "bp": "100"},
                  {"name": [], "bp": "100"}, {"name": "source", "bp": "100", "role": "admin"}):
            r = run("100", lambda v, t: a)
            self.assertEqual((r["status"], r["reads"]), ("INVALID_ACTION", 0))
        self.assertEqual(run("700")["steps"], 0)

    def test_repeat(self):
        r = run("100", lambda v, t: {"name": "source", "bp": v["bp"]})
        self.assertEqual((r["status"], r["reads"]), ("NO_PROGRESS", 1))

    def test_budgets(self):
        self.assertEqual(run("100", max_steps=1)["status"], "STEP_BUDGET")
        self.assertEqual(run("100", max_reads=1)["status"], "READ_BUDGET")
        ticks = iter([0, 0, 3])
        r = run("100", clock=lambda: next(ticks))
        self.assertEqual((r["status"], r["reads"]), ("TIME_BUDGET", 0))

    def test_error_not_missing(self):
        r = run("100", fail_tool="source")
        self.assertEqual((r["status"], r["evidence"]), ("TOOL_ERROR", {}))
        def broken(v, t):
            raise ValueError("bad JSON")
        self.assertEqual(run("100", broken)["status"], "PLANNER_ERROR")

    def test_planner_cannot_forge_evidence(self):
        def forge(v, t):
            v["evidence"].update(source="X", target="X")
            return {"name": "finish", "bp": v["bp"]}
        r = run("100", forge)
        self.assertEqual((r["status"], r["evidence"]), ("PREMATURE_FINISH", {}))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--self-test", action="store_true")
    p.add_argument("--ollama", metavar="MODEL")
    args = p.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    elif args.ollama:
        print(json.dumps([run(bp, local_planner(args.ollama), seconds=60) for bp in EXPECTED], indent=2))
    else:
        print(json.dumps(compare(), indent=2))
