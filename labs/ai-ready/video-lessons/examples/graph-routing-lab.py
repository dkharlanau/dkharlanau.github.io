"""Local, synthetic lab: check an allowed procedure against the paths exercised."""

import unittest
from dataclasses import dataclass, replace
from enum import Enum


class Decision(Enum):
    ASK_AUTHORIZED_OWNER = "ask_authorized_owner"
    REFRESH_EVIDENCE = "refresh_evidence"
    CHECK_REPLICATION = "check_replication"
    CHECK_ORDER_AND_RULES = "check_order_and_rules"


@dataclass(frozen=True)
class Evidence:
    allowed_to_read: bool = True
    same_object_verified: bool = True
    comparable_snapshots: bool = True
    source_value: str | None = "A"
    target_value: str | None = "A"


def route(evidence: Evidence) -> tuple[str, Decision]:
    """Return one read-only recommendation. No output authorizes a write."""
    if not evidence.allowed_to_read:
        return "access-denied", Decision.ASK_AUTHORIZED_OWNER
    if (
        not evidence.same_object_verified
        or not evidence.comparable_snapshots
        or not evidence.source_value
        or not evidence.target_value
    ):
        return "evidence-gap", Decision.REFRESH_EVIDENCE
    if evidence.source_value != evidence.target_value:
        return "verified-mismatch", Decision.CHECK_REPLICATION
    return "verified-match", Decision.CHECK_ORDER_AND_RULES


# Specification, kept separate from the implementation and the observed traces.
EXPECTED_BRANCHES = {
    "access-denied",
    "evidence-gap",
    "verified-mismatch",
    "verified-match",
}

BASE = Evidence()
ORDINARY_CASES = (
    ("different current values", replace(BASE, target_value="B"), "verified-mismatch", Decision.CHECK_REPLICATION),
    ("same current values", BASE, "verified-match", Decision.CHECK_ORDER_AND_RULES),
)
EXCEPTION_CASES = (
    ("previously cached values but read is now denied", replace(BASE, allowed_to_read=False, target_value="B"),
     "access-denied", Decision.ASK_AUTHORIZED_OWNER),
    ("older target extract", replace(BASE, comparable_snapshots=False, target_value="B"),
     "evidence-gap", Decision.REFRESH_EVIDENCE),
    ("mapping not verified", replace(BASE, same_object_verified=False, target_value="B"),
     "evidence-gap", Decision.REFRESH_EVIDENCE),
    ("target value missing", replace(BASE, target_value=None), "evidence-gap", Decision.REFRESH_EVIDENCE),
)


class RoutingTests(unittest.TestCase):
    def test_ordinary_cases(self):
        for name, evidence, branch, decision in ORDINARY_CASES:
            with self.subTest(case=name):
                self.assertEqual(route(evidence), (branch, decision))

    def test_exception_cases(self):
        for name, evidence, branch, decision in EXCEPTION_CASES:
            with self.subTest(case=name):
                self.assertEqual(route(evidence), (branch, decision))

    def test_success_only_trace_misses_two_policy_branches(self):
        observed = {route(case[1])[0] for case in ORDINARY_CASES}
        self.assertEqual(EXPECTED_BRANCHES - observed, {"access-denied", "evidence-gap"})

    def test_expanded_fixture_exercises_all_known_branches(self):
        observed = {route(case[1])[0] for case in ORDINARY_CASES + EXCEPTION_CASES}
        self.assertEqual(EXPECTED_BRANCHES, observed)


if __name__ == "__main__":
    unittest.main(verbosity=2)
