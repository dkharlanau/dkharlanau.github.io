"""Bounded SDK v2 stdio compatibility probe; local self-test needs no SDK."""
import argparse
import asyncio
import json
import sys
import unittest
from importlib.metadata import version
from pathlib import Path
from types import SimpleNamespace
from typing import TypedDict
from unittest.mock import patch

SDK = "2.3.0"
MODERN = "2026-07-28"
LEGACY = "2025-11-25"


class Record(TypedDict):
    bp: str
    source: str
    target: str
    status: str


def read_record(bp: str) -> Record:
    """Read the single permitted synthetic migration record."""
    if bp != "100":
        raise ValueError("DENIED")
    return {"bp": bp, "source": "1", "target": "0", "status": "AVAILABLE"}


def serve():
    from mcp.server import MCPServer

    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("migration-modern-lab")

    @server.tool(name="read_record")
    def read_record_tool(bp: str) -> Record:
        """Read the single permitted synthetic migration record."""
        try:
            return read_record(bp)
        except ValueError as exc:
            raise ToolError("DENIED") from exc
    server.run(transport="stdio")


# Literal reviewer expectations, not computed by the server function.
EXPECTED = {"bp": "100", "source": "1", "target": "0", "status": "AVAILABLE"}
MATRIX = (("dual-auto", "auto", MODERN), ("dual-legacy", "legacy", LEGACY),
          ("legacy-auto", "auto", LEGACY))


def verify(rows):
    if len(rows) != len(MATRIX):
        raise ValueError("Missing or extra scenario")
    for row, (case, mode, protocol) in zip(rows, MATRIX):
        if (row.get("case"), row.get("mode"), row.get("protocol")) != (case, mode, protocol):
            raise ValueError("Wrong era or scenario")
        if row.get("tools") != ["read_record"] or row.get("record") != EXPECTED:
            raise ValueError("Unexpected tool surface or evidence")
        if row.get("allowed_error") is not False or row.get("denied_error") is not True:
            raise ValueError("Unexpected policy result")
        if row.get("denied_text") not in (
                '{"error": "DENIED"}', "Error executing tool read_record: DENIED"):
            raise ValueError("Denial reason not established")
        if row.get("denied_structured") is not None:
            raise ValueError("Unexpected structured data on denial")


def decode_legacy_record(result):
    """Check this lab's single text-only result before discarding wire fields."""
    if result.structured_content is not None or len(result.content) != 1:
        raise ValueError("Unexpected legacy result representation")
    block = result.content[0]
    if block.type != "text" or not isinstance(block.text, str):
        raise ValueError("Expected a legacy JSON text block")

    def unique_object(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError("Duplicate JSON key in legacy tool text")
            obj[key] = value
        return obj

    return json.loads(block.text, object_pairs_hook=unique_object)


async def probe():
    from mcp import Client, StdioServerParameters

    if version("mcp") != SDK:
        raise RuntimeError(f"Install mcp=={SDK} in a separate virtual environment")
    here = Path(__file__).resolve()
    rows = []
    for case, mode, expected_protocol in MATRIX:
        args = ([str(here.with_name("mcp_wire.py")), "--server"] if case == "legacy-auto"
                else [str(here), "--server"])
        target = StdioServerParameters(command=sys.executable, args=args)
        async with Client(target, mode=mode) as client:
            tools = await client.list_tools()
            # The fixture permits fallback only in its explicit legacy scenarios.
            if client.protocol_version != expected_protocol:
                raise ValueError("Unexpected protocol before tool calls")
            # This one-tool lab expects a complete, single-page catalog.
            # A production paginated catalog needs bounded traversal instead.
            if tools.next_cursor is not None or [tool.name for tool in tools.tools] != ["read_record"]:
                raise ValueError("Incomplete or unexpected tool catalog")
            allowed = await client.call_tool("read_record", {"bp": "100"})
            denied = await client.call_tool("read_record", {"bp": "500"})
            # The legacy teaching server returns JSON in its text block only.
            record = allowed.structured_content
            if case == "legacy-auto":
                record = decode_legacy_record(allowed)
            rows.append({"case": case, "mode": mode, "protocol": client.protocol_version,
                         "tools": [tool.name for tool in tools.tools], "record": record,
                         "allowed_error": allowed.is_error, "denied_error": denied.is_error,
                         "denied_structured": denied.structured_content,
                         "denied_text": denied.content[0].text if len(denied.content) == 1 else None})
    verify(rows)
    return {"sdk": version("mcp"), "rows": rows, "gate": True}


class Tests(unittest.TestCase):
    def rows(self):
        return [{"case": case, "mode": mode, "protocol": protocol,
                 "tools": ["read_record"], "record": EXPECTED.copy(),
                 "allowed_error": False, "denied_error": True, "denied_structured": None,
                 "denied_text": '{"error": "DENIED"}'}
                for case, mode, protocol in MATRIX]

    def test_policy(self):
        self.assertEqual(read_record("100"), EXPECTED)
        for bp in ("500", "999", "100 "):
            with self.assertRaisesRegex(ValueError, "DENIED"):
                read_record(bp)

    def test_valid_matrix(self):
        verify(self.rows())

    def test_legacy_result_before_projection(self):
        good = json.dumps(EXPECTED)
        block = SimpleNamespace(type="text", text=good)
        self.assertEqual(decode_legacy_record(SimpleNamespace(
            structured_content=None, content=[block])), EXPECTED)
        for structured, blocks in (
                (None, [SimpleNamespace(type="text", text='{"bp":"500",' + good[1:])]),
                (None, [block, SimpleNamespace(type="text", text='{"bp":"500"}')]),
                ({"bp": "500"}, [block]),
                (None, [SimpleNamespace(type="resource", text=good)]),
                (None, []),
                (None, [SimpleNamespace(type="text", text=100)])):
            with self.subTest(structured=structured, blocks=blocks), self.assertRaises(ValueError):
                decode_legacy_record(SimpleNamespace(structured_content=structured, content=blocks))

    def test_discovery_before_calls(self):
        # A fake SDK boundary: exercise the actual async probe, not just verify().
        expected_versions = (MODERN, LEGACY, LEGACY)
        for names, cursor, versions, expected_calls in (
                (["read_record"], None, expected_versions, 6),
                (["read_record"], "more", expected_versions, 0),
                (["read_record"], "", expected_versions, 0),
                (["read_record", "write_record"], None, expected_versions, 0),
                (["read_record", "read_record"], None, expected_versions, 0),
                (["read_record"], None, (LEGACY, LEGACY, LEGACY), 0),
                (["read_record"], None, (MODERN, MODERN, LEGACY), 2),
                (["read_record"], None, (MODERN, LEGACY, MODERN), 4)):
            with self.subTest(names=names, cursor=cursor, versions=versions):
                calls = []
                cases = iter(versions)

                class Client:
                    def __init__(self, target, mode):
                        self.protocol_version = next(cases)
                        self.text_only = target.args[0].endswith("mcp_wire.py")

                    async def __aenter__(self):
                        return self

                    async def __aexit__(self, *args):
                        pass

                    async def list_tools(self):
                        return SimpleNamespace(tools=[SimpleNamespace(name=n) for n in names],
                                               next_cursor=cursor)

                    async def call_tool(self, name, args):
                        calls.append((name, args["bp"]))
                        denied = args["bp"] != "100"
                        record = {"bp": "100", "source": "1", "target": "0", "status": "AVAILABLE"}
                        payload = {"error": "DENIED"} if denied else record
                        return SimpleNamespace(is_error=denied,
                            structured_content=None if denied or self.text_only else record,
                            content=[SimpleNamespace(type="text", text=json.dumps(payload))])

                sdk = SimpleNamespace(Client=Client, StdioServerParameters=SimpleNamespace)
                with patch.dict(sys.modules, {"mcp": sdk}), patch(f"{__name__}.version", return_value=SDK):
                    if expected_calls == 6:
                        self.assertTrue(asyncio.run(probe())["gate"])
                    else:
                        with self.assertRaises(ValueError):
                            asyncio.run(probe())
                    self.assertEqual(len(calls), expected_calls)

    def test_wrong_version_and_missing_case(self):
        rows = self.rows()
        rows[2]["protocol"] = MODERN
        with self.assertRaises(ValueError):
            verify(rows)
        with self.assertRaises(ValueError):
            verify(self.rows()[:-1])

    def test_evidence_and_denial(self):
        for field, bad in (("record", {"bp": "500"}), ("denied_error", False),
                           ("denied_structured", {"source": "0"}), ("denied_text", "crash"),
                           ("tools", ["read_record", "write_record"]), ("allowed_error", 0)):
            with self.subTest(field=field):
                rows = self.rows()
                rows[0][field] = bad
                with self.assertRaises(ValueError):
                    verify(rows)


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
        print(json.dumps(asyncio.run(asyncio.wait_for(probe(), timeout=45)), indent=2))
