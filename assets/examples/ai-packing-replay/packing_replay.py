"""Replay a read-only packing check against saved records. Standard library only."""
import argparse
import json
from pathlib import Path


def replay(case):
    """Return the decision and the checks that actually ran, without writing."""
    trace = []
    order_id = case.get("confirmed_order")

    def result(status, reason):
        return {"status": status, "reason": reason, "trace": trace}

    if not order_id:
        return result("needs_order", "ask_for_confirmed_reference")

    request = case.get("request", {})
    if request.get("tool") != "check_order":
        return result("blocked", "tool_not_allowed")
    if request.get("order") != order_id:
        return result("blocked", "order_reference_mismatch")
    trace.append({"check": "tool_gate", "result": "allowed"})

    order = case["order"]
    if order["ref"] != order_id:
        return result("unverified", "order_record_mismatch")
    trace.append({"check": "order", "result": "found", "source": order["source"]})

    reservation = case["reservation"]
    read = reservation["read"]
    step = {"check": "reservation", "result": read}
    trace.append(step)
    if read == "denied":
        return result("unverified", "reservation_not_permitted")
    if read == "timeout":
        return result("unverified", "reservation_read_timed_out")
    if read != "found":
        return result("unverified", "reservation_record_missing")
    if reservation["ref"] != order_id:
        return result("unverified", "reservation_reference_mismatch")
    step["source"] = reservation["source"]
    step["age_minutes"] = reservation["age_minutes"]
    if step["age_minutes"] > case["max_age_minutes"]:
        step["result"] = "stale"
        return result("unverified", "reservation_is_stale")

    trace.append({"check": "packing_rule", "result": "applied"})
    if reservation["quantity"] >= order["quantity"]:
        return result("ready", "full_order_reserved")
    return result("hold", "reservation_below_order_quantity")


def summarize(actual):
    """The decision plus which checks and source reads actually ran."""
    return {
        "status": actual["status"],
        "reason": actual["reason"],
        "checks": [step["check"] for step in actual["trace"]],
        "sources": [step["source"] for step in actual["trace"] if "source" in step],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", help="Case from packing-cases.json")
    parser.add_argument("--verify", action="store_true", help="Check against the separate answer key")
    args = parser.parse_args()
    if bool(args.case) == args.verify:
        parser.error("choose one of --case or --verify")
    here = Path(__file__).parent
    cases = json.loads((here / "packing-cases.json").read_text(encoding="utf-8"))
    if args.case:
        if args.case not in cases:
            parser.error(f"unknown case: {args.case}")
        print(json.dumps(replay(cases[args.case]), indent=2))
        return 0
    expected = json.loads((here / "expected-outcomes.json").read_text(encoding="utf-8"))
    if set(cases) != set(expected):
        parser.error("case/answer-key coverage mismatch")
    errors = []
    for case_id, case in cases.items():
        actual = replay(case)
        key = expected[case_id]
        summary = summarize(actual)
        if summary != key:
            errors.append(case_id)
        print(f"{case_id}: {summary['status']} ({summary['reason']})")
    print(f"{len(cases) - len(errors)}/{len(cases)} cases match the independent answer key.")
    if errors:
        print("Mismatches:", ", ".join(errors))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
