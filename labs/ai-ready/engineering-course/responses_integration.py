"""Compose the native response receipt with the existing business validator.
All requests in this lab go to a scripted loopback server, not a model.
"""
import argparse
import http.client
import json
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

from application import Failure, parse, run
from responses_probe import LIMIT, RECORD, exchange, fixture, payload


def assess(receipt):
    """Keep the deterministic outcome, model acceptance and usage separate."""
    def adapter(record):
        if record != RECORD:
            raise Failure("RECORD_CHANGED")
        if receipt["state"] != "CANDIDATE":
            raise Failure(receipt["state"])
        return parse(receipt["text"])

    result = run(RECORD["bp"], adapter)
    return {**result, "receipt_state": receipt["state"],
            "response_id": receipt.get("response_id"), "usage": receipt["usage"]}


def candidate(text):
    return fixture({"type": "output_text", "text": text})


def wire(value):
    return json.dumps(value).encode()


def scenarios():
    good = wire(fixture())
    return {
        "correct": (200, good, len(good)),
        "wrong_status": (200, wire(candidate('{"status":"MATCH","evidence":["record:100"]}')), None),
        "wrong_evidence": (200, wire(candidate('{"status":"MISMATCH","evidence":["record:999"]}')), None),
        "duplicate_key": (200, wire(candidate('{"status":"MATCH","status":"MISMATCH","evidence":["record:100"]}')), None),
        "invalid_json": (200, wire(candidate('not JSON')), None),
        "refused": (200, wire(fixture({"type": "refusal", "refusal": "fixture"})), None),
        "incomplete": (200, wire(fixture(status="incomplete")), None),
        "no_usage": (200, wire(fixture(status="failed", usage=None)), None),
        "http_503": (503, b"unavailable", None),
        "truncated": (200, good, len(good) + 20),
        "oversized": (200, b"x" * (LIMIT + 1), None),
        "disconnected": (None, b"", None),
    }


def observe(name):
    status, body, declared_length = scenarios()[name]
    seen = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            seen.append((self.path, self.headers.get("Authorization"),
                         json.loads(self.rfile.read(int(self.headers["Content-Length"])))))
            if status is None:
                self.close_connection = True
                return
            self.send_response(status)
            self.send_header("Content-Length", str(len(body) if declared_length is None else declared_length))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": .01})
        thread.start()
        try:
            receipt = exchange(http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=2), "fixture")
        finally:
            server.shutdown()
            thread.join()
    if seen != [("/v1/responses", None, payload("fixture"))]:
        raise AssertionError("Unexpected request count, path, credentials or payload")
    return {"scenario": name, "requests": len(seen), **assess(receipt)}


class Tests(unittest.TestCase):
    def test_correct(self):
        row = observe("correct")
        self.assertEqual(row["model_status"], "ACCEPTED")
        self.assertEqual(row["proposal"], {"status": "MISMATCH", "evidence": ["record:100"]})
        self.assertEqual(row["usage"]["total_tokens"], 50)
        self.assertEqual(row["requests"], 1)

    def test_valid_receipt_wrong_proposal(self):
        expected = {"wrong_status": "SEMANTIC_MISMATCH", "wrong_evidence": "EVIDENCE",
                    "duplicate_key": "DUPLICATE_KEY", "invalid_json": "INVALID_JSON"}
        for name, reason in expected.items():
            with self.subTest(name=name):
                row = observe(name)
                self.assertEqual(row["receipt_state"], "CANDIDATE")
                self.assertEqual(row["usage"]["total_tokens"], 50)
                self.assert_rejected(row, reason)

    def test_provider_failure_with_usage(self):
        for name, reason in (("refused", "REFUSED"), ("incomplete", "NOT_COMPLETED")):
            with self.subTest(name=name):
                row = observe(name)
                self.assertEqual(row["usage"]["total_tokens"], 50)
                self.assert_rejected(row, reason)

    def test_unknown_usage(self):
        expected = {"no_usage": "NOT_COMPLETED", "http_503": "HTTP_503",
                    "truncated": "INVALID_RECEIPT", "oversized": "INVALID_RECEIPT",
                    "disconnected": "TRANSPORT_UNKNOWN"}
        for name, reason in expected.items():
            with self.subTest(name=name):
                row = observe(name)
                self.assertIsNone(row["usage"])
                self.assert_rejected(row, reason)

    def assert_rejected(self, row, reason):
        self.assertEqual(row["model_status"], "REJECTED")
        self.assertEqual(row["reason"], reason)
        self.assertEqual(row["business_status"], "MISMATCH")
        self.assertNotIn("proposal", row)
        self.assertEqual(row["requests"], 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__], verbosity=2)
    else:
        print(json.dumps([observe(name) for name in scenarios()], indent=2))
