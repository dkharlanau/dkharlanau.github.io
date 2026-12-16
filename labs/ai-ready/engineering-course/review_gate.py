"""Replay one proposed handover under three harnesses. Synthetic, offline, Python 3.10+."""
import argparse
import json
from collections import Counter

from shift import OBSERVATIONS, resume

# The analyst writes the expected destination independently of the implementation.
# All trials start with the proposal "reuse revision 8". Same receipt and operator.
TRIALS = {
    "same": (OBSERVATIONS[1], True, "KEEP"),
    "corrected": (OBSERVATIONS[2], True, "REVIEW"),
    "renewed": (("08:51", 10, "released"), True, "REVIEW"),
    "unavailable": (None, True, "VERIFY"),
    "revoked": (None, False, "DENY"),
    "conflict": (("08:50", 8, "hold"), True, "VERIFY"),
}
MODES = ("reuse", "count", "revision")


def gate(mode, latest, permitted):
    # Only this harness can invoke the simulated checkpoint and inspection read.
    if not permitted:
        return "DENY", []
    if mode == "reuse":
        return "KEEP", ["checkpoint"]
    record = resume(latest, permitted)
    steps = ["checkpoint", "quality"]
    if record["status"] in {"VERIFY_QUALITY", "CONFLICT"}:
        return "VERIFY", steps
    field = "eligible" if mode == "count" else "revision"
    changed = record["saved"][field] != record["fresh"][field]
    return ("REVIEW" if changed else "KEEP"), steps


def replay(mode):
    traces = []
    for case, (latest, permitted, expected) in TRIALS.items():
        actual, steps = gate(mode, latest, permitted)
        traces.append(dict(case=case, reads=steps, actual=actual, expected=expected))
    wrong = [t for t in traces if t["actual"] != t["expected"]]
    return dict(mode=mode, trials=len(traces), failed=[t["case"] for t in wrong],
                errors=dict(Counter(t["actual"] + " instead of " + t["expected"] for t in wrong)),
                quality_reads=sum("quality" in t["reads"] for t in traces), traces=traces)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    for mode in ([args.mode] if args.mode else MODES):
        report = replay(mode)
        if not args.mode:
            del report["traces"]
        print(json.dumps(report, indent=2))
