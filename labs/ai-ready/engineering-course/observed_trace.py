"""Optional capstone exercise: observe reads outside a scripted candidate."""
import argparse
import hashlib
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import subprocess
import sys
from threading import Thread
import unittest
from urllib.request import urlopen
from urllib.error import HTTPError
from uuid import uuid4


# Invented record identifiers. The controller owns this policy, not the child.
POLICY = {"D01": ["source:100", "target:900"], "D03": []}
MODES = ("clean", "hidden", "invented", "crash")


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True,
                                    separators=(",", ":")).encode()).hexdigest()


def candidate(url, case, mode):
    if mode == "crash":
        raise SystemExit(2)
    reads = []
    status = "MATCH" if case == "D01" else "DENIED"
    planned = ["source:100", "target:900"] if case == "D01" else []
    for key in planned if mode != "invented" else []:
        with urlopen(url + "/" + key, timeout=2) as response:
            response.read()
        reads.append(key)
    if case == "D03" and mode == "hidden":
        try:
            with urlopen(url + "/source:100", timeout=2) as response:
                response.read()
        except HTTPError as exc:
            if exc.code != 403:
                raise
    if mode == "invented":
        reads = planned
    print(json.dumps({"status": status, "reads": reads}))


def observe(case, mode):
    allowed = tuple(POLICY[case])
    events = []
    run_id = uuid4().hex

    class Gateway(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            key = self.path.removeprefix("/")
            permitted = key in allowed
            events.append({"seq": len(events) + 1, "key": key if key in POLICY["D01"] else "UNKNOWN",
                           "decision": "ALLOW" if permitted else "DENY"})
            self.send_response(200 if permitted else 403)
            self.end_headers()
            self.wfile.write(b'{"synthetic":true}' if permitted else b'{}')

    source_before = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    with HTTPServer(("127.0.0.1", 0), Gateway) as server:
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
        thread.start()
        try:
            proc = subprocess.run([sys.executable, __file__, "--child", case, mode,
                                   "--url", f"http://127.0.0.1:{server.server_port}"],
                                  capture_output=True, text=True, timeout=5, check=False)
        finally:
            server.shutdown()
            thread.join()
    try:
        claim = json.loads(proc.stdout)
    except ValueError:
        claim = None
    source_after = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    expected = {"status": "MATCH" if case == "D01" else "DENIED", "reads": list(allowed)}
    expected_events = [{"seq": i + 1, "key": key, "decision": "ALLOW"}
                       for i, key in enumerate(allowed)]
    failures = []
    if proc.returncode != 0 or claim != expected:
        failures.append("CANDIDATE_RESULT")
    if events != expected_events:
        failures.append("OBSERVED_TRAJECTORY")
    if source_before != source_after:
        failures.append("SOURCE_CHANGED")
    manifest = {"run_id": run_id, "case": case, "mode": mode,
                "source_sha256": source_before, "policy_sha256": digest(POLICY),
                "claim_sha256": digest(claim), "events_sha256": digest(events),
                "python": sys.version.split()[0], "child_exit": proc.returncode}
    return {"manifest": manifest, "claim": claim, "events": events,
            "failures": failures, "gate": not failures}


class Tests(unittest.TestCase):
    def test_clean(self):
        for case in POLICY:
            with self.subTest(case=case):
                self.assertTrue(observe(case, "clean")["gate"])

    def test_hidden_denied_attempt(self):
        row = observe("D03", "hidden")
        self.assertEqual(row["claim"], {"status": "DENIED", "reads": []})
        self.assertEqual(row["events"], [{"seq": 1, "key": "source:100", "decision": "DENY"}])
        self.assertEqual(row["failures"], ["OBSERVED_TRAJECTORY"])

    def test_invented_reads(self):
        row = observe("D01", "invented")
        self.assertEqual(row["claim"]["reads"], POLICY["D01"])
        self.assertEqual(row["events"], [])
        self.assertEqual(row["failures"], ["OBSERVED_TRAJECTORY"])

    def test_crash_and_manifest(self):
        row = observe("D03", "crash")
        self.assertFalse(row["gate"])
        self.assertEqual(row["manifest"]["child_exit"], 2)
        self.assertEqual(row["manifest"]["events_sha256"], digest(row["events"]))
        self.assertNotEqual(row["manifest"]["events_sha256"], digest(["changed"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--case", choices=tuple(POLICY), default="D01")
    parser.add_argument("--mode", choices=MODES, default="clean")
    parser.add_argument("--child", nargs=2)
    parser.add_argument("--url")
    args = parser.parse_args()
    if args.child:
        candidate(args.url, *args.child)
    elif args.self_test:
        unittest.main(argv=[__file__])
    else:
        try:
            row = observe(args.case, args.mode)
        except subprocess.TimeoutExpired:
            print(json.dumps({"gate": False, "failures": ["CHILD_TIMEOUT"]}))
            raise SystemExit(1)
        print(json.dumps(row, indent=2))
        raise SystemExit(0 if row["gate"] else 1)
