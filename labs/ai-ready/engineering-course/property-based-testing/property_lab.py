"""Fictional business contracts for the optional property-based testing lab."""
import re
import unittest


def normalize_customer_id(value: str) -> str:
    if not isinstance(value, str) or re.fullmatch(r"[0-9]{10}", value) is None:
        raise ValueError("expected ten ASCII digits")
    return value


def propose_patch(current: dict[str, str], proposed: dict[str, str],
                  allowed: set[str]) -> dict[str, str]:
    return {key: value for key, value in proposed.items()
            if key in allowed and key in current and current[key] != value}


class ReviewQueue:
    """Sequential in-memory simulation, not a production idempotency store."""

    def __init__(self):
        self._receipts: dict[str, str] = {}

    def apply(self, op_id: str, payload: str, allowed: bool) -> str:
        if not allowed:
            return "DENIED"
        if op_id in self._receipts:
            return "REPLAY" if self._receipts[op_id] == payload else "CONFLICT"
        self._receipts[op_id] = payload
        return "CREATED"

    def snapshot(self) -> dict[str, str]:
        return dict(self._receipts)


class FixedExamples(unittest.TestCase):
    def test_id_preservation(self):
        self.assertEqual(normalize_customer_id("0000000042"), "0000000042")

    def test_invalid_id(self):
        for value in ("42", "123456789X", "１２３４５６７８９０", None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                normalize_customer_id(value)

    def test_empty_patch_and_protection(self):
        current = {"name": "Alice", "country": "DE"}
        proposed = {"name": "", "country": "PL", "unknown": "x"}
        self.assertEqual(propose_patch(current, proposed, {"name", "unknown"}),
                         {"name": ""})
        self.assertEqual(current, {"name": "Alice", "country": "DE"})

    def test_replay_conflict_and_denial(self):
        queue = ReviewQueue()
        self.assertEqual(queue.apply("A", "P1", True), "CREATED")
        self.assertEqual(queue.apply("A", "P1", True), "REPLAY")
        self.assertEqual(queue.apply("A", "P2", False), "DENIED")
        self.assertEqual(queue.apply("A", "P2", True), "CONFLICT")
        self.assertEqual(queue.apply("A", "P1", False), "DENIED")
        self.assertEqual(queue.snapshot(), {"A": "P1"})

    def test_distinct_intent_and_snapshot(self):
        queue = ReviewQueue()
        self.assertEqual(queue.apply("A", "P1", True), "CREATED")
        self.assertEqual(queue.apply("B", "P1", True), "CREATED")
        copy = queue.snapshot()
        copy.clear()
        self.assertEqual(queue.snapshot(), {"A": "P1", "B": "P1"})


if __name__ == "__main__":
    unittest.main()
