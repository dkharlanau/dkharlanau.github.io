"""Module 02: a retry decision lab, not a provider adapter or billing meter."""
import math
import re
import unittest
from datetime import timezone
from email.utils import format_datetime, parsedate_to_datetime


def server_wait(values, wall_now):
    """Accept one delta-seconds or IMF-fixdate field; reject other forms."""
    if not values:
        return 0.0
    if len(values) != 1:
        raise ValueError("ambiguous Retry-After")
    value = values[0].strip(" \t")
    if re.fullmatch(r"[0-9]{1,12}", value):
        return float(value)
    try:
        date = parsedate_to_datetime(value)
        if date.tzinfo is None or format_datetime(date.astimezone(timezone.utc), usegmt=True) != value:
            raise ValueError("unsupported date form")
        return max(0.0, date.timestamp() - wall_now)
    except (ValueError, TypeError, OverflowError, AttributeError) as exc:
        raise ValueError("invalid Retry-After") from exc


def decide(status, headers, *, replay_allowed, attempts_used, reserved,
           budget, per_attempt, remaining, wall_now, jitter):
    """Plan one additional attempt; remaining is from a monotonic deadline.

    All reservations are synthetic integer units, including the first call.
    Jitter is an injected sample in [0, 1], not a random sleep in this lab.
    """
    if (type(replay_allowed) is not bool
            or type(attempts_used) is not int or not 1 <= attempts_used <= 3
            or any(type(v) is not int or v < 0 for v in (reserved, budget, per_attempt))
            or per_attempt == 0 or reserved < attempts_used * per_attempt
            or not all(math.isfinite(v) for v in (remaining, wall_now, jitter))
            or not 0 <= jitter <= 1):
        raise ValueError("invalid policy inputs")
    if not replay_allowed or status not in (429, 503):
        return "NO_REPLAY", None
    if attempts_used >= 3:
        return "ATTEMPT_CAP", None
    if reserved + per_attempt > budget:
        return "BUDGET", None
    try:
        minimum = server_wait(headers, wall_now)
    except ValueError:
        return "BAD_HEADER", None
    ceiling = min(2.0, 0.5 * 2 ** (attempts_used - 1))
    delay = max(minimum, ceiling * jitter)
    # Leave a small teaching allowance for the next attempt; never shorten the
    # server's minimum wait to fit the deadline.
    if delay + 0.25 >= remaining:
        return "DEADLINE", None
    return "RETRY", delay


def example(**changes):
    args = dict(status=503, headers=[], replay_allowed=True, attempts_used=1,
                reserved=4, budget=12, per_attempt=4, remaining=5.0,
                wall_now=0.0, jitter=0.5)
    args.update(changes)
    return decide(**args)


class Tests(unittest.TestCase):
    def test_wait_floor_and_jitter(self):
        self.assertEqual(example(), ("RETRY", 0.25))
        self.assertEqual(example(headers=["2"]), ("RETRY", 2.0))
        self.assertEqual(example(attempts_used=2, reserved=8), ("RETRY", 0.5))

    def test_http_date(self):
        date = "Thu, 01 Jan 1970 00:00:03 GMT"
        self.assertEqual(example(headers=[date], wall_now=1), ("RETRY", 2.0))
        self.assertEqual(example(headers=[date], wall_now=4), ("RETRY", 0.25))

    def test_bad_headers(self):
        for headers in (["-1"], ["0.5"], ["1", "2"], ["1, 2"], ["9" * 100], ["tomorrow"]):
            with self.subTest(headers=headers):
                self.assertEqual(example(headers=headers), ("BAD_HEADER", None))

    def test_deadline(self):
        self.assertEqual(example(headers=["5"]), ("DEADLINE", None))
        self.assertEqual(example(remaining=0.5), ("DEADLINE", None))
        self.assertEqual(example(remaining=-1), ("DEADLINE", None))

    def test_replay_authority(self):
        self.assertEqual(example(replay_allowed=False), ("NO_REPLAY", None))
        self.assertEqual(example(status=401), ("NO_REPLAY", None))
        self.assertEqual(example(status="NO_DONE"), ("NO_REPLAY", None))
        self.assertEqual(example(status=429), ("RETRY", 0.25))

    def test_replay_authority_type(self):
        for value in ("false", "0", 1, 0, None, []):
            with self.subTest(value=value), self.assertRaises(ValueError):
                example(replay_allowed=value)

    def test_budget_and_attempt_cap(self):
        self.assertEqual(example(budget=7), ("BUDGET", None))
        self.assertEqual(example(attempts_used=3, reserved=12), ("ATTEMPT_CAP", None))
        self.assertEqual(example(budget=8), ("RETRY", 0.25))

    def test_invalid_inputs(self):
        for changes in ({"remaining": float("nan")}, {"jitter": 1.1}, {"reserved": 0}, {"per_attempt": 0}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                example(**changes)


if __name__ == "__main__":
    unittest.main()
