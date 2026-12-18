"""Replay four known requests on one non-preemptible worker."""

from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Request:
    name: str
    minutes: int
    due: int
    urgent: bool = False


REQUESTS = (
    Request("training pack", 5, 9),
    Request("customs form", 2, 3, urgent=True),
    Request("stock report", 2, 4),
    Request("late export", 4, 3),
)


def fifo(requests):
    """Accept all work in arrival order, even if its result will be late."""
    clock = 0
    results = {}
    for task in requests:
        clock += task.minutes
        results[task.name] = ("accepted", clock)
    return results


def bounded(requests):
    """Plan a closed batch; deadlines and priority come from the work owner."""
    results = {}
    clock = 0
    for task in sorted(requests, key=lambda task: (not task.urgent, task.due)):
        finish = clock + task.minutes
        if finish > task.due:
            results[task.name] = ("declined", None)
            continue
        results[task.name] = ("start now" if not clock else "queue", finish)
        clock = finish
    return results


def on_time(requests, results):
    count = 0
    for task in requests:
        _, finish = results[task.name]
        if finish is not None and finish <= task.due:
            count += 1
    return count


def main():
    baseline, planned = fifo(REQUESTS), bounded(REQUESTS)
    for task in REQUESTS:
        print(f"{task.name}: FIFO {baseline[task.name]}; bounded {planned[task.name]}")
    print(f"On time: FIFO {on_time(REQUESTS, baseline)}/4; "
          f"bounded {on_time(REQUESTS, planned)}/4")

    # Expected results calculated from the four printed input rows.
    assert on_time(REQUESTS, baseline) == 1
    assert planned == {
        "customs form": ("start now", 2),
        "late export": ("declined", None),
        "stock report": ("queue", 4),
        "training pack": ("queue", 9),
    }
    assert on_time(REQUESTS, planned) == 3

    # One extra minute on customs causes the report to miss its deadline.
    slow = tuple(replace(t, minutes=3) if t.urgent else t for t in REQUESTS)
    assert bounded(slow)["stock report"] == ("declined", None)
    assert on_time(slow, bounded(slow)) == 2
    print("Four replay cases and one duration change verified.")


if __name__ == "__main__":
    main()
