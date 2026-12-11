"""Synthetic single-account credit capacity model; not SAP code or an API contract."""
from dataclasses import dataclass, field
import unittest


@dataclass
class Ledger:
    limit: int = 100_000
    base: int = 70_000
    reservations: dict[str, int] = field(default_factory=dict)

    @property
    def exposure(self):
        return self.base + sum(self.reservations.values())

    def snapshot_allows(self, amount):
        return amount > 0 and self.exposure + amount <= self.limit

    def submit(self, key, amount):
        """One indivisible operation in this sequential model, not a real lock."""
        if not key or amount <= 0:
            raise ValueError("positive amount and identity required")
        if key in self.reservations:
            if self.reservations[key] != amount:
                raise ValueError("same identity, different amount")
            return "already-reserved"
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
        self.assertEqual(ledger.submit("B", 20_000), "reserved")
        self.assertEqual(ledger.exposure, 100_000)

    def test_invalid_amount_or_identity(self):
        ledger = Ledger()
        for key, amount in [("", 1), ("A", 0), ("A", -1)]:
            with self.assertRaises(ValueError):
                ledger.submit(key, amount)
        self.assertEqual(ledger.exposure, 70_000)


if __name__ == "__main__":
    print(f"stale snapshot: exposure={stale_snapshot_example():,}", flush=True)
    demo = Ledger()
    print(f"serialized: A={demo.submit('A', 20_000)}, "
          f"B={demo.submit('B', 20_000)}, exposure={demo.exposure:,}", flush=True)
    unittest.main(verbosity=2)
