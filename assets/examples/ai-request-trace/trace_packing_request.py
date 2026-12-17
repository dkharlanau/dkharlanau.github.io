"""Show how one request connects its stages. No model, API, or exporter runs."""
import argparse
import json
from uuid import uuid4


def replay(case):
    statuses = {
        "complete": ("found", "found", "reservation_confirmed"),
        "tool-timeout": ("found", "timeout", "reservation_unverified"),
        "no-evidence": ("empty", "not_run", "reservation_unverified"),
    }
    evidence, tool, outcome = statuses[case]
    trace_id = uuid4().hex
    request_span = uuid4().hex[:16]

    yield {
        "trace_id": trace_id, "span_id": request_span, "parent_span_id": None,
        "step": "packing.request", "result": outcome, "revision": "practice-v1",
    }
    steps = [("evidence.search", evidence)]
    if evidence == "found":
        steps.extend([("model.plan", "stubbed_selection"), ("reservation.read", tool)])
    steps.append(("response.route", outcome))
    for name, result in steps:
        yield {
            "trace_id": trace_id, "span_id": uuid4().hex[:16],
            "parent_span_id": request_span, "step": name,
            "result": result, "revision": "practice-v1",
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=["complete", "tool-timeout", "no-evidence"], required=True)
    args = parser.parse_args()
    for entry in replay(args.case):
        print(json.dumps(entry))


if __name__ == "__main__":
    main()
