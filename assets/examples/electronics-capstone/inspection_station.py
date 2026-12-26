"""A paper-input inspection station, not firmware or a safety controller.

Run with Python 3.10+. No hardware, network or model is accessed.
All observations and operator confirmations are prepared for this exercise.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Confirmation:
    source: str
    inspection_id: str
    round_id: str
    outcome: str


class Station:
    def __init__(self, source, round_id, run_id):
        self.source = source
        self.round_id = round_id
        self.run_id = run_id  # must be unique across restarts
        self.sequence = 0
        self.state = "checking"
        self.active_id = None

    def observe(self, mark):
        # Input is a fresh, already checked observation, not a raw distance.
        if mark == "clear":
            self.state = "armed"
            self.active_id = None
        elif mark == "present":
            if self.state == "armed":
                self.sequence += 1
                self.active_id = f"{self.run_id}:{self.sequence}"
                self.state = "inspect"
            elif self.state not in ("inspect", "completed"):
                self.state = "checking"
        else:
            # Missing or unrecognized observation discards the old offer.
            self.state = "checking"
            self.active_id = None
        return self.cue()

    def cue(self):
        return {
            "checking": "Check position; clear mark first",
            "armed": "Bring box to mark",
            "inspect": "Inspect here",
            "completed": "Move box away",
        }[self.state]

    def confirm(self, inspection_id, outcome):
        # Human confirmation must refer to the active inspection.
        if (self.state != "inspect" or inspection_id is None
            or inspection_id != self.active_id
            or outcome not in ("pass", "fail")):
            return None
        event = Confirmation(
            self.source, inspection_id, self.round_id, outcome
        )
        self.state = "completed"
        self.active_id = None
        return event


class Receiver:
    def __init__(self):
        self.records = {}

    def receive(self, event):
        if not isinstance(event, Confirmation):
            raise ValueError("expected a confirmation")
        if (not event.source or not event.inspection_id or not event.round_id
            or event.outcome not in ("pass", "fail")):
            raise ValueError("invalid confirmation")
        key = (event.source, event.inspection_id)
        if key in self.records:
            if self.records[key] != event:
                raise ValueError("conflicting confirmation")
            return "duplicate"
        self.records[key] = event
        return "accepted"

    def totals(self, round_id):
        rows = [e for e in self.records.values() if e.round_id == round_id]
        return len(rows), sum(e.outcome == "pass" for e in rows)


def expect_rejected(receiver, event):
    try:
        receiver.receive(event)
    except ValueError:
        return
    raise AssertionError("invalid or conflicting event was accepted")


def exercise():
    counter = Receiver()
    guide = Station("guide-a", "morning", "run-1")
    assert guide.cue() == "Check position; clear mark first"
    assert guide.observe("present") == "Check position; clear mark first"
    assert guide.confirm("run-1:1", "pass") is None
    assert guide.observe("clear") == "Bring box to mark"
    assert guide.observe("present") == "Inspect here"
    first = guide.active_id
    assert first == "run-1:1"
    assert counter.totals("morning") == (0, 0)  # arrival is not completion
    assert guide.observe("present") == "Inspect here"
    assert guide.active_id == first
    assert guide.confirm("not-this-inspection", "pass") is None
    assert guide.confirm(first, "unknown") is None
    event = guide.confirm(first, "pass")
    assert event == Confirmation("guide-a", first, "morning", "pass")
    assert guide.cue() == "Move box away"
    assert counter.totals("morning") == (0, 0)  # delivery still not counted
    assert guide.confirm(first, "pass") is None
    assert guide.observe("present") == "Move box away"
    assert counter.receive(event) == "accepted"
    assert counter.receive(event) == "duplicate"
    assert counter.totals("morning") == (1, 1)
    expect_rejected(counter, Confirmation("guide-a", first, "morning", "fail"))
    expect_rejected(counter, Confirmation("guide-a", first, "afternoon", "pass"))
    assert counter.totals("morning") == (1, 1)
    assert counter.totals("afternoon") == (0, 0)

    # Losing a fresh reading invalidates that offer.
    guide.observe("clear")
    guide.observe("present")
    abandoned = guide.active_id
    assert abandoned != first
    assert guide.observe("unknown") == "Check position; clear mark first"
    assert guide.confirm(abandoned, "pass") is None
    assert guide.observe("present") == "Check position; clear mark first"
    assert guide.observe("clear") == "Bring box to mark"
    assert guide.observe("present") == "Inspect here"
    second = guide.active_id
    assert second not in (first, abandoned)
    assert guide.confirm(abandoned, "pass") is None
    failed = guide.confirm(second, "fail")
    assert counter.receive(failed) == "accepted"
    assert counter.totals("morning") == (2, 1)  # finished != passed

    # Recreate the volatile station; receiver is a separate component.
    # Retain the prepared event to demonstrate replay, not persistence.
    guide = Station("guide-a", "morning", "run-2")
    assert guide.observe("present") == "Check position; clear mark first"
    assert guide.confirm(second, "fail") is None
    assert counter.receive(failed) == "duplicate"
    assert counter.totals("morning") == (2, 1)
    guide.observe("clear")
    guide.observe("present")
    third = guide.active_id
    assert third != second and third != first
    assert guide.confirm(second, "pass") is None
    assert counter.receive(guide.confirm(third, "pass")) == "accepted"
    assert counter.totals("morning") == (3, 2)

    # Same local ID from a different source; separate counted round.
    other = Confirmation("guide-b", third, "afternoon", "pass")
    assert counter.receive(other) == "accepted"
    assert counter.totals("morning") == (3, 2)
    assert counter.totals("afternoon") == (1, 1)
    expect_rejected(counter, Confirmation("guide-a", "", "morning", "pass"))
    expect_rejected(counter, Confirmation("guide-a", "run-2:9", "morning", "unknown"))
    assert guide.observe("invalid") == "Check position; clear mark first"
    assert counter.totals("morning") == (3, 2)
    print("44 inspection-state and count assertions, plus four rejection cases passed.")
    print("Prepared morning record: 3 completed, 2 passed; afternoon: 1 completed, 1 passed.")


if __name__ == "__main__":
    exercise()
