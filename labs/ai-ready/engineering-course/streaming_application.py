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
import retry_policy
import streaming


def worker(record, model, port):
    try:
        text, frames = streaming.fetch(application.request_payload(record, model), port)
        proposal = application.validate(application.parse(text), record)
        return {"proposal": proposal, "frames": frames}
    except streaming.HTTPFailure as exc:
        return {"reason": str(exc), "http_status": exc.status, "retry_after": exc.retry_after}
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


def run(bp, model, port=11434, *, seconds=5, attempts=1, retry_fixture=False,
        budget=12, per_attempt=4, jitter=0.5):
    """Reserve before each attempt; replay only under the explicit fixture contract."""
    if (type(retry_fixture) is not bool
            or not math.isfinite(seconds) or seconds <= 0 or type(attempts) is not int
            or not 1 <= attempts <= 3 or (attempts > 1 and not retry_fixture)
            or type(budget) is not int or budget < 0
            or type(per_attempt) is not int or per_attempt <= 0
            or not math.isfinite(jitter) or not 0 <= jitter <= 1):
        raise ValueError("invalid budget or retry contract")
    deadline = time.monotonic() + seconds
    record = application.read_record(bp)
    result = {"bp": bp, "business_status": application.decide(record), "attempts": [],
              "reserved_units": 0}
    for index in range(attempts):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            result.update(model_status="REJECTED", reason="DEADLINE")
            return result
        if result["reserved_units"] + per_attempt > budget:
            result.update(model_status="REJECTED", reason="BUDGET")
            return result
        # A timed-out or failed call may have consumed resources. Do not refund it.
        result["reserved_units"] += per_attempt
        outcome = attempt(record, model, port, remaining)
        if time.monotonic() >= deadline:
            outcome = {"reason": "DEADLINE"}
        reason = outcome.get("reason")
        result["attempts"].append(reason or "ACCEPTED")
        if reason is None:
            result.update(model_status="ACCEPTED", **outcome)
            return result
        status = outcome.get("http_status")
        if not retry_fixture or status not in (429, 503):
            break
        if index + 1 >= attempts:
            result["retry_stop"] = "ATTEMPT_CAP"
            break
        decision, delay = retry_policy.decide(
            status, outcome["retry_after"], replay_allowed=retry_fixture,
            attempts_used=index + 1, reserved=result["reserved_units"],
            budget=budget, per_attempt=per_attempt, remaining=deadline - time.monotonic(),
            wall_now=time.time(), jitter=jitter)
        if decision != "RETRY":
            result["retry_stop"] = decision
            break
        time.sleep(delay)
        # The loop rechecks the original deadline and reserves before sending.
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

    def test_retry_after_observed_at_server(self):
        observed, times = [], []
        with streaming.server(b'', responses=[(429, b'limited', ['1']), (200, streaming.GOOD)],
                              observed=observed, observed_times=times) as port:
            result = run("100", "scripted", port, attempts=2, retry_fixture=True, budget=8)
        self.assertEqual(observed, [429, 200])
        self.assertGreaterEqual(times[1] - times[0], 1.0)
        self.assertEqual(result["reserved_units"], 8)
        self.assertEqual(result["model_status"], "ACCEPTED")

    def test_refusal_prevents_second_request(self):
        for fields, budget, expected in ((['0'], 7, 'BUDGET'), (['30'], 12, 'DEADLINE'),
                                         (['0', '0'], 12, 'BAD_HEADER')):
            with self.subTest(expected=expected):
                observed = []
                with streaming.server(b'', responses=[(503, b'busy', fields), (200, streaming.GOOD)],
                                      observed=observed) as port:
                    result = run("100", "scripted", port, attempts=2, retry_fixture=True, budget=budget)
                self.assertEqual(observed, [503])
                self.assertEqual(result["retry_stop"], expected)
                self.assertEqual(result["reserved_units"], 4)
                self.assertNotIn("proposal", result)
                self.assertEqual(result["business_status"], "MISMATCH")

    def test_first_reservation_precedes_send(self):
        observed = []
        with streaming.server(streaming.GOOD, observed=observed) as port:
            result = run("100", "scripted", port, budget=3)
        self.assertEqual(observed, [])
        self.assertEqual(result["reason"], "BUDGET")
        self.assertEqual(result["reserved_units"], 0)
        self.assertEqual(result["attempts"], [])

    def test_deadline_after_wait(self):
        from unittest.mock import patch
        with patch(__name__ + ".attempt", return_value={"reason": "HTTP_503", "http_status": 503,
                                                         "retry_after": []}) as send, \
                patch(__name__ + ".time.monotonic", side_effect=[0, 0, 1, 1, 6]), \
                patch(__name__ + ".time.sleep") as wait:
            result = run("100", "scripted", attempts=2, retry_fixture=True)
        send.assert_called_once()
        wait.assert_called_once_with(0.25)
        self.assertEqual(result["reason"], "DEADLINE")
        self.assertEqual(result["reserved_units"], 4)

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

    def test_retry_authority_type_before_send(self):
        for value in ("false", "0", 1, 0, None, []):
            with self.subTest(value=value):
                observed = []
                with streaming.server(streaming.GOOD, observed=observed) as port:
                    with self.assertRaises(ValueError):
                        run("100", "scripted", port, attempts=1, retry_fixture=value)
                self.assertEqual(observed, [])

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
