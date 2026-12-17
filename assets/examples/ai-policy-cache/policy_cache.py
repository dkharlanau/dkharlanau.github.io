"""A no-network exercise in replaying public policy answers."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Request:
    topic: str
    market: str
    revision: str | None


class PolicyCache:
    def __init__(self, lifetime=60):
        self.lifetime = lifetime
        self.saved = {}

    def ask(self, request, now, load):
        if request.revision is None:
            return "unverified", None
        saved = self.saved.get(request)
        if saved is not None and 0 <= now - saved[0] < self.lifetime:
            return "reused", saved[1]
        answer = load(request)
        if answer is None:
            return "unverified", None
        self.saved[request] = (now, answer)
        return "loaded", answer


def verify():
    cache = PolicyCache()
    polish = Request("pickup-window", "PL", "r1")
    german = Request("pickup-window", "DE", "r1")
    newer = Request("pickup-window", "PL", "r2")
    records = {polish: "3 days", german: "5 days", newer: "2 days"}
    run = [
        ("first lookup", polish, 0, ("loaded", "3 days")),
        ("same scope and current", polish, 59, ("reused", "3 days")),
        ("different market", german, 59, ("loaded", "5 days")),
        ("new revision before expiry", newer, 59, ("loaded", "2 days")),
        ("unknown current revision", Request("pickup-window", "PL", None), 61, ("unverified", None)),
    ]
    for name, request, clock, expected in run:
        actual = cache.ask(request, clock, records.get)
        if actual != expected:
            raise SystemExit(f"{name}: expected {expected}, got {actual}")
        print(name, actual)
    # Independent expiry scenario before the policy change.
    expiry = PolicyCache()
    expiry.ask(polish, 0, records.get)
    actual = expiry.ask(polish, 60, records.get)
    if actual != ("loaded", "3 days"):
        raise SystemExit(f"expiry boundary: {actual}")
    print("expiry boundary", actual)

    # A new revision is effective but its content is temporarily unavailable.
    missing_revision = PolicyCache()
    missing_revision.ask(polish, 0, records.get)
    actual = missing_revision.ask(newer, 10, lambda _: None)
    if actual != ("unverified", None):
        raise SystemExit(f"new revision unavailable: {actual}")
    print("new revision unavailable", actual)

    del records[newer]
    actual = cache.ask(newer, 119, records.get)
    if actual != ("unverified", None):
        raise SystemExit(f"expired and source unavailable: {actual}")
    print("expired and source unavailable", actual)
    print("8/8 cases passed")


if __name__ == "__main__":
    verify()
