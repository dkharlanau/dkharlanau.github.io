"""Lab 04 extension: persist the sender and crash the existing receiver process."""
import argparse
from contextlib import closing
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

from replay_station import JOURNAL, Observation, connect, initialize, missing_ids, order_bucket, receive

# Lab 03's independent signed inspection outcomes, not sensor data.
QUALITY = {(e.producer, e.event_id): ("scrap" if e.event_id == "E4" else "yield") for e in JOURNAL}
KEYS = [(e.producer, e.event_id) for e in JOURNAL]
EXPECTED = {"A yield": 1, "B yield": 1, "B scrap": 1, "hold": 1}


def outbox(path):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS outbox (
        producer TEXT NOT NULL, event_id TEXT NOT NULL, measured_s INTEGER NOT NULL,
        error_s INTEGER NOT NULL, acked INTEGER NOT NULL DEFAULT 0,
        PRIMARY KEY(producer, event_id))""")
    with db:
        for e in JOURNAL:
            key = (e.producer, e.event_id)
            db.execute("INSERT OR IGNORE INTO outbox VALUES (?, ?, ?, ?, 0)",
                       (*key, e.measured_s, e.error_s))
            old = db.execute("SELECT measured_s, error_s FROM outbox WHERE producer=? AND event_id=?", key).fetchone()
            if old != (e.measured_s, e.error_s):
                raise ValueError("outbox identity conflict")
    return db


def pending(db):
    return list(db.execute("SELECT producer, event_id FROM outbox WHERE acked=0 ORDER BY producer, event_id"))


def worker(path, event, fault):
    with closing(connect(path)) as db:
        if fault == "before":
            # Terminate after the ledger insert but before the totals update.
            db.create_function("stop_receiver", 0, lambda: os._exit(70))
            db.execute("CREATE TEMP TRIGGER stop BEFORE INSERT ON totals BEGIN SELECT stop_receiver(); END")
        outcome = receive(db, event)
        if fault == "after":
            os._exit(71)  # COMMIT completed; no application ACK returned.
        print(outcome, flush=True)


def deliver(source, path, key, fault="none"):
    reading = source.execute("SELECT measured_s, error_s FROM outbox WHERE producer=? AND event_id=?", key).fetchone()
    if reading is None:
        raise ValueError("unknown outbox key")
    run = subprocess.run([sys.executable, "-B", str(Path(__file__).resolve()), "worker",
                          str(path), *key, *map(str, reading), "--fault", fault],
                         capture_output=True, text=True, timeout=10)
    outcome = run.stdout.strip()
    if run.returncode == 0 and outcome in {"accepted", "duplicate", "conflict"}:
        if outcome != "conflict":
            with source:
                source.execute("UPDATE outbox SET acked=1 WHERE producer=? AND event_id=?", key)
        return outcome
    if run.returncode in (70, 71):
        return "crash-before" if run.returncode == 70 else "crash-after"
    raise RuntimeError(f"receiver failed ({run.returncode}): {run.stderr}")


def disposition(key, bucket):
    quality = QUALITY[key]  # this extension supports only the four signed fixture records
    return "hold" if bucket == "review" else f"{bucket} {quality}"


def summary(path):
    with closing(connect(path)) as db:
        counts = {}
        for producer, event_id, bucket in db.execute("SELECT producer, event_id, bucket FROM ledger"):
            label = disposition((producer, event_id), bucket)
            counts[label] = counts.get(label, 0) + 1
        return {"counts": counts, "missing": missing_ids(db, JOURNAL)}


def demo(directory):
    source_path, dest = directory / "sender.sqlite", directory / "receiver.sqlite"
    if source_path.exists() or dest.exists():
        raise ValueError("use a fresh directory; existing evidence is never erased")
    with closing(connect(dest)) as db:
        initialize(db)
    naive = {}
    attempts = [(0, "after"), (0, "none"), (1, "none"), (1, "none"),
                (2, "before"), (2, "none"), (3, "none")]
    for index, fault in attempts:
        # Reopen the sender for every attempt to prove the queue survives restart.
        with closing(outbox(source_path)) as source:
            outcome = deliver(source, dest, KEYS[index], fault)
            print(KEYS[index][1], outcome, "pending:", ",".join(k[1] for k in pending(source)) or "none")
        if outcome in {"accepted", "duplicate", "crash-after"}:
            label = disposition(KEYS[index], order_bucket(JOURNAL[index]))
            naive[label] = naive.get(label, 0) + 1
    print("naive:", json.dumps(naive, sort_keys=True))
    print("protected:", json.dumps(summary(dest), sort_keys=True))
    with closing(outbox(source_path)) as source:
        print("full replay:", ",".join(deliver(source, dest, key) for key in KEYS))
    print("after replay:", json.dumps(summary(dest), sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("demo")
    run.add_argument("--workdir", type=Path)
    child = sub.add_parser("worker")
    child.add_argument("database", type=Path)
    child.add_argument("producer")
    child.add_argument("event_id")
    child.add_argument("measured_s", type=int)
    child.add_argument("error_s", type=int)
    child.add_argument("--fault", choices=("none", "before", "after"), default="none")
    args = parser.parse_args()
    if args.command == "worker":
        worker(args.database, Observation(args.producer, args.event_id, args.measured_s, args.error_s), args.fault)
    elif args.workdir:
        args.workdir.mkdir(parents=True, exist_ok=True)
        demo(args.workdir)
    else:
        with tempfile.TemporaryDirectory() as directory:
            demo(Path(directory))


if __name__ == "__main__":
    main()
