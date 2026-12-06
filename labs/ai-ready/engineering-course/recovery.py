"""Local-only recovery lab: fictional review tickets, no external writes or LLM."""
import argparse
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from itertools import product
from pathlib import Path
from threading import Barrier
from unittest.mock import patch

OP = "triage-100-review-v1"
PAYLOAD = "BP 100: review mismatch"


def open_db(path):
    return sqlite3.connect(path, timeout=2)


def init(folder):
    folder.mkdir(parents=True, exist_ok=True)
    with closing(open_db(folder / "checkpoint.db")) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS task (id TEXT PRIMARY KEY, payload TEXT, status TEXT CHECK(status IN ('PENDING','DONE')), receipt INTEGER)")
    with closing(open_db(folder / "service.db")) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS ticket (receipt INTEGER PRIMARY KEY, id TEXT UNIQUE, payload TEXT)")


def lookup(folder, key):
    with closing(open_db(folder / "service.db")) as db:
        return db.execute("SELECT payload, receipt FROM ticket WHERE id=?", (key,)).fetchone()


def submit(folder, key, payload):
    # The fictional service owns the key and the effect in ONE transaction.
    with closing(open_db(folder / "service.db")) as db, db:
        db.execute("INSERT OR IGNORE INTO ticket(id,payload) VALUES (?,?)", (key, payload))
        actual, receipt = db.execute("SELECT payload,receipt FROM ticket WHERE id=?", (key,)).fetchone()
        if actual != payload:
            raise ValueError("same key, different intent")
    return receipt


def run(folder, fault=None):
    init(folder)
    with closing(open_db(folder / "checkpoint.db")) as db, db:
        db.execute("INSERT OR IGNORE INTO task VALUES (?,?,'PENDING',NULL)", (OP, PAYLOAD))
        payload, status, receipt = db.execute("SELECT payload,status,receipt FROM task WHERE id=?", (OP,)).fetchone()
    # SQLite CHECK permits NULL; old or damaged checkpoints may contain invalid states.
    if status not in ("PENDING", "DONE") or payload != PAYLOAD or (status == "PENDING" and receipt is not None):
        raise ValueError("invalid checkpoint")
    if fault == "before-submit":
        os._exit(73)
    observed = lookup(folder, OP)
    if status == "DONE":
        if receipt is None or observed != (PAYLOAD, receipt):
            raise ValueError("unverified completion")
        return {"status": "DONE", "action": "verified", "receipt": receipt}
    if observed is not None and observed[0] != PAYLOAD:
        raise ValueError("receipt does not match intent")
    action = "reconciled" if observed else "submitted"
    receipt = observed[1] if observed else submit(folder, OP, PAYLOAD)
    if fault == "after-commit":
        os._exit(73)
    if lookup(folder, OP) != (PAYLOAD, receipt):
        raise ValueError("missing receipt")
    with closing(open_db(folder / "checkpoint.db")) as db, db:
        db.execute("UPDATE task SET status='DONE',receipt=? WHERE id=?", (receipt, OP))
    return {"status": "DONE", "action": action, "receipt": receipt}


def count(folder):
    with closing(open_db(folder / "service.db")) as db:
        return db.execute("SELECT count(*) FROM ticket").fetchone()[0]


def crash(folder, fault):
    return subprocess.run([sys.executable, __file__, "--folder", str(folder), "--fault", fault],
                          capture_output=True, timeout=10).returncode


def demo(folder, fault):
    code = crash(folder, fault)
    if code != 73:
        raise RuntimeError(f"expected crash 73, got {code}")
    before = count(folder)
    recovered = run(folder)
    again = run(folder)
    return {"fault": fault, "exit": code, "effects_before_resume": before,
            "recovery": recovered, "replay": again, "effects_after_resume": count(folder)}


class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_before_submit(self):
        r = demo(self.folder, "before-submit")
        self.assertEqual((r["effects_before_resume"], r["recovery"]["action"], r["effects_after_resume"]), (0, "submitted", 1))

    def test_after_commit(self):
        r = demo(self.folder, "after-commit")
        self.assertEqual((r["effects_before_resume"], r["recovery"]["action"], r["effects_after_resume"]), (1, "reconciled", 1))
        self.assertEqual(r["replay"]["action"], "verified")

    def test_same_key(self):
        init(self.folder)
        a = submit(self.folder, OP, PAYLOAD)
        self.assertEqual(submit(self.folder, OP, PAYLOAD), a)
        self.assertEqual(count(self.folder), 1)
        with self.assertRaises(ValueError):
            submit(self.folder, OP, "different intent")

    def test_new_key_duplicates(self):
        init(self.folder)
        submit(self.folder, OP, PAYLOAD)
        submit(self.folder, OP + "-retry", PAYLOAD)
        self.assertEqual(count(self.folder), 2)

    def test_false_done(self):
        run(self.folder)
        with closing(open_db(self.folder / "service.db")) as db, db:
            db.execute("DELETE FROM ticket")
        with self.assertRaises(ValueError):
            run(self.folder)

    def test_wrong_checkpoint(self):
        run(self.folder)
        with closing(open_db(self.folder / "checkpoint.db")) as db, db:
            db.execute("UPDATE task SET payload='wrong'")
        with self.assertRaises(ValueError):
            run(self.folder)


    def test_unknown_checkpoint_status(self):
        # An invalid state must never authorize a service effect or be silently repaired.
        for status in (None, "UNKNOWN"):
            for existing in (False, True):
                with self.subTest(status=status, existing=existing):
                    folder = self.folder / f"{status}-{existing}"
                    init(folder)
                    if existing:
                        submit(folder, OP, PAYLOAD)
                    with closing(open_db(folder / "checkpoint.db")) as db, db:
                        if status is not None:
                            db.execute("PRAGMA ignore_check_constraints=ON")
                        db.execute("INSERT INTO task VALUES (?,?,?,NULL)", (OP, PAYLOAD, status))
                    before = lookup(folder, OP)
                    with self.assertRaisesRegex(ValueError, "invalid checkpoint"):
                        run(folder)
                    self.assertEqual(count(folder), int(existing))
                    self.assertEqual(lookup(folder, OP), before)
                    with closing(open_db(folder / "checkpoint.db")) as db:
                        self.assertEqual(db.execute("SELECT status,receipt FROM task").fetchone(), (status, None))


    def test_recovery_sequences(self):
        # Independent finite-state oracle: (next state, expected child exit).
        # A = no effect, B = committed effect / pending checkpoint, C = done.
        transitions = {
            "A": {"before-submit": ("A", 73), "after-commit": ("B", 73), "resume": ("C", 0)},
            "B": {"before-submit": ("B", 73), "after-commit": ("B", 73), "resume": ("C", 0)},
            "C": {"before-submit": ("C", 73), "after-commit": ("C", 0), "resume": ("C", 0)},
        }
        for number, sequence in enumerate(product(("before-submit", "after-commit", "resume"), repeat=3)):
            with self.subTest(sequence=sequence):
                folder = self.folder / str(number)
                state, first_receipt = "A", None
                for event in (*sequence, "resume"):
                    previous = state
                    state, expected_exit = transitions[state][event]
                    if event == "resume":
                        result = run(folder)
                        self.assertEqual(result["action"], {"A": "submitted", "B": "reconciled", "C": "verified"}[previous])
                        self.assertEqual(result["status"], "DONE")
                    else:
                        self.assertEqual(crash(folder, event), expected_exit)
                    with closing(open_db(folder / "service.db")) as db:
                        rows = db.execute("SELECT id,payload,receipt FROM ticket").fetchall()
                    with closing(open_db(folder / "checkpoint.db")) as db:
                        tasks = db.execute("SELECT id,payload,status,receipt FROM task").fetchall()
                    if state == "A":
                        self.assertEqual(rows, [])
                    else:
                        self.assertEqual(len(rows), 1)
                        key, payload, receipt = rows[0]
                        self.assertEqual((key, payload), (OP, PAYLOAD))
                        if first_receipt is None:
                            first_receipt = receipt
                        self.assertEqual(receipt, first_receipt)
                    self.assertEqual(tasks, [(OP, PAYLOAD, "DONE" if state == "C" else "PENDING",
                                              first_receipt if state == "C" else None)])
                    if event == "resume":
                        self.assertEqual(result["receipt"], first_receipt)
                with self.assertRaisesRegex(ValueError, "same key, different intent"):
                    submit(folder, OP, "different intent")
                self.assertEqual(lookup(folder, OP), (PAYLOAD, first_receipt))
                self.assertEqual(count(folder), 1)


    def test_two_workers_same_intent(self):
        # Force both workers to read an empty service before either can submit.
        # A read-before-write check alone cannot prevent duplicate effects.
        init(self.folder)
        rendezvous = Barrier(2, timeout=5)
        real_lookup = lookup

        def synchronized_lookup(folder, key):
            observed = real_lookup(folder, key)
            if observed is None:
                rendezvous.wait()
            return observed

        with patch.object(sys.modules[__name__], "lookup", synchronized_lookup):
            with ThreadPoolExecutor(max_workers=2) as pool:
                futures = [pool.submit(run, self.folder) for _ in range(2)]
                results = [future.result(timeout=10) for future in futures]
        self.assertEqual([r["action"] for r in results], ["submitted", "submitted"])
        self.assertEqual([r["status"] for r in results], ["DONE", "DONE"])
        receipt = results[0]["receipt"]
        self.assertEqual(results[1]["receipt"], receipt)
        self.assertEqual(count(self.folder), 1)
        self.assertEqual(lookup(self.folder, OP), (PAYLOAD, receipt))
        self.assertEqual(run(self.folder), {"status": "DONE", "action": "verified", "receipt": receipt})

    def test_two_workers_conflicting_intent(self):
        init(self.folder)
        rendezvous = Barrier(2, timeout=5)

        def attempt(payload):
            rendezvous.wait()
            try:
                return payload, submit(self.folder, OP, payload), None
            except ValueError as error:
                return payload, None, str(error)

        with ThreadPoolExecutor(max_workers=2) as pool:
            futures = [pool.submit(attempt, payload) for payload in (PAYLOAD, "different intent")]
            results = [future.result(timeout=10) for future in futures]
        winners = [row for row in results if row[2] is None]
        losers = [row for row in results if row[2] is not None]
        self.assertEqual(len(winners), 1)
        self.assertEqual(len(losers), 1)
        self.assertEqual(losers[0][2], "same key, different intent")
        self.assertEqual(count(self.folder), 1)
        self.assertEqual(lookup(self.folder, OP), winners[0][:2])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--folder", type=Path)
    parser.add_argument("--fault", choices=["before-submit", "after-commit"])
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    elif args.folder:
        print(json.dumps(run(args.folder, args.fault), indent=2))
    else:
        with tempfile.TemporaryDirectory() as folder:
            print(json.dumps([demo(Path(folder) / fault, fault) for fault in ("before-submit", "after-commit")], indent=2))
