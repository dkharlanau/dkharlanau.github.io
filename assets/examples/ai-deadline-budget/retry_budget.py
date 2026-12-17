"""Teaching exercise: spend one request budget on a read-only tool and a fallback.

Numbers are practice inputs, not measured latency or defaults for deployment.
"""
import argparse
import json

TOTAL = 1500
REPLY_RESERVE = 200
CALL_LIMIT = 350
BACKOFF = 40
MIN_USEFUL_CALL = 120


def run(spent, first_result):
    available = max(0, TOTAL - REPLY_RESERVE - spent)
    if available < MIN_USEFUL_CALL:
        return {"decision": "unverified", "attempts": 0, "reason": "not_enough_time_for_first_read"}
    first_limit = min(CALL_LIMIT, available)
    if first_result == "denied":
        return {"decision": "unverified", "attempts": 1, "reason": "read_denied"}
    if first_result == "found":
        return {"decision": "reservation_read", "attempts": 1, "reason": "received_data"}
    after_timeout = available - first_limit
    if after_timeout < BACKOFF + MIN_USEFUL_CALL:
        return {
            "decision": "unverified", "attempts": 1, "reason": "not_enough_time_for_retry",
            "before_backoff_ms": after_timeout,
        }
    retry_limit = min(CALL_LIMIT, after_timeout - BACKOFF)
    return {
        "decision": "reservation_read", "attempts": 2, "reason": "second_read_returns_in_exercise",
        "retry_limit_ms": retry_limit, "before_backoff_ms": after_timeout,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--spent", type=int, required=True, help="time already spent in milliseconds")
    p.add_argument("--first", choices=("found", "timeout", "denied"), default="timeout")
    a = p.parse_args()
    if not 0 <= a.spent <= TOTAL:
        p.error(f"--spent must be between 0 and {TOTAL}")
    print(json.dumps(run(a.spent, a.first), indent=2))


if __name__ == "__main__":
    main()
