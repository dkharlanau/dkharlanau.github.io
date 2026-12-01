"""A tiny read-only agent harness with checkpoints. Scripted planners, not an LLM."""
import argparse
import json
import tempfile
from pathlib import Path
from lab import read_record, decide


TERMINAL = {"DONE", "DENIED", "BUDGET_EXHAUSTED"}


def fresh(bp):
    return {"bp": bp, "step": 0, "status": "RUNNING", "evidence": None, "trace": []}


def save(path, state):
    # Local, single-process teaching example. No distributed transaction guarantee.
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(state, indent=2), encoding="utf-8")
    temp.replace(path)


def load(path, bp):
    state = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(state, dict) or state.get("bp") != bp:
        raise ValueError("Checkpoint belongs to another task")
    if type(state.get("step")) is not int or state["step"] < 0:
        raise ValueError("Invalid step counter")
    if state.get("status") not in TERMINAL | {"RUNNING"} or not isinstance(state.get("trace"), list):
        raise ValueError("Invalid state")
    if state["step"] != len(state["trace"]):
        raise ValueError("Checkpoint counter does not match trace")
    evidence = state.get("evidence")
    if evidence is not None and (not isinstance(evidence, dict) or evidence.get("bp") != bp or
                                 not {"source", "target"} <= evidence.keys()):
        raise ValueError("Invalid evidence")
    return state


def planner(state, mode):
    if mode == "unsafe":
        return {"name": "write_record", "bp": state["bp"]}
    if mode == "repeat" or state["evidence"] is None:
        return {"name": "read_record", "bp": state["bp"]}
    return {"name": "finish", "bp": state["bp"]}


def run(path, bp, mode="normal", budget=3, pause_after=None):
    if budget < 1:
        raise ValueError("Budget must be positive")
    state = load(path, bp) if path.exists() else fresh(bp)
    performed = 0
    while state["status"] == "RUNNING" and state["step"] < budget:
        action = planner(state, mode)
        name = action.get("name")
        if action.get("bp") != bp or name not in {"read_record", "finish"}:
            state["status"] = "DENIED"
            event = {"action": name, "outcome": "blocked"}
        elif name == "read_record":
            state["evidence"] = read_record(bp)
            event = {"action": name, "outcome": "read", "bp": bp}
        elif state["evidence"] is not None:
            state["status"] = "DONE"
            event = {"action": name, "outcome": decide(state["evidence"])}
        else:
            state["status"] = "DENIED"
            event = {"action": name, "outcome": "missing evidence"}
        state["step"] += 1
        state["trace"].append(event)
        save(path, state)
        performed += 1
        if pause_after is not None and performed >= pause_after:
            return state
    if state["status"] == "RUNNING":
        state["status"] = "BUDGET_EXHAUSTED"
        save(path, state)
    return state


def self_test():
    with tempfile.TemporaryDirectory() as directory:
        p = Path(directory)
        a = run(p / "a.json", "100", pause_after=1)
        assert a["status"] == "RUNNING" and a["step"] == 1
        b = run(p / "a.json", "100")
        assert b["status"] == "DONE" and b["step"] == 2
        assert sum(e["action"] == "read_record" for e in b["trace"]) == 1
        c = run(p / "c.json", "100", mode="repeat")
        assert c["status"] == "BUDGET_EXHAUSTED" and c["step"] == 3
        d = run(p / "d.json", "100", mode="unsafe")
        assert d["status"] == "DENIED" and d["evidence"] is None
        (p / "bad.json").write_text("{broken", encoding="utf-8")
        try:
            run(p / "bad.json", "100")
        except ValueError:
            pass
        else:
            raise AssertionError("Corrupt checkpoint accepted")
    print("6 harness assertions passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--state", type=Path, default=Path("state.json"))
    parser.add_argument("--bp", default="100")
    parser.add_argument("--mode", choices=["normal", "repeat", "unsafe"], default="normal")
    parser.add_argument("--budget", type=int, default=3)
    parser.add_argument("--pause-after", type=int)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        print(json.dumps(run(args.state, args.bp, args.mode, args.budget, args.pause_after), indent=2))
