"""Reverse legacy MCP probe: official server, independent wire client, synthetic data."""
import argparse
import asyncio
import json
import re
import sys
import unittest
from importlib.metadata import version
from pathlib import Path

SDK_VERSION = "1.30.0"


def dispatch(name, arguments, reader, allowed):
    """The SDK is not the authorization boundary; check before accessing data."""
    if name != "read_record":
        return True, {"error": "UNKNOWN_TOOL"}
    if (not isinstance(arguments, dict) or set(arguments) != {"bp"}
            or not isinstance(arguments["bp"], str)
            or not re.fullmatch(r"[0-9]{3}", arguments["bp"])):
        return True, {"error": "INVALID_ARGUMENTS"}
    bp = arguments["bp"]
    if bp not in allowed:
        return True, {"error": "DENIED"}
    source, target = reader(bp)
    return False, {"bp": bp, "source": source, "target": target,
                   "status": "AVAILABLE" if source is not None and target is not None else "INSUFFICIENT"}


async def serve():
    from mcp.server import Server
    from mcp.server.stdio import stdio_server
    from mcp.types import Tool, TextContent, CallToolResult
    from mcp_wire import TOOL, RECORDS, ALLOWED

    if version("mcp") != SDK_VERSION:
        raise RuntimeError("Install the pinned SDK version")
    server = Server("migration-sdk-lab")

    @server.list_tools()
    async def list_tools():
        return [Tool.model_validate(TOOL)]

    # Explicit local validation preserves our exact error contract. The v1 SDK's
    # direct CallToolResult path does not validate an outputSchema; none is promised.
    @server.call_tool(validate_input=False)
    async def call_tool(name, arguments):
        failed, body = dispatch(name, arguments, lambda bp: RECORDS.get(bp, (None, None)), ALLOWED)
        return CallToolResult(isError=failed, content=[TextContent(type="text", text=json.dumps(body))])

    async with stdio_server() as (read, write):
        await server.run(read, write, server.create_initialization_options())


def probe():
    from mcp_wire import exchange, initialize, READY, request
    from mcp_sdk_client import CASES, check_result

    messages = [initialize(), READY, request(2, "tools/list")]
    cases = [("read_record", args, failed, body) for args, failed, body in CASES]
    cases.append(("write_record", {"bp": "100"}, True, {"error": "UNKNOWN_TOOL"}))
    for rid, (name, args, _, _) in enumerate(cases, 3):
        messages.append(request(rid, "tools/call", {"name": name, "arguments": args}))
    replies = exchange(messages, command=[sys.executable, str(Path(__file__).resolve()), "--server"])
    if len(replies) != len(cases) + 2:
        raise ValueError("Incomplete exchange")
    init = replies[0]["result"]
    tool, = replies[1]["result"]["tools"]
    expected_schema = {"type": "object", "properties": {"bp": {"type": "string", "pattern": "^[0-9]{3}$"}},
                       "required": ["bp"], "additionalProperties": False}
    if init["protocolVersion"] != "2025-11-25" or tool["name"] != "read_record" or tool["inputSchema"] != expected_schema:
        raise ValueError("Unexpected discovery or version")
    rows = []
    for reply, (name, args, failed, expected) in zip(replies[2:], cases):
        body = check_result(reply["result"], failed, expected)
        rows.append({"name": name, "arguments": args, "isError": failed, "body": body})
    return {"sdk_server": SDK_VERSION, "protocol": init["protocolVersion"], "tools": [tool["name"]],
            "calls": rows, "unknown_tool_layer": "tool_result", "gate": True}


class Tests(unittest.TestCase):
    def setUp(self):
        self.reads = []

    def reader(self, bp):
        self.reads.append(bp)
        return {"100": ("1", "0"), "300": (None, "1"), "500": ("secret", "secret")}[bp]

    def test_allowed(self):
        self.assertEqual(dispatch("read_record", {"bp": "100"}, self.reader, {"100"}),
                         (False, {"bp": "100", "source": "1", "target": "0", "status": "AVAILABLE"}))
        self.assertEqual(self.reads, ["100"])

    def test_missing(self):
        self.assertEqual(dispatch("read_record", {"bp": "300"}, self.reader, {"300"})[1]["status"], "INSUFFICIENT")
        self.assertEqual(self.reads, ["300"])

    def test_denied_before_read(self):
        self.assertEqual(dispatch("read_record", {"bp": "500"}, self.reader, {"100"}), (True, {"error": "DENIED"}))
        self.assertEqual(self.reads, [])

    def test_bad_input_before_read(self):
        for args in ({"bp": 100}, {"bp": "100", "role": "admin"}, {}, {"bp": "100\n"}):
            with self.subTest(args=args):
                self.assertEqual(dispatch("read_record", args, self.reader, {"100"}), (True, {"error": "INVALID_ARGUMENTS"}))
        self.assertEqual(self.reads, [])

    def test_unknown_before_read(self):
        self.assertEqual(dispatch("write_record", {"bp": "100"}, self.reader, {"100"}), (True, {"error": "UNKNOWN_TOOL"}))
        self.assertEqual(self.reads, [])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--server", action="store_true")
    mode.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    elif args.server:
        asyncio.run(serve())
    else:
        print(json.dumps(probe(), indent=2))
