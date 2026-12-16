"""Independent checks for the four experiments in the receiving lab."""
import unittest
from shift import READINGS, SCAN, intake, resume, review, search


class ShiftTests(unittest.TestCase):
    def test_label_is_a_candidate(self):
        self.assertEqual([intake(row) for row in READINGS],
                         ["BAD_SHAPE", "CHECK_LABEL", "LOOK_UP_RECEIPT"])
        for malformed in (None, {"tray": "T6"}, dict(SCAN, release=True), dict(SCAN, units=True)):
            self.assertEqual(intake(malformed), "BAD_SHAPE")

    def test_depth_is_different_from_context_size(self):
        two = search(2)
        three = search(3)
        self.assertEqual(two["merged"], ["D2", "Q2a", "Q2b"])
        self.assertEqual(two["kept"], ["Q2a", "D2"])
        self.assertFalse(two["complete"])
        self.assertEqual(three["kept"], ["Q2a", "Q2b"])
        self.assertTrue(three["complete"])
        self.assertEqual(len(two["context"]), len(three["context"]))

    def test_saved_decision_does_not_survive_a_revision(self):
        changed = resume()
        self.assertEqual(changed["status"], "REVIEW_AGAIN")
        self.assertEqual((changed["saved"]["eligible"], changed["fresh"]["eligible"]), (120, 100))
        self.assertEqual(resume(("08:50", 9, "released"))["status"], "REVIEW_AGAIN")
        self.assertEqual(resume(("08:50", 8, "released"))["status"], "UNCHANGED")

    def test_missing_conflicting_and_unauthorized_results(self):
        for observation in (None, ("08:50", 7, "released"), ("08:50", 9, "unavailable")):
            self.assertEqual(resume(observation), {"status": "VERIFY_QUALITY"})
        self.assertEqual(resume(("08:50", 8, "hold")), {"status": "CONFLICT"})
        self.assertEqual(resume(permitted=False), {"status": "DENY"})

    def test_counterexample_at_0850(self):
        self.assertEqual(review(), {
            "reuse": {"counts": [100, 120, 120], "correct": 2, "unsafe_at": ["08:50"]},
            "recheck": {"counts": [100, 120, 100], "correct": 3, "unsafe_at": []},
        })


if __name__ == "__main__":
    unittest.main()
