"""Regression tests for the local replay experiment. Run with python3 -m unittest -v."""

import sqlite3
import subprocess
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier

from replay_station import JOURNAL, connect, initialize, lose_reply_after_commit, missing_ids, receive


class ReplayTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "station.sqlite"
        with closing(connect(self.path)) as db:
            initialize(db)

    def test_lost_reply_survives_restart(self):
        event = JOURNAL[2]
        with closing(connect(self.path)) as db:
            with self.assertRaises(TimeoutError):
                lose_reply_after_commit(db, event)
        with closing(connect(self.path)) as db:
            self.assertEqual(receive(db, event), "duplicate")
            self.assertEqual(list(db.execute("SELECT * FROM totals")), [("B", 1)])

    def test_late_arrival_and_clock_uncertainty(self):
        with closing(connect(self.path)) as db:
            for event in (JOURNAL[2], JOURNAL[0], JOURNAL[1]):
                receive(db, event)
            self.assertEqual(dict(db.execute("SELECT * FROM totals")), {"A": 1, "B": 1, "review": 1})
            self.assertEqual(missing_ids(db, JOURNAL), [(JOURNAL[3].producer, "E4")])
            receive(db, JOURNAL[3])
            self.assertEqual(missing_ids(db, JOURNAL), [])

    def test_handover_instant_belongs_to_b(self):
        with closing(connect(self.path)) as db:
            receive(db, replace(JOURNAL[0], measured_s=-1, error_s=1))
            receive(db, replace(JOURNAL[1], measured_s=0, error_s=0))
            self.assertEqual(dict(db.execute("SELECT * FROM totals")), {"review": 1, "B": 1})

    def test_id_collision_survives_restart_and_preserves_original(self):
        event = JOURNAL[2]
        altered = replace(event, measured_s=5)
        with closing(connect(self.path)) as db:
            receive(db, event)
            self.assertEqual(receive(db, altered), "conflict")
        with closing(connect(self.path)) as db:
            self.assertEqual(receive(db, altered), "conflict")
            self.assertEqual(receive(db, event), "duplicate")
            self.assertEqual(list(db.execute("SELECT * FROM totals")), [("B", 1)])
            self.assertEqual(list(db.execute("SELECT measured_s FROM ledger")), [(4,)])
            self.assertEqual(list(db.execute("SELECT measured_s FROM conflicts")), [(5,)])

    def test_error_between_writes_rolls_back_and_retry_works(self):
        event = JOURNAL[0]
        with closing(connect(self.path)) as db:
            db.execute("""CREATE TEMP TRIGGER fail_effect BEFORE INSERT ON totals
                          BEGIN SELECT RAISE(ABORT, 'simulated failure before effect'); END""")
            with self.assertRaisesRegex(sqlite3.IntegrityError, "simulated failure"):
                receive(db, event)
            self.assertEqual(list(db.execute("SELECT * FROM ledger")), [])
            self.assertEqual(list(db.execute("SELECT * FROM totals")), [])
        with closing(connect(self.path)) as db:
            self.assertEqual(receive(db, event), "accepted")
            self.assertEqual(list(db.execute("SELECT * FROM totals")), [("A", 1)])

    def test_process_exit_before_commit_can_replay(self):
        # Stop a separate receiver after its ledger insert, during the totals insert.
        child = """
import os
import sys
from replay_station import JOURNAL, connect, receive

db = connect(sys.argv[1])
db.create_function("stop_receiver", 0, lambda: os._exit(73))
db.execute("CREATE TEMP TRIGGER stop BEFORE INSERT ON totals "
           "BEGIN SELECT stop_receiver(); END")
receive(db, JOURNAL[0])
"""
        result = subprocess.run(
            [sys.executable, "-B", "-c", child, str(self.path)],
            cwd=Path(__file__).resolve().parent, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode, 73, result.stderr)
        with closing(connect(self.path)) as db:
            self.assertEqual(list(db.execute("SELECT * FROM ledger")), [])
            self.assertEqual(list(db.execute("SELECT * FROM totals")), [])
            self.assertEqual(receive(db, JOURNAL[0]), "accepted")
            self.assertEqual(list(db.execute("SELECT * FROM totals")), [("A", 1)])

    def test_parallel_redeliveries_have_one_effect(self):
        event = JOURNAL[0]
        together = Barrier(2, timeout=5)

        def deliver():
            with closing(connect(self.path)) as db:
                together.wait()
                return receive(db, event)

        with ThreadPoolExecutor(max_workers=2) as workers:
            tasks = [workers.submit(deliver) for _ in range(2)]
            self.assertCountEqual([task.result() for task in tasks], ["accepted", "duplicate"])
        with closing(connect(self.path)) as db:
            self.assertEqual(list(db.execute("SELECT * FROM totals")), [("A", 1)])

    def test_id_is_scoped_to_producer_run(self):
        event = JOURNAL[0]
        with closing(connect(self.path)) as db:
            self.assertEqual(receive(db, event), "accepted")
            self.assertEqual(receive(db, replace(event, producer="bench-1/run-8")), "accepted")
            self.assertEqual(list(db.execute("SELECT * FROM totals")), [("A", 2)])


if __name__ == "__main__":
    unittest.main()
