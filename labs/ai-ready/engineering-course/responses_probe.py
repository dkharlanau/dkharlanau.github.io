"""One non-streaming Responses API request; synthetic data, no default network call."""
import argparse
import http.client
import json
import os
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

CAP = 128
LIMIT = 65536
RECORD = {"bp": "100", "source": "1", "target": "0"}


def payload(model):
    return {"model": model, "input": json.dumps(RECORD),
            "instructions": "Compare source and target exactly; null means insufficient. Return the status and record reference.",
            "store": False, "background": False, "stream": False, "max_output_tokens": CAP,
            "text": {"format": {"type": "json_schema", "name": "triage", "strict": True,
                       "schema": {"type": "object", "additionalProperties": False,
                                  "required": ["status", "evidence"], "properties": {
                                      "status": {"type": "string", "enum": ["MATCH", "MISMATCH", "INSUFFICIENT"]},
                                      "evidence": {"type": "array", "items": {"type": "string"}}}}}}}


def decode(raw):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("DUPLICATE_KEY")
            result[key] = value
        return result
    def reject_constant(_value):
        raise ValueError("NON_JSON_NUMBER")
    if isinstance(raw, (bytes, bytearray)):
        raw = raw.decode("utf-8")
    return json.loads(raw, object_pairs_hook=unique, parse_constant=reject_constant)


def inspect(response):
    if not isinstance(response, dict) or not isinstance(response.get("id"), str) or not response["id"]:
        raise ValueError("ENVELOPE")
    usage = response.get("usage")
    counts = None
    if usage is not None:
        if not isinstance(usage, dict):
            raise ValueError("USAGE")
        counts = {key: usage.get(key) for key in ("input_tokens", "output_tokens", "total_tokens")}
        if (any(type(n) is not int or n < 0 for n in counts.values())
                or counts["input_tokens"] + counts["output_tokens"] != counts["total_tokens"]
                or counts["output_tokens"] > CAP):
            raise ValueError("USAGE")
    result = {"response_id": response["id"], "usage": counts, "text": None}
    status = response.get("status")
    if status != "completed":
        return {**result, "state": "NOT_COMPLETED"}
    if response.get("error") is not None or response.get("incomplete_details") is not None:
        raise ValueError("ENVELOPE")
    output = response.get("output")
    if not isinstance(output, list):
        raise ValueError("OUTPUT")
    texts = []
    refused = False
    for item in output:
        if not isinstance(item, dict):
            raise ValueError("OUTPUT")
        if item.get("type") == "reasoning":
            continue
        if (item.get("type") != "message" or item.get("role") != "assistant"
                or item.get("status") != "completed" or not isinstance(item.get("content"), list)):
            raise ValueError("OUTPUT")
        if item.get("phase") not in (None, "final_answer"):
            raise ValueError("OUTPUT")
        for part in item["content"]:
            if not isinstance(part, dict):
                raise ValueError("OUTPUT")
            if part.get("type") == "refusal" and isinstance(part.get("refusal"), str):
                refused = True
            elif part.get("type") == "output_text" and isinstance(part.get("text"), str):
                texts.append(part["text"])
            else:
                raise ValueError("OUTPUT")
    if refused:
        return {**result, "state": "REFUSED"}
    if len(texts) != 1 or not texts[0].strip():
        raise ValueError("OUTPUT")
    return {**result, "state": "CANDIDATE", "text": texts[0]}


def exchange(connection, model, key=None):
    headers = {"Content-Type": "application/json"}
    if key:
        headers["Authorization"] = "Bearer " + key
    try:
        connection.request("POST", "/v1/responses", json.dumps(payload(model)), headers)
        with connection.getresponse() as response:
            if response.status != 200:
                return {"state": "HTTP_" + str(response.status), "usage": None, "text": None}
            lengths = response.headers.get_all("Content-Length", [])
            encodings = response.headers.get_all("Transfer-Encoding", [])
            # Deliberately narrow: one decimal length or one chunked coding.
            if encodings:
                if lengths or len(encodings) != 1 or encodings[0].strip().lower() != "chunked":
                    raise ValueError("FRAMING")
            elif (len(lengths) != 1 or not lengths[0].strip().isascii()
                  or not lengths[0].strip().isdecimal()):
                raise ValueError("FRAMING")
            raw = response.read(LIMIT + 1)
            if len(raw) > LIMIT:
                raise ValueError("RESPONSE_LIMIT")
            if response.length not in (0, None):
                raise ValueError("TRUNCATED")
            return inspect(decode(raw))
    except (OSError, http.client.HTTPException):
        return {"state": "TRANSPORT_UNKNOWN", "usage": None, "text": None}
    except (ValueError, RecursionError):
        return {"state": "INVALID_RECEIPT", "usage": None, "text": None}
    finally:
        connection.close()


def fixture(part=None, **changes):
    if part is None:
        part = {"type": "output_text", "text": '{"status":"MISMATCH","evidence":["record:100"]}'}
    return {"id": "resp_fixture", "status": "completed", "output": [
        {"type": "reasoning"}, {"type": "message", "role": "assistant", "status": "completed", "content": [part]}],
        "usage": {"input_tokens": 30, "output_tokens": 20, "total_tokens": 50}, **changes}


class Tests(unittest.TestCase):
    def test_candidate_is_not_business_acceptance(self):
        result = inspect(fixture({"type": "output_text", "text": '{"status":"MATCH"}'}))
        self.assertEqual(result["state"], "CANDIDATE")
        self.assertEqual(result["usage"]["total_tokens"], 50)

    def test_terminal_and_refusal(self):
        for response, state in ((fixture(status="incomplete"), "NOT_COMPLETED"),
                                (fixture({"type": "refusal", "refusal": "fixture"}), "REFUSED")):
            with self.subTest(state=state):
                result = inspect(response)
                self.assertEqual(result["state"], state)
                self.assertIsNone(result["text"])
                self.assertEqual(result["usage"]["total_tokens"], 50)
        self.assertIsNone(inspect(fixture(status="failed", usage=None))["usage"])

    def test_unexpected_output(self):
        for output in ([], [{"type": "function_call"}], fixture()["output"] * 2,
                       [{**fixture()["output"][1], "status": "incomplete"}],
                       [{**fixture()["output"][1], "phase": "commentary"}]):
            with self.subTest(output=output), self.assertRaisesRegex(ValueError, "OUTPUT"):
                inspect(fixture(output=output))

    def test_bad_usage_and_duplicate(self):
        for counts in ({"input_tokens": True, "output_tokens": 20, "total_tokens": 21},
                       {"input_tokens": 30, "output_tokens": 20, "total_tokens": 49},
                       {"input_tokens": 30, "output_tokens": CAP + 1, "total_tokens": CAP + 31}):
            with self.subTest(counts=counts), self.assertRaisesRegex(ValueError, "USAGE"):
                inspect(fixture(usage=counts))
        with self.assertRaisesRegex(ValueError, "DUPLICATE_KEY"):
            decode(b'{"status":"completed","status":"failed"}')

    def test_explicit_response_framing(self):
        body = json.dumps(fixture()).encode()
        length = str(len(body))
        chunked = f"{len(body):x}\r\n".encode() + body + b"\r\n0\r\n\r\n"
        cases = (
            ("length", [("Content-Length", length)], body, "CANDIDATE"),
            ("chunked", [("Transfer-Encoding", "chunked")], chunked, "CANDIDATE"),
            ("conflicting", [("Content-Length", length), ("Content-Length", str(len(body) + 1))], body, "INVALID_RECEIPT"),
            ("duplicate", [("Content-Length", length)] * 2, body, "INVALID_RECEIPT"),
            ("combined", [("Content-Length", length + ", " + length)], body, "INVALID_RECEIPT"),
            ("signed", [("Content-Length", "+" + length)], body, "INVALID_RECEIPT"),
            ("dual", [("Content-Length", length), ("Transfer-Encoding", "chunked")], chunked, "INVALID_RECEIPT"),
            ("unsupported", [("Transfer-Encoding", "identity")], body, "INVALID_RECEIPT"),
            ("close-delimited", [], body, "INVALID_RECEIPT"),
            ("truncated", [("Content-Length", str(len(body) + 1))], body, "INVALID_RECEIPT"),
        )
        # Python accepts some non-JSON literals and auto-detects UTF-16/32.
        # The network boundary has a narrower contract (RFC 8259 sections 6, 8.1).
        cases += tuple(
            (name, [("Content-Length", str(len(wire)))], wire, expected)
            for name, wire, expected in (
                ("nan", json.dumps(fixture(extra=float("nan"))).encode(), "INVALID_RECEIPT"),
                ("infinity", json.dumps(fixture(extra=float("inf"))).encode(), "INVALID_RECEIPT"),
                ("negative-infinity", json.dumps(fixture(extra=float("-inf"))).encode(), "INVALID_RECEIPT"),
                ("utf16", body.decode().encode("utf-16"), "INVALID_RECEIPT"),
                ("utf32", body.decode().encode("utf-32"), "INVALID_RECEIPT"),
                ("utf8-string", json.dumps(fixture(extra="NaN café"), ensure_ascii=False).encode(), "CANDIDATE"),
            )
        )
        for name, fields, wire, expected in cases:
            with self.subTest(name=name):
                class Handler(BaseHTTPRequestHandler):
                    protocol_version = "HTTP/1.1"

                    def do_POST(self):
                        self.rfile.read(int(self.headers["Content-Length"]))
                        self.send_response(200)
                        self.send_header("Connection", "close")
                        for field, value in fields:
                            self.send_header(field, value)
                        self.end_headers()
                        self.wfile.write(wire)
                        self.close_connection = True

                    def log_message(self, *args):
                        pass

                with HTTPServer(("127.0.0.1", 0), Handler) as server:
                    thread = Thread(target=server.serve_forever, kwargs={"poll_interval": .01})
                    thread.start()
                    try:
                        result = exchange(http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=2), "fixture")
                    finally:
                        server.shutdown()
                        thread.join()
                self.assertEqual(result["state"], expected)
                if expected == "INVALID_RECEIPT":
                    self.assertIsNone(result["text"])
                    self.assertIsNone(result["usage"])
                else:
                    self.assertEqual(result["usage"]["total_tokens"], 50)


    def test_actual_loopback_exchange(self):
        seen = []
        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                seen.append((self.path, self.headers.get("Authorization"),
                             decode(self.rfile.read(int(self.headers["Content-Length"])))))
                body = json.dumps(fixture()).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            def log_message(self, *args):
                pass
        with HTTPServer(("127.0.0.1", 0), Handler) as server:
            thread = Thread(target=server.serve_forever, kwargs={"poll_interval": .01})
            thread.start()
            try:
                result = exchange(http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=2), "fixture")
            finally:
                server.shutdown()
                thread.join()
        self.assertEqual(seen, [("/v1/responses", None, payload("fixture"))])
        self.assertEqual(result["state"], "CANDIDATE")
        self.assertEqual(decode(result["text"])["status"], "MISMATCH")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--self-test", action="store_true")
    mode.add_argument("--fixture", action="store_true")
    mode.add_argument("--live", metavar="MODEL")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__], verbosity=2)
    elif args.fixture:
        print(json.dumps(inspect(fixture()), indent=2))
    else:
        key = os.environ.get("OPENAI_API_KEY")
        if not key:
            parser.error("OPENAI_API_KEY is required for the single paid request")
        connection = http.client.HTTPSConnection("api.openai.com", timeout=30)
        print(json.dumps(exchange(connection, args.live, key), indent=2))
