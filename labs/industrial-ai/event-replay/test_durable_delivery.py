from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import durable_delivery as lab
from replay_station import connect, initialize


class DurableDeliveryTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.source_path = Path(directory.name) / "sender.sqlite"
        self.dest = Path(directory.name) / "receiver.sqlite"
        with closing(connect(self.dest)) as db:
            initialize(db)

    def deliver(self, index, fault="none"):
        with closing(lab.outbox(self.source_path)) as source:
            return lab.deliver(source, self.dest, lab.KEYS[index], fault)

    def pending(self):
        with closing(lab.outbox(self.source_path)) as source:
            return lab.pending(source)

    def test_post_commit_process_exit_and_sender_restart(self):
        self.assertEqual(self.deliver(0, "after"), "crash-after")
        self.assertIn(lab.KEYS[0], self.pending())
        self.assertEqual(lab.summary(self.dest)["counts"], {"A yield": 1})
        self.assertEqual(self.deliver(0), "duplicate")
        self.assertNotIn(lab.KEYS[0], self.pending())
        self.assertEqual(lab.summary(self.dest)["counts"], {"A yield": 1})

    def test_pre_commit_process_exit_and_retry(self):
        self.assertEqual(self.deliver(2, "before"), "crash-before")
        self.assertIn(lab.KEYS[2], self.pending())
        self.assertEqual(lab.summary(self.dest)["counts"], {})
        with closing(connect(self.dest)) as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM totals").fetchone()[0], 0)
        self.assertEqual(self.deliver(2), "accepted")
        self.assertEqual(lab.summary(self.dest)["counts"], {"B yield": 1})

    def test_all_four_and_full_replay(self):
        for index in (3, 1, 0, 2):
            self.assertEqual(self.deliver(index), "accepted")
        before = lab.summary(self.dest)
        self.assertEqual(before, {"counts": lab.EXPECTED, "missing": []})
        self.assertEqual(self.pending(), [])
        for index in range(4):
            self.assertEqual(self.deliver(index), "duplicate")
        self.assertEqual(lab.summary(self.dest), before)

    def test_missing_and_hold_are_separate(self):
        self.deliver(1)
        self.assertEqual(self.deliver(1), "duplicate")
        self.assertEqual(lab.summary(self.dest)["counts"], {"hold": 1})
        self.assertEqual(lab.summary(self.dest)["missing"], [lab.KEYS[i] for i in (0, 2, 3)])
        self.assertEqual(self.pending(), [lab.KEYS[i] for i in (0, 2, 3)])


if __name__ == "__main__":
    unittest.main()
