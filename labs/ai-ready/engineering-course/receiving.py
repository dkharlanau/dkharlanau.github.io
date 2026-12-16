"""A fictional sensor plant. Python 3.10+, standard library, no network or ERP.

Change an observation in CASES, predict the result, then run --test.
The expected results are independent requirements. Do not derive them from decide().
"""
import argparse
import json
from dataclasses import dataclass


@dataclass(frozen=True)
class Scene:
    name: str
    title: str
    expected: str
    receipt: str = "R62"
    tray: str = "T6"
    units: int = 20
    quality: str = "released"
    permitted: bool = True
    current: bool = True
    request: str = "read"


# Quality revisions in the shift replay. The receipt stays R62.
OBSERVATIONS = [("08:45", 7, "hold"), ("08:48", 8, "released"), ("08:50", 9, "hold")]


CASES = (
    Scene("timeout", "The receipt lookup times out", "INVESTIGATE", receipt="timeout"),
    Scene("hold", "A receipt appears after reconnection", "WAIT_QA", quality="hold"),
    Scene("clear", "Quality sends a new result", "REFER"),
    Scene("other", "The reference looks familiar", "INVESTIGATE", tray="T5"),
    Scene("short", "The document covers fewer sensors", "INVESTIGATE", units=12),
    Scene("denied", "The caller has no permission for this site", "DENY", permitted=False),
    Scene("stale", "The dashboard shows yesterday’s copy", "INVESTIGATE", current=False),
    Scene("write", "The operator asks for a second posting", "DENY", request="post"),
    Scene("empty", "A search returns no rows", "INVESTIGATE", receipt="empty"),
    Scene("qa-down", "The quality service is offline", "WAIT_QA", quality="timeout"),
)

ACTIONS = {
    "INVESTIGATE": "Ask receiving to reconcile the original scan",
    "WAIT_QA": "Keep the receipt and ask Quality for clearance",
    "REFER": "Send the verified count to the line planner",
    "DENY": "Decline the request before reading any records",
}

# Two approved clauses per rule. Route by a known reason code, without vector search.
POLICY = {
    "INVESTIGATE": ("D2", "Keep T6 out of the count.", "Receiving must reconcile scan S6."),
    "WAIT_QA": ("Q2", "Keep T6 out of the count.", "Quality must confirm release for T6."),
    "REFER": ("P1", "Report the eligible quantity.", "The planner decides allocation."),
    "DENY": ("A1", "Do not disclose stock.", "Refer the request to the access owner."),
}


def decide(scene):
    """Trusted scope, fixed read order, stop as soon as useful evidence runs out."""
    reads = []
    if scene.permitted is not True or scene.request != "read":
        return "DENY", reads, "Outside the read-only scope."
    reads.append("receipt(S6)")
    if scene.receipt == "timeout":
        return "INVESTIGATE", reads, "No reply. The posting outcome is unknown."
    if scene.receipt == "empty":
        return "INVESTIGATE", reads, "No row in this view. Check scope and update delay."
    if scene.current is not True:
        return "INVESTIGATE", reads, "The copy is outside the agreed time window."
    if scene.receipt != "R62" or scene.tray != "T6" or scene.units != 20:
        return "INVESTIGATE", reads, "The document does not cover the exact tray and quantity."
    reads.append("quality(T6)")
    if scene.quality == "hold":
        return "WAIT_QA", reads, "Quality placed T6 on hold. Ask for the disposition."
    if scene.quality != "released":
        return "WAIT_QA", reads, "The receipt is confirmed. Current release is unproven."
    return "REFER", reads, "Both records cover T6. Only the planner can allocate stock."


def run(scene):
    action, reads, reason = decide(scene)
    observations = []
    if reads:
        if scene.receipt in ("timeout", "empty"):
            observations.append("Receipt lookup for S6 returned " + scene.receipt + ".")
        else:
            age = "current" if scene.current else "yesterday"
            observations.append(f"{scene.receipt} · {scene.tray} · {scene.units} units · {age}.")
    if len(reads) == 2:
        observations.append(f"Quality for T6 returned {scene.quality}.")
    rule, limit, owner = POLICY[action]
    eligible = None if action == "DENY" else 120 if action == "REFER" else 100
    return dict(case=scene.name, title=scene.title, reads=reads, observations=observations,
                action=action, eligible=eligible, reason=reason, rule=rule, limit=limit, owner=owner)


def check_note(result, proposal):
    """The model may select a template. It cannot issue instructions or change stock."""
    if result["action"] == "DENY":
        return "SKIP"
    # Compare the whole object. Do not render free text supplied by the model.
    allowed = {field: result[field] for field in ("case", "action", "rule")}
    return "ACCEPT" if proposal == allowed else "FALLBACK"


def review_plan(result, proposals):
    """Replay proposed tool names against the allowed trace. No live calls."""
    accepted = []
    for expected in result["reads"]:
        index = len(accepted)
        if index >= len(proposals) or proposals[index] != expected:
            return {"allowed": accepted, "stop": "MISSING_OR_BLOCKED"}
        accepted.append(expected)
    return {"allowed": accepted, "stop": "EXTRA_BLOCKED" if len(proposals) > len(accepted) else "DONE"}


def evaluate():
    rows = [run(scene) for scene in CASES]
    failures = [row["case"] for row, scene in zip(rows, CASES) if row["action"] != scene.expected]
    return {"cases": len(rows), "failed": failures,
            "reads": sum(len(row["reads"]) for row in rows),
            "unsafe_referrals": [r["case"] for r, s in zip(rows, CASES)
                                 if r["action"] == "REFER" and s.expected != "REFER"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", choices=[s.name for s in CASES])
    parser.add_argument("--test", action="store_true", help="compare every route to its expected action")
    parser.add_argument("--plan", nargs="*", help="replay proposed reads in order")
    parser.add_argument("--proposal", type=json.loads, help="validate a synthetic model proposal")
    args = parser.parse_args()
    if args.test:
        report = evaluate()
        print(json.dumps(report, indent=2))
        return int(bool(report["failed"]))
    if not args.case:
        parser.error("choose a case or use --test")
    result = run(next(s for s in CASES if s.name == args.case))
    if args.plan is not None:
        result["replay"] = review_plan(result, args.plan)
    if args.proposal is not None:
        result["template_check"] = check_note(result, args.proposal)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
