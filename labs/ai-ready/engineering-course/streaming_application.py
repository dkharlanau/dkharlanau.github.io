"""Module 02: validated streaming with a bounded client-side wait."""
import argparse
import json
import math
import subprocess
import sys
import time
import unittest
from pathlib import Path

import application
import streaming


def worker(record, model, port):
    try:
        text, frames = streaming.fetch(application.request_payload(record, model), port)
        proposal = application.validate(application.parse(text), record)
        return {"proposal": proposal, "frames": frames}
    except (streaming.StreamFailure, application.Failure) as exc:
        return {"reason": str(exc)}


def attempt(record, model, port, remaining):
    # No shell; only this trusted, bounded worker is executed.
    try:
        child = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--worker"],
                               input=json.dumps([record, model, port]), text=True,
                               capture_output=True, timeout=remaining)
    except subprocess.TimeoutExpired:
        return {"reason": "DEADLINE"}
    except OSError:
        return {"reason": "WORKER_FAILURE"}
    if child.returncode != 0:
        return {"reason": "WORKER_FAILURE"}
    return json.loads(child.stdout)


def run(bp, model, port=11434, *, seconds=5, attempts=1, retry_fixture=False):
    """Retry only an explicitly known scripted, read-only 503 contract."""
    if (not math.isfinite(seconds) or seconds <= 0 or type(attempts) is not int
            or not 1 <= attempts <= 3 or (attempts > 1 and not retry_fixture)):
        raise ValueError("invalid budget or retry contract")
    deadline = time.monotonic() + seconds
    record = application.read_record(bp)
    result = {"bp": bp, "business_status": application.decide(record), "attempts": []}
    for _ in range(attempts):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            result.update(model_status="REJECTED", reason="DEADLINE")
            return result
        outcome = attempt(record, model, port, remaining)
        # A late result cannot become accepted, even if the worker returned it.
        if time.monotonic() >= deadline:
            outcome = {"reason": "DEADLINE"}
        reason = outcome.get("reason")
        result["attempts"].append(reason or "ACCEPTED")
        if reason is None:
            result.update(model_status="ACCEPTED", **outcome)
            return result
        if reason != "HTTP_503" or not retry_fixture:
            break
    result.update(model_status="REJECTED", reason=reason)
    return result


class Tests(unittest.TestCase):
    def test_correct_and_wrong(self):
        for status, expected in (("MISMATCH", "ACCEPTED"), ("MATCH", "REJECTED")):
            text = json.dumps({"status": status, "evidence": ["record:100"]})
            with streaming.server(streaming.frame(text, done=True)) as port:
                result = run("100", "scripted", port)
            self.assertEqual(result["business_status"], "MISMATCH")
            self.assertEqual(result["model_status"], expected)
            if expected == "REJECTED":
                self.assertEqual(result["reason"], "SEMANTIC_MISMATCH")
                self.assertNotIn("proposal", result)

    def test_incomplete_is_not_retried(self):
        with streaming.server(streaming.PREFIX) as port:
            result = run("100", "scripted", port, attempts=3, retry_fixture=True)
        self.assertEqual(result["attempts"], ["NO_DONE"])
        self.assertNotIn("proposal", result)

    def test_retry_cap_and_default(self):
        with streaming.server(b"unavailable", status=503) as port:
            single = run("100", "scripted", port)
            bounded = run("100", "scripted", port, attempts=3, retry_fixture=True)
        self.assertEqual(single["attempts"], ["HTTP_503"])
        self.assertEqual(bounded["attempts"], ["HTTP_503"] * 3)
        self.assertEqual(bounded["model_status"], "REJECTED")

    def test_server_counted_recovery(self):
        for enabled, expected in ((False, [503]), (True, [503, 200])):
            observed = []
            with streaming.server(b'', responses=[(503, b'unavailable'), (200, streaming.GOOD)],
                                  observed=observed) as port:
                result = run("100", "scripted", port, attempts=2 if enabled else 1,
                             retry_fixture=enabled)
            self.assertEqual(observed, expected)
            self.assertEqual(result["attempts"], ["HTTP_503", "ACCEPTED"] if enabled else ["HTTP_503"])
            self.assertEqual("proposal" in result, enabled)
            self.assertEqual(result["business_status"], "MISMATCH")

    def test_recovery_does_not_bypass_validation(self):
        wrong = streaming.frame('{"status":"MATCH","evidence":["record:100"]}', done=True)
        observed = []
        with streaming.server(b'', responses=[(503, b'unavailable'), (200, wrong), (200, streaming.GOOD)],
                              observed=observed) as port:
            result = run("100", "scripted", port, attempts=3, retry_fixture=True)
        self.assertEqual(observed, [503, 200])
        self.assertEqual(result["attempts"], ["HTTP_503", "SEMANTIC_MISMATCH"])
        self.assertNotIn("proposal", result)
        self.assertEqual(result["business_status"], "MISMATCH")

    def test_slow_drip_versus_total_deadline(self):
        # Each write is 0.25 s apart; the full response takes over 3 s.
        # The socket inactivity timeout is 2 s, so a direct read can finish.
        observed = []
        with streaming.server(streaming.GOOD, observed=observed, interval=0.25) as port:
            start = time.monotonic()
            content, frames = streaming.fetch({}, port)
            self.assertGreater(time.monotonic() - start, 3)
        self.assertEqual((content, frames), (streaming.PROPOSAL, 3))
        self.assertEqual(observed, [200])

        observed = []
        with streaming.server(streaming.GOOD, observed=observed, interval=0.25) as port:
            start = time.monotonic()
            result = run("100", "scripted", port, seconds=1.5, attempts=3, retry_fixture=True)
            elapsed = time.monotonic() - start
        self.assertEqual(observed, [200])
        self.assertEqual(result["attempts"], ["DEADLINE"])
        self.assertNotIn("proposal", result)
        self.assertEqual(result["business_status"], "MISMATCH")
        # Broad diagnostic bound; excludes fixture shutdown, not a real-time SLA.
        self.assertLess(elapsed, 3)

    def test_deadline_rejects_late_output(self):
        from unittest.mock import patch
        with patch(__name__ + ".attempt", return_value={"proposal": {}, "frames": 1}), \
                patch(__name__ + ".time.monotonic", side_effect=[0, 0, 6]):
            result = run("100", "scripted", seconds=5)
        self.assertEqual(result["attempts"], ["DEADLINE"])
        self.assertNotIn("proposal", result)

    def test_budget(self):
        for options in ({"seconds": float("nan")}, {"seconds": 0}, {"attempts": 4},
                        {"attempts": 2}):
            with self.assertRaises(ValueError):
                run("100", "scripted", **options)

    def test_real_child_timeout(self):
        # Test the supervisor against a real slow child, independently of socket I/O.
        from unittest.mock import patch
        real_run = subprocess.run
        def slow(*args, **kwargs):
            return real_run([sys.executable, "-c", "import time; time.sleep(2)"], **kwargs)
        with patch(__name__ + ".subprocess.run", side_effect=slow):
            result = run("100", "scripted", seconds=0.1)
        self.assertEqual(result["attempts"], ["DEADLINE"])
        self.assertNotIn("proposal", result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--ollama", metavar="LOCAL_MODEL")
    parser.add_argument("--bp", default="100")
    parser.add_argument("--seconds", type=float, default=5)
    args = parser.parse_args()
    if args.worker:
        print(json.dumps(worker(*json.load(sys.stdin))))
    elif args.self_test:
        unittest.main(argv=[__file__])
    elif args.ollama:
        print(json.dumps(run(args.bp, args.ollama, seconds=args.seconds), indent=2))
    else:
        with streaming.server(streaming.GOOD) as port:
            print(json.dumps(run("100", "scripted", port), indent=2))
