"""Structured MCP result lab for protocol 2025-11-25; synthetic evidence only."""
import argparse
import asyncio
import json
import sys
import unittest
from importlib.metadata import version
from pathlib import Path

from jsonschema import Draft202012Validator

OUTPUT_SCHEMA = {
    "type": "object",
    "oneOf": [
        {"properties": {"bp": {"type": "string", "pattern": "^[0-9]{3}$", "minLength": 3, "maxLength": 3},
                        "source": {"type": ["string", "null"]},
                        "target": {"type": ["string", "null"]},
                        "status": {"enum": ["AVAILABLE", "INSUFFICIENT"]}},
         "required": ["bp", "source", "target", "status"], "additionalProperties": False},
        {"properties": {"error": {"enum": ["DENIED", "INVALID_ARGUMENTS"]}},
         "required": ["error"], "additionalProperties": False},
    ],
}
VALIDATOR = Draft202012Validator(OUTPUT_SCHEMA)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "Duplicate text key")
        result[key] = value
    return result


def make_result(body, failed):
    VALIDATOR.validate(body)
    require(type(failed) is bool and failed == ("error" in body), "Error branch mismatch")
    return {"isError": failed, "structuredContent": body,
            "content": [{"type": "text", "text": json.dumps(body, sort_keys=True)}]}


def accept(result, requested_bp):
    """Return only validated evidence or the minimal error; never forward raw result."""
    require(isinstance(result, dict), "Expected result object")
    body = result.get("structuredContent")
    VALIDATOR.validate(body)
    failed = result.get("isError")
    require(type(failed) is bool and failed == ("error" in body), "Error branch mismatch")
    blocks = result.get("content")
    require(isinstance(blocks, list) and len(blocks) == 1, "Expected one compatibility block")
    block = blocks[0]
    require(isinstance(block, dict) and block.get("type") == "text" and
            isinstance(block.get("text"), str), "Expected JSON text")
    text_body = json.loads(block["text"], object_pairs_hook=unique_object)
    VALIDATOR.validate(text_body)
    require(body == text_body, "Representations disagree")
    if not failed:
        require(body["bp"] == requested_bp, "Wrong record identity")
        complete = body["source"] is not None and body["target"] is not None
        require(body["status"] == ("AVAILABLE" if complete else "INSUFFICIENT"),
                "Status contradicts evidence")
    return dict(body)


def serve():
    from mcp_wire import Server, rpc_error

    server = Server()
    for line in sys.stdin:
        try:
            msg = json.loads(line)
        except ValueError:
            reply = rpc_error(None, -32700, "Parse error")
        else:
            reply = server.handle(msg)
            if reply is not None and "result" in reply:
                if msg["method"] == "tools/list":
                    reply["result"]["tools"] = [dict(tool, outputSchema=OUTPUT_SCHEMA)
                                                for tool in reply["result"]["tools"]]
                elif msg["method"] == "tools/call":
                    old = reply["result"]
                    reply["result"] = make_result(json.loads(old["content"][0]["text"]), old["isError"])
        if reply is not None:
            print(json.dumps(reply), flush=True)


async def probe():
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    from mcp_sdk_client import CASES, PROTOCOL, SDK_VERSION
    from mcp_wire import TOOL

    require(version("mcp") == SDK_VERSION, "Install pinned SDK")
    params = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).resolve()), "--server"])
    async with asyncio.timeout(30):
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                init = await session.initialize()
                require(init.protocolVersion == PROTOCOL, "Unexpected protocol")
                tool, = (await session.list_tools()).tools
                require(tool.name == TOOL["name"] and tool.inputSchema == TOOL["inputSchema"]
                        and tool.outputSchema == OUTPUT_SCHEMA, "Discovery contract changed")
                rows = []
                for args, failed, expected in CASES:
                    result = (await session.call_tool(tool.name, arguments=args)).model_dump(by_alias=True)
                    body = accept(result, args["bp"])
                    require(result["isError"] is failed and body == expected, "Unexpected outcome")
                    rows.append({"arguments": args, "isError": failed, "body": body})
    return {"sdk": SDK_VERSION, "protocol": PROTOCOL, "jsonschema": version("jsonschema"),
            "outputSchema": OUTPUT_SCHEMA, "calls": rows, "gate": True}


class Tests(unittest.TestCase):
    def setUp(self):
        self.good = {"bp": "100", "source": "1", "target": "0", "status": "AVAILABLE"}
        self.denied = {"error": "DENIED"}

    def test_schema_and_success(self):
        Draft202012Validator.check_schema(OUTPUT_SCHEMA)
        self.assertEqual(accept(make_result(self.good, False), "100"), self.good)
        missing = dict(self.good, source=None, status="INSUFFICIENT")
        self.assertEqual(accept(make_result(missing, False), "100"), missing)
        self.assertEqual(accept(make_result(self.denied, True), "500"), self.denied)

    def test_schema_rejects_leaks_and_types(self):
        from jsonschema import ValidationError
        for body in (dict(self.denied, source="0"), dict(self.good, target=0), dict(self.good, bp="100\n"), {}, None):
            with self.subTest(body=body), self.assertRaises(ValidationError):
                accept({"structuredContent": body, "isError": True}, "100")

    def test_two_valid_representations_can_disagree(self):
        result = make_result(self.good, False)
        result["content"][0]["text"] = json.dumps(dict(self.good, target="1"))
        with self.assertRaisesRegex(ValueError, "disagree"):
            accept(result, "100")

    def test_error_branch_and_duplicate(self):
        result = make_result(self.denied, True)
        with self.assertRaisesRegex(ValueError, "branch"):
            accept(dict(result, isError=False), "500")
        result["content"][0]["text"] = '{"error":"INVALID_ARGUMENTS","error":"DENIED"}'
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            accept(result, "500")

    def test_schema_is_not_business_validation(self):
        for body, bp in ((self.good, "200"), (dict(self.good, source=None), "100")):
            with self.subTest(body=body, bp=bp), self.assertRaises(ValueError):
                accept(make_result(body, False), bp)

    def test_missing_compatibility_block(self):
        with self.assertRaisesRegex(ValueError, "compatibility"):
            accept(dict(make_result(self.good, False), content=[]), "100")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--self-test", action="store_true")
    mode.add_argument("--server", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    elif args.server:
        serve()
    else:
        print(json.dumps(asyncio.run(probe()), indent=2))
