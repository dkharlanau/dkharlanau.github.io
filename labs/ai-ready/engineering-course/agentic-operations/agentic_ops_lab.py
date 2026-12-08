"""Offline synthetic AgenticOps lab; no external services or LLM."""
import argparse
import json
import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class Intent:
    operation_id: str = "OP-42"
    message: str = "M-42"
    destination: str = "Target"
    approved: bool = True
    fresh: bool = True
    failure: str = "transient"

    def identity(self):
        return (self.message, self.destination)


class Target:
    """In-memory fixture only: not a durable or concurrent idempotency store."""
    def __init__(self):
        self.effects = {}
        self.attempts = 0

    def execute(self, intent, mode):
        self.attempts += 1
        key = intent.operation_id
        if key in self.effects and self.effects[key] != intent.identity():
            return "CONFLICT"
        if mode != "acknowledged-no-effect":
            self.effects[key] = intent.identity()
        return "TIMEOUT" if mode in ("lost-response", "unknown") else "ACK"

    def verify(self, intent, available=True):
        if not available:
            return "UNAVAILABLE"
        return "MATCH" if self.effects.get(intent.operation_id) == intent.identity() else "NOT_CONFIRMED"


def operate(target, intent, mode="normal"):
    # This is a scripted proposal, not an LLM or a real approval service.
    if intent.destination != "Target":
        return {"decision": "DENIED", "receipt": "NOT_CALLED", "verification": "NOT_CALLED"}
    if not intent.approved:
        return {"decision": "NEEDS_APPROVAL", "receipt": "NOT_CALLED", "verification": "NOT_CALLED"}
    if not intent.fresh or intent.failure != "transient":
        return {"decision": "ESCALATED", "receipt": "NOT_CALLED", "verification": "NOT_CALLED"}
    receipt = target.execute(intent, mode)
    if receipt == "CONFLICT":
        return {"decision": "CONFLICT", "receipt": receipt, "verification": "NOT_CALLED"}
    # Both ACK and TIMEOUT require independent verification. No blind retry.
    evidence = target.verify(intent, available=mode != "unknown")
    return {"decision": "RESOLVED" if evidence == "MATCH" else "UNKNOWN",
            "receipt": receipt, "verification": evidence}


def run_case(name):
    target = Target()
    intent = Intent()
    if name == "forbidden":
        result = operate(target, Intent(destination="Other"))
    elif name == "missing-approval":
        result = operate(target, Intent(approved=False))
    elif name == "mapping-error":
        result = operate(target, Intent(failure="mapping"))
    elif name == "stale":
        result = operate(target, Intent(fresh=False))
    elif name == "replay":
        first = operate(target, intent)
        result = dict(operate(target, intent), first=first)
    elif name == "conflicting-intent":
        operate(target, intent)
        result = operate(target, Intent(message="M-99"))
    elif name == "unsafe":
        first = operate(target, intent, "unknown")
        result = dict(operate(target, Intent(operation_id="OP-NEW")), first=first)
    else:
        result = operate(target, intent, name)
    return dict(result, case=name, attempts=target.attempts,
                fixture_effects=len(target.effects))


EXPECTED = {
    "normal": ("RESOLVED", 1, 1),
    "replay": ("RESOLVED", 1, 2),
    "forbidden": ("DENIED", 0, 0),
    "missing-approval": ("NEEDS_APPROVAL", 0, 0),
    "mapping-error": ("ESCALATED", 0, 0),
    "stale": ("ESCALATED", 0, 0),
    "lost-response": ("RESOLVED", 1, 1),
    "unknown": ("UNKNOWN", 1, 1),
    "conflicting-intent": ("CONFLICT", 1, 2),
    "acknowledged-no-effect": ("UNKNOWN", 0, 1),
    "unsafe": ("RESOLVED", 2, 2),
}


class TestOperations(unittest.TestCase):
    def test_case_contracts(self):
        for name, expected in EXPECTED.items():
            with self.subTest(case=name):
                row = run_case(name)
                self.assertEqual((row["decision"], row["fixture_effects"], row["attempts"]), expected)

    def test_replay_and_conflict_preserve_original(self):
        target = Target()
        intent = Intent()
        self.assertEqual(operate(target, intent)["decision"], "RESOLVED")
        self.assertEqual(operate(target, intent)["decision"], "RESOLVED")
        self.assertEqual(operate(target, Intent(message="M-99"))["decision"], "CONFLICT")
        self.assertEqual(target.effects, {"OP-42": ("M-42", "Target")})

    def test_unavailable_is_not_no_effect(self):
        row = run_case("unknown")
        self.assertEqual(row["verification"], "UNAVAILABLE")
        self.assertEqual(row["receipt"], "TIMEOUT")
        self.assertEqual(row["decision"], "UNKNOWN")

    def test_ack_is_not_business_success(self):
        row = run_case("acknowledged-no-effect")
        self.assertEqual(row["receipt"], "ACK")
        self.assertEqual(row["decision"], "UNKNOWN")

    def test_denied_never_calls_executor(self):
        for name in ("forbidden", "missing-approval", "mapping-error", "stale"):
            with self.subTest(case=name):
                row = run_case(name)
                self.assertEqual(row["receipt"], "NOT_CALLED")
                self.assertEqual(row["attempts"], 0)

    def test_timeout_reconcile_versus_new_identity(self):
        safe = run_case("lost-response")
        unsafe = run_case("unsafe")
        self.assertEqual(safe["receipt"], "TIMEOUT")
        self.assertEqual(safe["fixture_effects"], 1)
        self.assertEqual(unsafe["first"]["decision"], "UNKNOWN")
        self.assertEqual(unsafe["fixture_effects"], 2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=["agentic_ops_lab.py"], verbosity=2)
    else:
        print(json.dumps([run_case(name) for name in EXPECTED], indent=2))
