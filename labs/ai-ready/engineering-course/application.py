"""Module 02: local HTTP contract. Synthetic records only; Python 3.10+."""
import argparse
import http.client
import json
import unittest
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from lab import decide, read_record

LIMIT = 65536
STATUSES = ["MATCH", "MISMATCH", "INSUFFICIENT"]


class Failure(Exception):
    pass


def parse(text):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise Failure("DUPLICATE_KEY")
            result[key] = value
        return result
    try:
        return json.loads(text, object_pairs_hook=pairs)
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise Failure("INVALID_JSON") from exc


def validate(proposal, record):
    if not isinstance(proposal, dict) or set(proposal) != {"status", "evidence"}:
        raise Failure("SCHEMA")
    if proposal["status"] not in STATUSES or not isinstance(proposal["evidence"], list):
        raise Failure("SCHEMA")
    if proposal["evidence"] != ["record:" + record["bp"]]:
        raise Failure("EVIDENCE")
    if proposal["status"] != decide(record):
        raise Failure("SEMANTIC_MISMATCH")
    return {"status": proposal["status"], "evidence": proposal["evidence"]}


def request_payload(record, model):
    schema = {"type": "object", "properties": {"status": {"enum": STATUSES},
              "evidence": {"type": "array", "items": {"type": "string"}}},
              "required": ["status", "evidence"], "additionalProperties": False}
    return {"model": model, "stream": False, "format": schema,
            "messages": [{"role": "system", "content": "Propose status and exact record reference. Null means insufficient evidence. Return only the requested JSON."},
                         {"role": "user", "content": json.dumps(record)}]}


def ollama(record, model, port=11434, timeout=5):
    # Fixed loopback host; http.client does not follow redirects or use proxy settings.
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=timeout)
    try:
        connection.request("POST", "/api/chat", json.dumps(request_payload(record, model)),
                           {"Content-Type": "application/json"})
        response = connection.getresponse()
        if response.status != 200:
            raise Failure(f"HTTP_{response.status}")
        raw = response.read(LIMIT + 1)
        if len(raw) > LIMIT:
            raise Failure("RESPONSE_LIMIT")
    except TimeoutError as exc:
        raise Failure("TIMEOUT") from exc
    except (OSError, http.client.HTTPException) as exc:
        raise Failure("TRANSPORT") from exc
    finally:
        connection.close()
    envelope = parse(raw)
    if not isinstance(envelope, dict) or envelope.get("done") is not True or envelope.get("error"):
        raise Failure("INCOMPLETE")
    message = envelope.get("message")
    if not isinstance(message, dict) or message.get("role") != "assistant" or not isinstance(message.get("content"), str):
        raise Failure("ENVELOPE")
    if envelope.get("done_reason") == "length":
        raise Failure("INCOMPLETE")
    return validate(parse(message["content"]), record)


def run(bp, adapter):
    record = read_record(bp)
    result = {"bp": bp, "business_status": decide(record)}
    try:
        result["proposal"] = validate(adapter(record), record)
        result["model_status"] = "ACCEPTED"
    except Failure as exc:
        result.update(model_status="REJECTED", reason=str(exc))
    return result


def envelope(proposal, done=True):
    return json.dumps({"done": done, "message": {"role": "assistant", "content": json.dumps(proposal)}}).encode()


@contextmanager
def fake(status, body):
    """A real HTTP server with scripted responses; not a model."""
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            if self.path != "/api/chat" or data.get("stream") is not False:
                self.send_error(400)
                return
            self.send_response(status)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass
    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
        thread.start()
        try:
            yield server.server_port
        finally:
            server.shutdown()
            thread.join()


GOOD = {"status": "MISMATCH", "evidence": ["record:100"]}
SCENARIOS = {
    "ok": (200, envelope(GOOD)),
    "wrong": (200, envelope({**GOOD, "status": "MATCH"})),
    "extra": (200, envelope({**GOOD, "trace": []})),
    "missing": (200, envelope({**GOOD, "evidence": []})),
    "bad-json": (200, b"not json"),
    "incomplete": (200, envelope(GOOD, False)),
    "unavailable": (503, b"unavailable"),
    "oversize": (200, b"x" * (LIMIT + 1)),
}


def demo(name):
    with fake(*SCENARIOS[name]) as port:
        return run("100", lambda record: ollama(record, "scripted", port))


class Tests(unittest.TestCase):
    def test_http_cases(self):
        expected = {"ok": None, "wrong": "SEMANTIC_MISMATCH", "extra": "SCHEMA",
                    "missing": "EVIDENCE", "bad-json": "INVALID_JSON", "incomplete": "INCOMPLETE",
                    "unavailable": "HTTP_503", "oversize": "RESPONSE_LIMIT"}
        for name, reason in expected.items():
            with self.subTest(name=name):
                result = demo(name)
                self.assertEqual(result.get("reason"), reason)
                self.assertEqual(result["business_status"], "MISMATCH")
                self.assertEqual("proposal" in result, reason is None)

    def test_missing_source(self):
        result = run("300", lambda _: {"status": "INSUFFICIENT", "evidence": ["record:300"]})
        self.assertEqual(result["model_status"], "ACCEPTED")

    def test_duplicate(self):
        with self.assertRaisesRegex(Failure, "DUPLICATE_KEY"):
            parse('{"status":"MATCH","status":"MISMATCH"}')

    def test_no_authority(self):
        result = run("100", lambda _: {**GOOD, "business_status": "MATCH"})
        self.assertEqual(result["business_status"], "MISMATCH")
        self.assertEqual(result["reason"], "SCHEMA")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--scenario", choices=SCENARIOS, default="ok")
    parser.add_argument("--ollama", metavar="MODEL")
    parser.add_argument("--bp", default="100")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    else:
        result = run(args.bp, lambda record: ollama(record, args.ollama)) if args.ollama else demo(args.scenario)
        print(json.dumps(result, indent=2))
