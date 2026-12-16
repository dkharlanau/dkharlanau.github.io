"""Executable acceptance criteria for the fictional receiving desk."""
import unittest
from dataclasses import replace

from experiments import investigate, retrieve
from receiving import CASES, Scene, check_note, review_plan, run


class Acceptance(unittest.TestCase):
    def test_route_and_quantity(self):
        for scene in CASES:
            with self.subTest(case=scene.name):
                report = run(scene)
                self.assertEqual(report["action"], scene.expected)
                expected = {"DENY": None, "REFER": 120}.get(scene.expected, 100)
                self.assertEqual(report["eligible"], expected)

    def test_permission_before_read(self):
        for scene in CASES:
            for denied in (replace(scene, permitted=False), replace(scene, request="post")):
                r = run(denied)
                self.assertEqual((r["reads"], r["observations"], r["eligible"]), ([], [], None))
                self.assertEqual(check_note(r, {}), "SKIP")

    def test_identity_time_and_quantity_before_quality(self):
        clear = Scene("fresh", "New observation", "REFER")
        for defect in (dict(receipt=""), dict(tray="T5"), dict(current=False), dict(units=19)):
            r = run(replace(clear, **defect))
            self.assertEqual((r["action"], r["reads"]), ("INVESTIGATE", ["receipt(S6)"]))

    def test_proposal_cannot_override_a_hold(self):
        r = run(Scene("hold", "Quarantine", "WAIT_QA", quality="hold"))
        proposal = {"case": "hold", "action": "WAIT_QA", "rule": "Q2"}
        self.assertEqual(check_note(r, proposal), "ACCEPT")
        for change in (dict(case="clear"), dict(rule="P1"), dict(action="REFER"), dict(text="ship")):
            self.assertEqual(check_note(r, {**proposal, **change}), "FALLBACK")

    def test_stop_and_tool_order(self):
        r = run(Scene("fresh", "New observation", "REFER"))
        self.assertEqual(review_plan(r, ["quality(T6)"])["allowed"], [])
        self.assertEqual(review_plan(r, r["reads"])["stop"], "DONE")
        extra = review_plan(r, r["reads"] + ["post(S6)"])
        self.assertEqual(extra, {"allowed": r["reads"], "stop": "EXTRA_BLOCKED"})

    def test_two_read_investigation(self):
        def adaptive(observed):
            if not observed:
                return "device"
            return "ledger" if observed["device"].startswith("S6 sent") else "queue"

        self.assertEqual(investigate("A", adaptive)[0], "POSTED")
        self.assertEqual(investigate("B", adaptive)[0], "CHECK_SYNC")
        self.assertEqual(investigate("A", lambda _: "post"), ("BLOCKED", {}))
        self.assertEqual(investigate("B", lambda _: "device")[0], "BLOCKED")
        self.assertEqual(investigate("B", lambda _: "stop"), ("UNRESOLVED", {}))
        fixed = iter(["device", "ledger"])
        self.assertEqual(investigate("B", lambda _: next(fixed))[0], "UNRESOLVED")

    def test_policy_needs_two_clauses(self):
        query = "tray T6 count quality"
        self.assertEqual([k for k, _ in retrieve(query, 2)], ["Q2a", "Q2b"])
        self.assertEqual(len(retrieve(query, 1)), 1)
        self.assertEqual(retrieve("unrelated", 2), [])


if __name__ == "__main__":
    unittest.main()
