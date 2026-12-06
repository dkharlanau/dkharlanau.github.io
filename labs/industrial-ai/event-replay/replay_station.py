"""One inspection bench, two orders, and an unreliable reply. Python 3.11+."""

import sqlite3
from contextlib import closing
from dataclasses import dataclass, replace
from pathlib import Path
from tempfile import TemporaryDirectory


@dataclass(frozen=True)
class Observation:
    producer: str
    event_id: str
    measured_s: int
    error_s: int

    def __post_init__(self):
        if not self.producer or not self.event_id:
            raise ValueError("An observation needs a producer and an event ID.")
        if type(self.measured_s) is not int or type(self.error_s) is not int:
            raise ValueError("Use whole seconds for this fixture.")
        if self.error_s < 0:
            raise ValueError("A clock error bound must be non-negative.")


# An independent copy from the station's end-of-run journal.
# Seconds are relative to the 10:00:00 handover at this single bench.
PRODUCER = "bench-1/run-7"
JOURNAL = (
    Observation(PRODUCER, "E1", -6, 1),
    Observation(PRODUCER, "E2", -1, 2),
    Observation(PRODUCER, "E3", 4, 1),
    Observation(PRODUCER, "E4", 8, 1),
)


def connect(path):
    return sqlite3.connect(path, timeout=5.0, isolation_level=None)


def initialize(db):
    db.executescript("""
        CREATE TABLE ledger (
            producer TEXT NOT NULL, event_id TEXT NOT NULL,
            measured_s INTEGER NOT NULL, error_s INTEGER NOT NULL,
            bucket TEXT NOT NULL,
            PRIMARY KEY (producer, event_id)
        );
        CREATE TABLE totals (
            bucket TEXT PRIMARY KEY, observations INTEGER NOT NULL
        );
        CREATE TABLE conflicts (
            producer TEXT NOT NULL, event_id TEXT NOT NULL,
            measured_s INTEGER NOT NULL, error_s INTEGER NOT NULL,
            PRIMARY KEY (producer, event_id, measured_s, error_s)
        );
    """)


def order_bucket(event):
    if event.measured_s + event.error_s < 0:
        return "A"
    if event.measured_s - event.error_s >= 0:
        return "B"
    return "review"


def receive(db, event):
    """Return a reply only after the receipt and local effect have committed."""
    key = (event.producer, event.event_id)
    payload = (event.measured_s, event.error_s)
    db.execute("BEGIN IMMEDIATE")
    try:
        existing = db.execute(
            "SELECT measured_s, error_s FROM ledger WHERE producer = ? AND event_id = ?",
            key,
        ).fetchone()
        if existing is None:
            bucket = order_bucket(event)
            db.execute("INSERT INTO ledger VALUES (?, ?, ?, ?, ?)", (*key, *payload, bucket))
            db.execute(
                """INSERT INTO totals (bucket, observations) VALUES (?, 1)
                   ON CONFLICT (bucket) DO UPDATE SET observations = observations + 1""",
                (bucket,),
            )
            outcome = "accepted"
        elif existing == payload:
            outcome = "duplicate"
        else:
            db.execute(
                """INSERT INTO conflicts VALUES (?, ?, ?, ?)
                   ON CONFLICT (producer, event_id, measured_s, error_s) DO NOTHING""",
                (*key, *payload),
            )
            outcome = "conflict"
        db.execute("COMMIT")
    except BaseException:
        if db.in_transaction:
            db.execute("ROLLBACK")
        raise
    return outcome


def lose_reply_after_commit(db, event):
    receive(db, event)
    raise TimeoutError("committed, reply lost")


def missing_ids(db, journal):
    expected = {(event.producer, event.event_id) for event in journal}
    received = set(db.execute("SELECT producer, event_id FROM ledger"))
    return sorted(expected - received)


def demo(path):
    first, uncertain, after_handover, _ = JOURNAL
    with closing(connect(path)) as db:
        initialize(db)
        try:
            lose_reply_after_commit(db, after_handover)
        except TimeoutError as exc:
            print(f"E3 first delivery: {exc}")

    with closing(connect(path)) as db:
        print("E3 after restart:", receive(db, after_handover))
        print("E1 delayed:", receive(db, first))
        print("E2 near handover:", receive(db, uncertain))
        print("E3 changed payload:", receive(db, replace(after_handover, measured_s=5)))
        for bucket, quantity in db.execute("SELECT bucket, observations FROM totals ORDER BY bucket"):
            print(f"{bucket} observations: {quantity}")
        print("Accepted event IDs:", db.execute("SELECT count(*) FROM ledger").fetchone()[0])
        print("Conflict variants:", db.execute("SELECT count(*) FROM conflicts").fetchone()[0])
        for producer, event_id in missing_ids(db, JOURNAL):
            print(f"Missing: {producer} {event_id}")


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        demo(Path(directory) / "station.sqlite")
