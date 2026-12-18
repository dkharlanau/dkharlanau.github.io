"""Lesson 2: count simulated sends after a lost reply. No network or mail."""
import unittest


class MailLog:
    def __init__(self, readable=True):
        self.readable = readable
        self.sends = []  # One entry per committed send, including duplicates.

    def submit(self, request_id, outcome):
        if outcome == "lost_before":
            raise TimeoutError("The service did not record a send.")
        self.sends.append(request_id)
        if outcome == "lost_after":
            raise TimeoutError("The service recorded the send before the reply was lost.")

    def lookup(self, request_id):
        if not self.readable:
            raise PermissionError("The caller cannot read the sending log.")
        return request_id in self.sends


def after_timeout(mail, request_id):
    try:
        if mail.lookup(request_id):
            return "confirmed"
    except PermissionError:
        pass
    # No matching record is not proof of failure: a send could still be pending.
    return "unknown"


def replay(outcome, readable=True, check_first=True):
    mail = MailLog(readable)
    mail.sends.append("other-booking")  # A record that must not match this request.
    request_id = "booking-42"
    try:
        mail.submit(request_id, outcome)
        status = "confirmed"
    except TimeoutError:
        if check_first:
            status = after_timeout(mail, request_id)
        else:  # Intentionally wrong comparison.
            mail.submit(request_id, "normal")
            status = "confirmed"
    return status, mail.sends.count(request_id)


class ReplayTests(unittest.TestCase):
    def test_normal_reply(self):
        self.assertEqual(replay("normal"), ("confirmed", 1))

    def test_committed_send_after_lost_reply(self):
        self.assertEqual(replay("lost_after"), ("confirmed", 1))

    def test_denied_lookup(self):
        self.assertEqual(replay("lost_after", readable=False), ("unknown", 1))

    def test_no_record_for_this_request(self):
        self.assertEqual(replay("lost_before"), ("unknown", 0))

    def test_blind_retry_duplicates(self):
        self.assertEqual(replay("lost_after", check_first=False), ("confirmed", 2))


if __name__ == "__main__":
    for label, outcome, readable, check_first in (
        ("normal reply", "normal", True, True),
        ("reply lost after send", "lost_after", True, True),
        ("same timeout, lookup denied", "lost_after", False, True),
        ("no record for this request", "lost_before", True, True),
        ("reply lost, blind retry", "lost_after", True, False),
    ):
        status, count = replay(outcome, readable, check_first)
        print(f"{label}: {status}; sends={count}")
    unittest.main()
