from dataclasses import dataclass


@dataclass(frozen=True)
class Draft:
    built_by: str | None
    delivery: str = "not started"


def disposition(draft, withdrawn):
    if draft.delivery in {"sent", "unknown"}:
        return "reconcile delivery"
    if draft.delivery != "not started" or draft.built_by is None:
        return "hold for review"
    if draft.built_by in withdrawn:
        return "hold for review"
    return "show adviser"


def verify():
    active_for_new_work = "v1"
    withdrawn = {"v2"}
    cases = [
        ("new request after rollback", Draft(active_for_new_work), "show adviser"),
        ("queued draft from v1", Draft("v1"), "show adviser"),
        ("queued draft from withdrawn v2", Draft("v2"), "hold for review"),
        ("queued draft with no version", Draft(None), "hold for review"),
        ("v2 was already sent", Draft("v2", "sent"), "reconcile delivery"),
        ("unclear whether v2 was sent", Draft("v2", "unknown"), "reconcile delivery"),
    ]
    for name, draft, expected in cases:
        actual = disposition(draft, withdrawn)
        if actual != expected:
            raise SystemExit(f"{name}: expected {expected}, got {actual}")
        print(name, "->", actual)
    print(f"{len(cases)}/{len(cases)} cases passed")


if __name__ == "__main__":
    verify()
