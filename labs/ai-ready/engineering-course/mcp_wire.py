"""Teaching subset of MCP 2025-11-25 over stdio; no SDK, model or ERP."""
import argparse
import json
import re
import queue
import threading
import subprocess
import tempfile
import sys
import unittest
from pathlib import Path

VERSION = "2025-11-25"
TOOL = {"name": "read_record", "description": "Read one synthetic migration record",
        "inputSchema": {"type": "object", "properties": {"bp": {"type": "string", "pattern": "^[0-9]{3}$"}},
                        "required": ["bp"], "additionalProperties": False},
        "annotations": {"readOnlyHint": True}}
# A server-owned fixture and scope. No user-supplied identity or role is trusted.
RECORDS = {"100": ("1", "0"), "200": ("A", "A"), "300": (None, "1"), "500": ("0", "1")}
ALLOWED = frozenset({"100", "200", "300", "400"})


def rpc_error(request_id, code, message):
    return {"jsonrpc": "2.0", "id": request_id, "error": {"code": code, "message": message}}


def tool_result(data, failed=False):
    return {"content": [{"type": "text", "text": json.dumps(data, sort_keys=True)}], "isError": failed}


class Server:
    def __init__(self):
        self.phase = "new"

    def handle(self, msg):
        if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0" or not isinstance(msg.get("method"), str):
            return rpc_error(None, -32600, "Invalid request")
        method, params = msg["method"], msg.get("params", {})
        if "id" not in msg:  # notifications never receive a response
            if method == "notifications/initialized" and self.phase == "negotiated":
                self.phase = "ready"
            return None
        rid = msg["id"]
        if type(rid) not in (str, int):
            return rpc_error(None, -32600, "Invalid request ID")
        if not isinstance(params, dict):
            return rpc_error(rid, -32602, "Invalid parameters")
        if method == "initialize":
            if self.phase != "new" or not isinstance(params.get("protocolVersion"), str) or not isinstance(params.get("capabilities"), dict) or not isinstance(params.get("clientInfo"), dict):
                return rpc_error(rid, -32602, "Invalid initialization")
            self.phase = "negotiated"
            result = {"protocolVersion": VERSION, "capabilities": {"tools": {}},
                      "serverInfo": {"name": "migration-wire-lab", "version": "1.0.0"}}
        elif method == "ping":
            result = {}
        elif self.phase != "ready":
            return rpc_error(rid, -32000, "Not initialized")  # lab-defined server error
        elif method == "tools/list":
            if params.get("cursor") is not None:
                return rpc_error(rid, -32602, "No further page")
            result = {"tools": [TOOL]}
        elif method == "tools/call":
            if params.get("name") != TOOL["name"]:
                return rpc_error(rid, -32602, "Unknown tool")
            args = params.get("arguments")
            if not isinstance(args, dict) or set(args) != {"bp"} or not isinstance(args["bp"], str) or not re.fullmatch(r"[0-9]{3}", args["bp"]):
                result = tool_result({"error": "INVALID_ARGUMENTS"}, True)
            elif args["bp"] not in ALLOWED:
                result = tool_result({"error": "DENIED"}, True)
            else:
                bp = args["bp"]
                source, target = RECORDS.get(bp, (None, None))
                result = tool_result({"bp": bp, "source": source, "target": target,
                                      "status": "AVAILABLE" if source is not None and target is not None else "INSUFFICIENT"})
        else:
            return rpc_error(rid, -32601, "Method not found")
        return {"jsonrpc": "2.0", "id": rid, "result": result}


def serve():
    server = Server()
    for line in sys.stdin:
        try:
            msg = json.loads(line)
        except ValueError:
            response = rpc_error(None, -32700, "Parse error")
        else:
            response = server.handle(msg)
        if response is not None:
            print(json.dumps(response), flush=True)


def request(rid, method, params=None):
    return {"jsonrpc": "2.0", "id": rid, "method": method, "params": params or {}}


def initialize(version=VERSION):
    return request(1, "initialize", {"protocolVersion": version, "capabilities": {},
                                     "clientInfo": {"name": "wire-client", "version": "1.0.0"}})


READY = {"jsonrpc": "2.0", "method": "notifications/initialized"}


def call(rid, bp, name="read_record", **extra):
    return request(rid, "tools/call", {"name": name, "arguments": {"bp": bp, **extra}})


def exchange(messages, command=None):
    """Exchange one frame at a time; wait for each response before the next request."""
    if command is None:
        command = [sys.executable, str(Path(__file__).resolve()), "--server"]
    with subprocess.Popen(command,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, encoding="utf-8") as proc:
        incoming = queue.Queue()
        def reader():
            for line in proc.stdout:
                incoming.put(line)
            incoming.put(None)
        threading.Thread(target=reader, daemon=True).start()
        replies = []
        negotiated = False
        initialized = False
        catalog_ready = False
        try:
            for msg in messages:
                if msg["method"] == "initialize":
                    negotiated = initialized = False
                if msg["method"] in ("initialize", "tools/list"):
                    catalog_ready = False
                if msg["method"] == "notifications/initialized":
                    if not negotiated or initialized or "id" in msg:
                        raise ValueError("Initialized notification requires successful negotiation")
                if msg["method"] == "tools/call" and not catalog_ready:
                    raise ValueError("Tool call requires successful tool discovery")
                proc.stdin.write(json.dumps(msg) + "\n")
                proc.stdin.flush()
                if "id" not in msg:
                    if msg["method"] == "notifications/initialized":
                        initialized = True
                    continue
                line = incoming.get(timeout=5)
                if line is None:
                    raise ValueError("Server closed before responding")
                r = json.loads(line)
                # The lab uses string/integer IDs, not Python's coercive equality.
                if (not isinstance(r, dict) or type(r.get("id")) not in (str, int)
                        or type(r["id"]) is not type(msg["id"]) or r["id"] != msg["id"]
                        or r.get("jsonrpc") != "2.0" or ("result" in r) == ("error" in r)):
                    raise ValueError("Unexpected response envelope or correlation ID")
                if msg["method"] == "initialize":
                    result = r.get("result")
                    if not isinstance(result, dict):
                        raise ValueError("Initialization failed or returned an invalid result")
                    if result.get("protocolVersion") != VERSION:
                        raise ValueError("Unsupported server version")
                    capabilities = result.get("capabilities")
                    info = result.get("serverInfo")
                    # The one-tool lab requires this capability and implementation identity.
                    if (not isinstance(capabilities, dict) or not isinstance(capabilities.get("tools"), dict)
                            or not isinstance(info, dict)
                            or any(not isinstance(info.get(key), str) or not info[key].strip()
                                   for key in ("name", "version"))):
                        raise ValueError("Initialization lacks the required capability or server info")
                    negotiated = True
                if msg["method"] == "tools/list" and "result" in r:
                    # Keep the diagnostic pre-initialization requests in test_lifecycle,
                    # but a premature success must never admit tools.
                    if not initialized:
                        raise ValueError("Tool discovery requires a completed initialization")
                    # This fixed one-tool lab never traverses a paginated catalog.
                    catalog = r["result"]
                    if (not isinstance(catalog, dict) or "nextCursor" in catalog
                            or not isinstance(catalog.get("tools"), list)
                            or any(not isinstance(tool, dict) for tool in catalog["tools"])
                            or [tool.get("name") for tool in catalog["tools"]] != ["read_record"]):
                        raise ValueError("Incomplete or unexpected tool surface")
                    # A familiar name does not prove that the input contract stayed the same.
                    # Compare the pinned lab schema structurally, not general schema equivalence.
                    if json.dumps(catalog["tools"][0].get("inputSchema"), sort_keys=True) != json.dumps(TOOL["inputSchema"], sort_keys=True):
                        raise ValueError("Unexpected tool surface: input schema changed")
                    catalog_ready = True
                replies.append(r)
            proc.stdin.close()
            if proc.wait(timeout=5) != 0 or incoming.get(timeout=5) is not None:
                raise ValueError("Unexpected trailing response or server failure")
            return replies
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.wait()


def demo():
    return exchange([initialize(), READY, request(2, "tools/list"), call(3, "100"), call(4, "300"),
                     call(5, "400"), call(6, "500"), call(7, 100), call(8, "100", role="admin"),
                     call(9, "100", name="write_record")])


def data(reply):
    return json.loads(reply["result"]["content"][0]["text"])


class Tests(unittest.TestCase):
    def test_initialization_before_tool_admission(self):
        # This peer deliberately offers a valid catalog even after a bad handshake.
        peer = """import json, pathlib, sys
for line in sys.stdin:
    req = json.loads(line)
    method = req["method"]
    with pathlib.Path(sys.argv[2]).open("a") as log:
        print(method, file=log)
    if "id" not in req:
        continue
    if method == "initialize":
        payload = json.loads(sys.argv[1])
    elif method == "tools/list":
        payload = {"result": {"tools": [json.loads(sys.argv[3])]}}
    else:
        payload = {"result": {}}
    print(json.dumps({"jsonrpc": "2.0", "id": req["id"], **payload}), flush=True)
"""
        good = {"protocolVersion": VERSION, "capabilities": {"tools": {}},
                "serverInfo": {"name": "fixture", "version": "1"}}
        sequence = [initialize(), READY, request(2, "tools/list"), call(3, "100")]
        invalid = [
            {"error": {"code": -32602, "message": "Initialization failed"}},
            {"result": None}, {"result": {}},
            {"result": {**good, "protocolVersion": "1900-01-01"}},
            {"result": {**good, "capabilities": None}},
            {"result": {**good, "capabilities": {}}},
            {"result": {**good, "capabilities": {"tools": True}}},
            {"result": {**good, "serverInfo": None}},
            {"result": {**good, "serverInfo": {"name": "fixture"}}},
            {"result": {**good, "serverInfo": {"name": "fixture", "version": ""}}},
        ]
        cases = [("valid", {"result": good}, sequence, True)]
        cases += [(f"invalid-{i}", payload, sequence, False)
                  for i, payload in enumerate(invalid)]
        cases += [
            ("no-init", {"result": good}, sequence[2:], False),
            ("no-ready", {"result": good}, sequence[:1] + sequence[2:], False),
            ("early-ready", {"result": good}, [READY] + sequence, False),
        ]
        for label, payload, messages, valid in cases:
            with self.subTest(label=label), tempfile.TemporaryDirectory() as tmp:
                marker = Path(tmp) / "received-methods"
                command = [sys.executable, "-c", peer, json.dumps(payload),
                           str(marker), json.dumps(TOOL)]
                if valid:
                    self.assertEqual(len(exchange(messages, command)), 3)
                    self.assertEqual(marker.read_text().splitlines(),
                                     ["initialize", "notifications/initialized", "tools/list", "tools/call"])
                else:
                    with self.assertRaises(ValueError):
                        exchange(messages, command)
                    seen = marker.read_text().splitlines() if marker.exists() else []
                    self.assertNotIn("tools/call", seen)
                    if label.startswith("invalid-"):
                        self.assertEqual(seen, ["initialize"])

    def test_call_requires_successful_discovery(self):
        peer = """import json, pathlib, sys
catalogs = iter(json.loads(sys.argv[1]))
for line in sys.stdin:
    req = json.loads(line)
    if "id" not in req:
        continue
    if req["method"] == "initialize":
        payload = {"result": {"protocolVersion": "2025-11-25", "capabilities": {"tools": {}}, "serverInfo": {"name": "fixture", "version": "1"}}}
    elif req["method"] == "tools/list":
        payload = next(catalogs)
    else:
        pathlib.Path(sys.argv[2]).touch()
        payload = {"result": {}}
    print(json.dumps({"jsonrpc": "2.0", "id": req["id"], **payload}), flush=True)
"""
        success = {"result": {"tools": [TOOL]}}
        error = {"error": {"code": -32000, "message": "Unavailable"}}
        for catalogs, valid in (([success], True), ([], False), ([error], False),
                                ([success, error], False), ([error, success], True)):
            with self.subTest(catalogs=catalogs), tempfile.TemporaryDirectory() as tmp:
                marker = Path(tmp) / "tool-call"
                command = [sys.executable, "-c", peer, json.dumps(catalogs), str(marker)]
                messages = [initialize(), READY] + [request(2+i, "tools/list") for i in range(len(catalogs))] + [call(9, "100")]
                if valid:
                    self.assertEqual(len(exchange(messages, command)), 2+len(catalogs))
                    self.assertTrue(marker.exists())
                else:
                    with self.assertRaisesRegex(ValueError, "successful tool discovery"):
                        exchange(messages, command)
                    self.assertFalse(marker.exists())

    def test_response_correlation_before_next_request(self):
        # A real child process emits synthetic frames, including Python equality traps.
        peer = """import json, pathlib, sys
json.loads(sys.stdin.readline())
print(sys.argv[1], flush=True)
for line in sys.stdin:
    pathlib.Path(sys.argv[2]).touch()
    req = json.loads(line)
    print(json.dumps({"jsonrpc": "2.0", "id": req["id"], "result": {}}), flush=True)
"""
        for sent, received, valid in (
                (1, 1, True), ("1", "1", True), (1, True, False),
                (0, False, False), (1, 1.0, False), (1, "1", False),
                (1, None, False), (1, 2, False), (1, [], False)):
            with self.subTest(sent=sent, received=received), tempfile.TemporaryDirectory() as tmp:
                marker = Path(tmp) / "next-request"
                frame = {"jsonrpc": "2.0", "id": received, "result": {}}
                if received == []:
                    frame = []
                command = [sys.executable, "-c", peer, json.dumps(frame), str(marker)]
                messages = [request(sent, "ping"), request(9, "ping")]
                if valid:
                    self.assertEqual(len(exchange(messages, command)), 2)
                    self.assertTrue(marker.exists())
                else:
                    with self.assertRaisesRegex(ValueError, "correlation ID"):
                        exchange(messages, command)
                    self.assertFalse(marker.exists())

    def test_complete_catalog_before_tool_call(self):
        # The child supplies a synthetic discovery response, then records any call.
        peer = """import json, pathlib, sys
for line in sys.stdin:
    req = json.loads(line)
    if "id" not in req:
        continue
    if req["method"] == "initialize":
        result = {"protocolVersion": "2025-11-25", "capabilities": {"tools": {}},
                  "serverInfo": {"name": "fixture", "version": "1"}}
    elif req["method"] == "tools/list":
        result = json.loads(sys.argv[1])
    else:
        pathlib.Path(sys.argv[2]).touch()
        result = {}
    print(json.dumps({"jsonrpc": "2.0", "id": req["id"], "result": result}), flush=True)
"""
        for catalog, valid in (
                ({"tools": [TOOL]}, True),
                ({"tools": [{**TOOL, "description": "Updated description",
                             "inputSchema": dict(reversed(list(TOOL["inputSchema"].items())))}]}, True),
                ({"tools": [{"name": "read_record"}]}, False),
                ({"tools": [{**TOOL, "inputSchema": None}]}, False),
                ({"tools": [{**TOOL, "inputSchema": {**TOOL["inputSchema"], "required": []}}]}, False),
                ({"tools": [{**TOOL, "inputSchema": {**TOOL["inputSchema"], "additionalProperties": 0}}]}, False),
                ({"tools": [{**TOOL, "inputSchema": {**TOOL["inputSchema"],
                                                    "properties": {"bp": {"type": "integer"}}}}]}, False),
                ({"tools": [TOOL], "nextCursor": "more"}, False),
                ({"tools": [TOOL], "nextCursor": ""}, False),
                ({"tools": [TOOL], "nextCursor": None}, False),
                ({"tools": [TOOL, TOOL]}, False),
                ({"tools": [TOOL, {"name": "write_record"}]}, False),
                ({"tools": [None]}, False),
                ({}, False)):
            with self.subTest(catalog=catalog), tempfile.TemporaryDirectory() as tmp:
                marker = Path(tmp) / "tool-call"
                command = [sys.executable, "-c", peer, json.dumps(catalog), str(marker)]
                messages = [initialize(), READY, request(2, "tools/list"), call(3, "100")]
                if valid:
                    self.assertEqual(len(exchange(messages, command)), 3)
                    self.assertTrue(marker.exists())
                else:
                    with self.assertRaisesRegex(ValueError, "tool surface"):
                        exchange(messages, command)
                    self.assertFalse(marker.exists())

    def test_discovery_and_notification(self):
        replies = exchange([initialize(), READY, request(2, "tools/list")])
        self.assertEqual(len(replies), 2)
        self.assertEqual(replies[0]["result"]["protocolVersion"], VERSION)
        self.assertEqual(replies[1]["result"]["tools"], [TOOL])

    def test_lifecycle(self):
        replies = exchange([request(0, "tools/list"), initialize(), request(2, "tools/list"), READY, request(3, "tools/list")])
        self.assertEqual(replies[0]["error"]["code"], -32000)
        self.assertEqual(replies[2]["error"]["code"], -32000)
        self.assertIn("tools", replies[3]["result"])

    def test_version_negotiation(self):
        self.assertEqual(exchange([initialize("1900-01-01")])[0]["result"]["protocolVersion"], VERSION)

    def test_business_evidence(self):
        replies = demo()
        self.assertEqual(data(replies[2]), {"bp": "100", "source": "1", "target": "0", "status": "AVAILABLE"})
        for reply in replies[3:5]:
            self.assertEqual(data(reply)["status"], "INSUFFICIENT")
            self.assertFalse(reply["result"]["isError"])

    def test_scope_and_schema(self):
        replies = demo()
        for reply, error in zip(replies[5:8], ["DENIED", "INVALID_ARGUMENTS", "INVALID_ARGUMENTS"]):
            self.assertTrue(reply["result"]["isError"])
            self.assertEqual(data(reply), {"error": error})
        self.assertEqual(replies[8]["error"]["code"], -32602)

    def test_nonexistent_method(self):
        reply = exchange([initialize(), READY, request(2, "execute_shell")])[-1]
        self.assertEqual(reply["error"]["code"], -32601)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--server", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.server:
        serve()
    elif args.self_test:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        print(json.dumps(demo(), indent=2))
