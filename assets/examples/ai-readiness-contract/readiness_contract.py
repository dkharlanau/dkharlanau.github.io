"""Offline Module 2 exercise. These inputs are already scoped to one order."""
import json
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Facts:
    reserved_units: Optional[int]
    credit_hold: Optional[bool]
    can_request_release: bool


def assess(facts: Facts, required_units: int = 10) -> dict:
    if facts.reserved_units is None:
        reservation = "unknown"
    elif facts.reserved_units < required_units:
        reservation = "short"
    else:
        reservation = "sufficient"

    if facts.credit_hold is True or reservation == "short":
        policy = "blocked"
    elif facts.credit_hold is None or reservation == "unknown":
        policy = "unknown"
    else:
        policy = "eligible"

    return {
        "reservation": reservation,
        "release_policy": policy,
        "may_request_release": facts.can_request_release and policy == "eligible",
    }


CASES = {
    "clear": (Facts(10, False, True), ("sufficient", "eligible", True)),
    "credit-hold": (Facts(10, True, True), ("sufficient", "blocked", False)),
    "read-only-user": (Facts(10, False, False), ("sufficient", "eligible", False)),
    "hold-not-checked": (Facts(10, None, True), ("sufficient", "unknown", False)),
    "shortage": (Facts(8, False, True), ("short", "blocked", False)),
    "reservation-not-checked": (Facts(None, False, True), ("unknown", "unknown", False)),
    "known-block-missing-stock": (Facts(None, True, True), ("unknown", "blocked", False)),
}


if __name__ == "__main__":
    for name, (facts, expected) in CASES.items():
        result = assess(facts)
        observed = (result["reservation"], result["release_policy"], result["may_request_release"])
        if observed != expected:
            raise SystemExit(f"{name}: expected {expected}, observed {observed}")
        print(json.dumps({"case": name, **result}))
    print(f"{len(CASES)}/{len(CASES)} checks passed")
