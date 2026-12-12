"""Synthetic single-account credit capacity model; not SAP code or an API contract."""
from dataclasses import dataclass, field
import unittest


@dataclass
class Ledger:
    limit: int = 100_000
    base: int = 70_000
    reservations: dict[str, int] = field(default_factory=dict)

    requests: dict[str, int] = field(default_factory=dict)

    @property
    def exposure(self):
        return self.base + sum(self.reservations.values())

    def snapshot_allows(self, amount):
        return amount > 0 and self.exposure + amount <= self.limit

    def submit(self, key, amount):
        """A retry reads the current decision. Only a new request consumes capacity."""
        if not isinstance(key, str) or not key.strip() or key != key.strip():
            raise ValueError("nonblank canonical identity required")
        if type(amount) is not int or amount <= 0:
            raise ValueError("positive whole euros required")
        if key in self.requests:
            if self.requests[key] != amount:
                raise ValueError("same identity, different amount")
            return "already-reserved" if key in self.reservations else "hold"
        self.requests[key] = amount
        return self._decide(key)

    def reassess(self, key):
        """A deliberate new decision for an existing hold, using its original amount."""
        if key not in self.requests:
            raise ValueError("unknown request")
        if key in self.reservations:
            return "already-reserved"
        return self._decide(key)

    def _decide(self, key):
        # Indivisible in this sequential model only.
        amount = self.requests[key]
        if not self.snapshot_allows(amount):
            return "hold"
        self.reservations[key] = amount
        return "reserved"


def stale_snapshot_example():
    ledger = Ledger()
    a = ledger.snapshot_allows(20_000)
    b = ledger.snapshot_allows(20_000)
    # Both decisions used the same state; both writes are blindly accepted.
    if a:
        ledger.reservations["A"] = 20_000
    if b:
        ledger.reservations["B"] = 20_000
    return ledger.exposure


class CapacityTests(unittest.TestCase):
    def test_stale_reads_oversubscribe(self):
        self.assertEqual(stale_snapshot_example(), 110_000)

    def test_serialized_decision(self):
        ledger = Ledger()
        self.assertEqual(ledger.submit("A", 20_000), "reserved")
        self.assertEqual(ledger.submit("B", 20_000), "hold")
        self.assertEqual(ledger.exposure, 90_000)

    def test_lost_response_replay(self):
        ledger = Ledger()
        ledger.submit("A", 20_000)
        self.assertEqual(ledger.submit("A", 20_000), "already-reserved")
        self.assertEqual(ledger.exposure, 90_000)

    def test_conflicting_replay(self):
        ledger = Ledger()
        ledger.submit("A", 20_000)
        with self.assertRaises(ValueError):
            ledger.submit("A", 21_000)
        self.assertEqual(ledger.exposure, 90_000)

    def test_exact_limit(self):
        ledger = Ledger()
        self.assertEqual(ledger.submit("A", 30_000), "reserved")
        self.assertEqual(ledger.submit("B", 1), "hold")
        self.assertEqual(ledger.exposure, 100_000)

    def test_payment_then_reassessment(self):
        ledger = Ledger()
        ledger.submit("A", 20_000)
        self.assertEqual(ledger.submit("B", 20_000), "hold")
        ledger.base -= 10_000  # Assume a confirmed reduction in base exposure.
        self.assertEqual(ledger.submit("B", 20_000), "hold")
        self.assertEqual(ledger.exposure, 80_000)
        self.assertEqual(ledger.reassess("B"), "reserved")
        self.assertEqual(ledger.reassess("B"), "already-reserved")
        self.assertEqual(ledger.submit("B", 20_000), "already-reserved")
        self.assertEqual(ledger.exposure, 100_000)

    def test_held_identity_cannot_be_repriced(self):
        ledger = Ledger()
        self.assertEqual(ledger.submit("B", 31_000), "hold")
        with self.assertRaises(ValueError):
            ledger.submit("B", 1)
        self.assertEqual(ledger.reassess("B"), "hold")
        self.assertEqual(ledger.exposure, 70_000)

    def test_unknown_request_cannot_be_reassessed(self):
        ledger = Ledger()
        with self.assertRaises(ValueError):
            ledger.reassess("B")
        self.assertEqual(ledger.requests, {})

    def test_payment_reversed_before_reassessment(self):
        ledger = Ledger()
        ledger.submit("A", 20_000)
        ledger.submit("B", 20_000)
        ledger.base -= 10_000
        self.assertEqual(ledger.submit("B", 20_000), "hold")
        ledger.base += 10_000
        self.assertEqual(ledger.reassess("B"), "hold")
        self.assertEqual(ledger.exposure, 90_000)

    def test_invalid_amount_or_identity(self):
        ledger = Ledger()
        for key, amount in [("", 1), (" ", 1), (" A", 1), (None, 1),
                            ("A", 0), ("A", -1), ("A", True), ("A", 1.5)]:
            with self.assertRaises(ValueError):
                ledger.submit(key, amount)
        self.assertEqual(ledger.exposure, 70_000)
        self.assertEqual(ledger.requests, {})


if __name__ == "__main__":
    print(f"stale snapshot: exposure={stale_snapshot_example():,}", flush=True)
    demo = Ledger()
    print(f"serialized: A={demo.submit('A', 20_000)}, "
          f"B={demo.submit('B', 20_000)}, exposure={demo.exposure:,}", flush=True)
    demo.base -= 10_000
    print(f"after payment: replay B={demo.submit('B', 20_000)}, exposure={demo.exposure:,}", flush=True)
    print(f"new decision: B={demo.reassess('B')}, exposure={demo.exposure:,}", flush=True)
    unittest.main(verbosity=2)
