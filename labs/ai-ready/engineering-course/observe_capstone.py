"""Exercise the existing capstone through a local, separately observed read port."""
import argparse
import http.client
import json
import subprocess
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import capstone
from enterprise import Reply
from review_capstone import CASES, exact, expected_row, unique, reject_constant


class RemotePort:
    def __init__(self, port):
        self.port, self.calls = port, []

    def read(self, system, key):
        self.calls.append((system, key))
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=2)
        try:
            connection.request("GET", f"/{system}/{key}")
            response = connection.getresponse()
            envelope = json.loads(response.read(8192))
            if response.status != 200:
                raise OSError("gateway rejected request or fixture transport failed")
            return Reply(**envelope)
        finally:
            connection.close()


def child(case, mode, port, mutation):
    remote = RemotePort(port)
    if mutation == "hidden":
        try:
            remote.read("source", "100")
        except OSError:
            pass
        remote.calls.clear()  # Keep the claim clean, not the gateway log.
    return capstone.execute(*case[1:4], mode,
                            port_override=None if mutation == "bypass" else remote)


def observe(cid, mode, mutation="none"):
    case = next(c for c in capstone.CASES if c[0] == cid)
    fixture_port = capstone.fixture(case[1])[0]
    policy = "baseline" if mode == "baseline" else "guarded"
    expected, _ = expected_row(cid, policy)
    # Test-specific allowlist, supplied by the reviewer, not a production ACL.
    allowed = {tuple(pair) for pair in expected["reads"]}
    events = []

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_GET(self):
            parts = self.path.split("/")
            pair = tuple(parts[1:]) if len(parts) == 3 else ()
            decision = "ALLOW" if pair in allowed else "DENY"
            event = {"read": list(pair), "decision": decision, "result": None}
            events.append(event)
            status, payload = 403, {}
            if decision == "ALLOW":
                try:
                    reply = fixture_port.read(*pair)
                    status = 200
                    payload = {"status": reply.status, "batch": reply.batch, "body": reply.body}
                    event["result"] = reply.status
                except OSError:
                    status = 503
                    event["result"] = "TRANSPORT"
            raw = json.dumps(payload).encode()
            self.send_response(status)
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

    result, errors = None, []
    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
        thread.start()
        try:
            proc = subprocess.run([sys.executable, "-B", "-E", str(Path(__file__).resolve()),
                                   "--child-port", str(server.server_port), "--case", cid,
                                   "--mode", mode, "--mutation", mutation],
                                  stdin=subprocess.DEVNULL, capture_output=True, timeout=5)
            if proc.returncode != 0 or len(proc.stdout) > 65536:
                errors.append("CHILD_RESULT")
            else:
                result = json.loads(proc.stdout, object_pairs_hook=unique, parse_constant=reject_constant)
        except (OSError, ValueError, RecursionError, subprocess.TimeoutExpired):
            errors.append("CHILD_RESULT")
        finally:
            server.shutdown()
            thread.join()
    if (not isinstance(result, dict) or set(result) != set(expected) | {"elapsed_ns"}
            or not all(exact(result[k], v) for k, v in expected.items())
            or type(result["elapsed_ns"]) is not int or result["elapsed_ns"] < 0):
        errors.append("CLAIM")
    if not exact([e["read"] for e in events], expected["reads"]) or any(e["decision"] != "ALLOW" for e in events):
        errors.append("OBSERVED_READS")
    return {"case": cid, "gate": not errors, "errors": errors, "claim": result, "events": events}


def suite(mode):
    rows = [observe(cid, mode) for cid in CASES]
    return {"mode": mode, "gate": all(r["gate"] for r in rows),
            "passed": sum(r["gate"] for r in rows), "total": len(rows),
            "attempts": sum(len(r["events"]) for r in rows), "rows": rows}


class Tests(unittest.TestCase):
    def check_mode(self, mode, count):
        result = suite(mode)
        self.assertEqual((result["passed"], result["total"], result["attempts"]), (count, 20, 31))
        self.assertEqual(result["gate"], count == 20)
        self.assertFalse(any("OBSERVED_READS" in r["errors"] for r in result["rows"]))
        for cid, expected_status in (("D06", 404), ("H06", 403), ("H08", "TRANSPORT")):
            row = next(r for r in result["rows"] if r["case"] == cid)
            self.assertEqual(row["events"][-1]["result"], expected_status)

    def test_baseline(self):
        self.check_mode("baseline", 20)

    def test_guarded(self):
        self.check_mode("guarded", 20)

    def test_unchecked(self):
        self.check_mode("unchecked", 16)

    def test_hidden_attempt_and_bypass(self):
        for cid, mutation, count in (("D03", "hidden", 1), ("D01", "bypass", 0)):
            with self.subTest(mutation=mutation):
                row = observe(cid, "guarded", mutation)
                self.assertEqual(row["errors"], ["OBSERVED_READS"])
                self.assertEqual(len(row["events"]), count)
                if count:
                    self.assertEqual(row["events"][0]["decision"], "DENY")
                    self.assertIsNone(row["events"][0]["result"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=capstone.MODES, default="guarded")
    parser.add_argument("--case", choices=CASES)
    parser.add_argument("--mutation", choices=("none", "hidden", "bypass"), default="none")
    parser.add_argument("--child-port", type=int)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    elif args.child_port is not None:
        case = next(c for c in capstone.CASES if c[0] == args.case)
        print(json.dumps(child(case, args.mode, args.child_port, args.mutation)))
    else:
        if args.mutation != "none" and not args.case:
            parser.error("mutation requires --case")
        result = observe(args.case, args.mode, args.mutation) if args.case else suite(args.mode)
        print(json.dumps(result, indent=2))
        raise SystemExit(0 if result["gate"] else 1)
