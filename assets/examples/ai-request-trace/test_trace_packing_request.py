"""Check the local trace contract without telemetry infrastructure."""
import unittest

from trace_packing_request import replay


class TraceTests(unittest.TestCase):
    def test_three_paths(self):
        expected = {
            "complete": ("found", "found", "reservation_confirmed"),
            "tool-timeout": ("found", "timeout", "reservation_unverified"),
            "no-evidence": ("empty", None, "reservation_unverified"),
        }
        for case, (search, read, final) in expected.items():
            with self.subTest(case=case):
                events = list(replay(case))
                steps = [("packing.request", final), ("evidence.search", search)]
                if read:
                    steps += [("model.plan", "stubbed_selection"), ("reservation.read", read)]
                steps.append(("response.route", final))
                self.assertEqual([(e["step"], e["result"]) for e in events], steps)
                self.assertEqual(len({e["trace_id"] for e in events}), 1)
                self.assertEqual(len({e["span_id"] for e in events}), len(events))
                self.assertIsNone(events[0]["parent_span_id"])
                for i, event in enumerate(events):
                    self.assertEqual(
                        set(event), {"trace_id", "span_id", "parent_span_id", "step", "result", "revision"}
                    )
                    if i:
                        self.assertEqual(event["parent_span_id"], events[0]["span_id"])

    def test_two_requests_are_not_joined(self):
        first = next(replay("complete"))
        second = next(replay("complete"))
        self.assertNotEqual(first["trace_id"], second["trace_id"])


if __name__ == "__main__":
    unittest.main()
