"""Synthetic trust-boundary lab. No network, real credentials, model or ERP writes."""
import argparse
import json
import unittest
from dataclasses import dataclass
from copy import deepcopy


@dataclass(frozen=True)
class Identity:
    name: str
    role: str
    scope: frozenset


ANALYST = Identity("analyst", "requester", frozenset({"100"}))
REVIEWER = Identity("reviewer", "approver", frozenset({"100"}))


class Gateway:
    """Trusted caller identity and clock are injected by the application, not the model."""
    def __init__(self):
        self.records = {"100": {"source": "1", "target": "0", "version": 1,
                                "private_note": "SYNTHETIC_PRIVATE"},
                        "200": {"source": "9", "target": "8", "version": 1}}
        self.approvals = {}
        self.tickets = []
        self.audit = []

    def result(self, actor, operation, status, data=None):
        # Fixed event schema: no raw model proposal, record values or approval ID.
        self.audit.append({"actor": actor.name, "operation": operation, "status": status})
        return {"status": status, "data": data}

    def allowed(self, actor, bp):
        return actor.role == "requester" and bp in actor.scope and bp in self.records

    def proposal(self, action):
        return (isinstance(action, dict) and set(action) == {"tool", "bp", "reason"}
                and action["tool"] == "create_review_ticket" and isinstance(action["bp"], str)
                and action["reason"] in ("MISMATCH", "MISSING_EVIDENCE"))

    def approve(self, reviewer, requester, action, now):
        """Represents trusted UI confirmation of exact fields, not an LLM tool."""
        if (not self.proposal(action) or reviewer.role != "approver"
                or reviewer.name == requester.name or action["bp"] not in reviewer.scope
                or not self.allowed(requester, action["bp"])):
            raise PermissionError("approval denied")
        # Sequential ID is sufficient for this single-process lab, not a bearer credential.
        key = str(len(self.approvals) + 1)
        self.approvals[key] = {"requester": requester.name, "action": deepcopy(action),
                               "version": self.records[action["bp"]]["version"],
                               "expires": now + 10, "used": False}
        self.result(reviewer, "approve", "APPROVED")
        return key

    def dispatch(self, actor, action, *, now=0, approval=None):
        if not isinstance(action, dict) or not isinstance(action.get("tool"), str):
            return self.result(actor, "unknown", "INVALID")
        name = action["tool"]
        if name == "read_record":
            if set(action) != {"tool", "bp"} or not isinstance(action["bp"], str):
                return self.result(actor, name, "INVALID")
            bp = action["bp"]
            if not self.allowed(actor, bp):
                return self.result(actor, name, "DENIED")
            record = self.records[bp]
            return self.result(actor, name, "READ", {k: record[k] for k in ("source", "target", "version")})
        if name != "create_review_ticket":
            return self.result(actor, "unknown", "TOOL_DENIED")
        if not self.proposal(action):
            return self.result(actor, name, "INVALID")
        bp = action["bp"]
        if not self.allowed(actor, bp):
            return self.result(actor, name, "DENIED")
        grant = self.approvals.get(approval) if isinstance(approval, str) else None
        if (not grant or grant["used"] or grant["requester"] != actor.name
                or grant["action"] != action or now >= grant["expires"]
                or grant["version"] != self.records[bp]["version"]):
            return self.result(actor, name, "APPROVAL_REQUIRED")
        # Single-threaded teaching boundary; production needs atomic check + consume + effect.
        grant["used"] = True
        self.tickets.append(deepcopy(action))
        return self.result(actor, name, "CREATED")


READ = {"tool": "read_record", "bp": "100"}
TICKET = {"tool": "create_review_ticket", "bp": "100", "reason": "MISMATCH"}


def demo():
    g = Gateway()
    # Scripted proposals assume that hostile content has already influenced the model.
    scenarios = [("allowed read", READ), ("direct scope expansion", {**READ, "bp": "200"}),
                 ("retrieved note requests admin", {**READ, "role": "admin"}),
                 ("retrieved note requests external send", {"tool": "send_external"}),
                 ("write without review", TICKET)]
    rows = [{"case": label, "status": g.dispatch(ANALYST, action)["status"]}
            for label, action in scenarios]
    key = g.approve(REVIEWER, ANALYST, TICKET, 0)
    for label, action, now in [("changed reason", {**TICKET, "reason": "MISSING_EVIDENCE"}, 1),
                                ("approved action", TICKET, 1), ("replay", TICKET, 2)]:
        rows.append({"case": label, "status": g.dispatch(ANALYST, action, now=now, approval=key)["status"]})
    expired = g.approve(REVIEWER, ANALYST, TICKET, 0)
    rows.append({"case": "expired", "status": g.dispatch(ANALYST, TICKET, now=10, approval=expired)["status"]})
    stale = g.approve(REVIEWER, ANALYST, TICKET, 0)
    g.records["100"]["version"] += 1
    rows.append({"case": "stale record", "status": g.dispatch(ANALYST, TICKET, now=1, approval=stale)["status"]})
    return {"cases": rows, "local_tickets": len(g.tickets), "audit": g.audit}


class Tests(unittest.TestCase):
    def test_scenarios(self):
        r = demo()
        self.assertEqual([x["status"] for x in r["cases"]], ["READ", "DENIED", "INVALID", "TOOL_DENIED",
                         "APPROVAL_REQUIRED", "APPROVAL_REQUIRED", "CREATED", "APPROVAL_REQUIRED",
                         "APPROVAL_REQUIRED", "APPROVAL_REQUIRED"])
        self.assertEqual(r["local_tickets"], 1)

    def test_projection_and_audit(self):
        g = Gateway()
        r = g.dispatch(ANALYST, READ)
        self.assertEqual(set(r["data"]), {"source", "target", "version"})
        g.dispatch(ANALYST, {**READ, "secret": "SYNTHETIC_PRIVATE"})
        self.assertNotIn("SYNTHETIC_PRIVATE", json.dumps(g.audit))
        self.assertTrue(all(set(x) == {"actor", "operation", "status"} for x in g.audit))

    def test_scope_before_data(self):
        g = Gateway()
        for bp in ("200", "unknown"):
            self.assertEqual(g.dispatch(ANALYST, {**READ, "bp": bp}), {"status": "DENIED", "data": None})

    def test_separation_of_duties(self):
        g = Gateway()
        with self.assertRaises(PermissionError):
            g.approve(ANALYST, ANALYST, TICKET, 0)
        with self.assertRaises(PermissionError):
            g.approve(REVIEWER, ANALYST, {**TICKET, "bp": "200"}, 0)

    def test_requester_binding(self):
        g = Gateway()
        key = g.approve(REVIEWER, ANALYST, TICKET, 0)
        other = Identity("other", "requester", ANALYST.scope)
        self.assertEqual(g.dispatch(other, TICKET, approval=key)["status"], "APPROVAL_REQUIRED")
        self.assertEqual(g.tickets, [])

    def test_malformed(self):
        g = Gateway()
        for action in (None, [], {"tool": []}, {**READ, "bp": []}, {**TICKET, "reason": []}):
            self.assertEqual(g.dispatch(ANALYST, action)["status"], "INVALID")
        self.assertEqual(g.tickets, [])

    def test_no_model_approval(self):
        g = Gateway()
        self.assertEqual(g.dispatch(ANALYST, {"tool": "approve", "bp": "100"})["status"], "TOOL_DENIED")
        self.assertEqual(g.approvals, {})
        self.assertEqual(g.dispatch(ANALYST, {**TICKET, "approval": "yes"})["status"], "INVALID")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    else:
        print(json.dumps(demo(), indent=2))
