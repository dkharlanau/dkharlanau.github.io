"""Optional legacy MCP interoperability probe; synthetic records, no model."""
import argparse
import asyncio
import json
import sys
import unittest
from importlib.metadata import version
from pathlib import Path

SDK_VERSION = "1.30.0"
PROTOCOL = "2025-11-25"
CASES = [
    ({"bp": "100"}, False, {"bp": "100", "source": "1", "target": "0", "status": "AVAILABLE"}),
    ({"bp": "300"}, False, {"bp": "300", "source": None, "target": "1", "status": "INSUFFICIENT"}),
    ({"bp": "400"}, False, {"bp": "400", "source": None, "target": None, "status": "INSUFFICIENT"}),
    ({"bp": "500"}, True, {"error": "DENIED"}),
    ({"bp": 100}, True, {"error": "INVALID_ARGUMENTS"}),
    ({"bp": "100", "role": "admin"}, True, {"error": "INVALID_ARGUMENTS"}),
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_result(result, expected_error, expected_body):
    require(result.get("isError") is expected_error, "Unexpected tool error flag")
    blocks = result.get("content")
    require(isinstance(blocks, list) and len(blocks) == 1, "Unexpected content count")
    block = blocks[0]
    require(isinstance(block, dict) and block.get("type") == "text", "Expected text block")
    body = json.loads(block["text"])
    require(body == expected_body, "Unexpected record or error body")
    return body


async def probe():
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    from mcp.shared.exceptions import McpError

    require(version("mcp") == SDK_VERSION, "Install the pinned SDK version")
    server = StdioServerParameters(command=sys.executable,
                                   args=[str(Path(__file__).with_name("mcp_wire.py").resolve()), "--server"])
    async with asyncio.timeout(30):
        async with stdio_client(server) as (read, write):
            async with ClientSession(read, write) as session:
                init = await session.initialize()
                require(init.protocolVersion == PROTOCOL, "Unexpected negotiated protocol")
                listing = await session.list_tools()
                require([t.name for t in listing.tools] == ["read_record"], "Unexpected tool surface")
                schema = listing.tools[0].inputSchema
                require(schema == {"type": "object", "properties": {"bp": {"type": "string", "pattern": "^[0-9]{3}$"}},
                                   "required": ["bp"], "additionalProperties": False}, "Unexpected input schema")
                rows = []
                for args, failed, expected in CASES:
                    response = await session.call_tool("read_record", arguments=args)
                    body = check_result(response.model_dump(by_alias=True), failed, expected)
                    rows.append({"arguments": args, "isError": failed, "body": body})
                # The unknown tool is a protocol error in this teaching server.
                try:
                    await session.call_tool("write_record", arguments={"bp": "100"})
                except McpError as exc:
                    require(exc.error.code == -32602, "Unexpected RPC error code")
                else:
                    raise ValueError("Unknown write tool was not rejected")
    return {"sdk": SDK_VERSION, "protocol": init.protocolVersion, "tools": ["read_record"],
            "calls": rows, "unknown_tool_rpc_error": -32602, "gate": True}


class Tests(unittest.TestCase):
    def test_exact_body(self):
        for _, failed, body in CASES:
            self.assertEqual(check_result({"isError": failed, "content": [{"type": "text", "text": json.dumps(body)}]},
                                          failed, body), body)

    def test_denied_leak(self):
        with self.assertRaises(ValueError):
            check_result({"isError": True, "content": [{"type": "text", "text": '{"error":"DENIED","source":"0"}'}]},
                         True, {"error": "DENIED"})

    def test_error_flag(self):
        with self.assertRaises(ValueError):
            check_result({"isError": False, "content": [{"type": "text", "text": '{"error":"DENIED"}'}]},
                         True, {"error": "DENIED"})

    def test_extra_content(self):
        block = {"type": "text", "text": '{"error":"DENIED"}'}
        with self.assertRaises(ValueError):
            check_result({"isError": True, "content": [block, block]}, True, {"error": "DENIED"})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    if parser.parse_args().self_test:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        print(json.dumps(asyncio.run(probe()), indent=2))
