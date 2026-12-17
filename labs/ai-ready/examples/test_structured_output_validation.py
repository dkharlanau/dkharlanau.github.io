"""Run beside the exercise with python3 -m unittest test_structured_output_validation."""
import json
import unittest

from structured_output_validation import validate


class ProposalTests(unittest.TestCase):
    base = {"category": "bug", "priority": "high", "project_id": "alpha", "summary": "Login fails"}

    def test_format_and_context(self):
        cases = [
            ("confirmed", {}, "alpha", ("preview", "confirmed_project")),
            ("known but wrong", {"project_id": "beta"}, "alpha", ("reject", "different_project")),
            ("invented", {"project_id": "gamma"}, "alpha", ("reject", "unknown_project")),
            ("unconfirmed", {}, "", ("reject", "unconfirmed_context")),
            ("wrong type", {"priority": []}, "alpha", ("reject", "expected_text")),
            ("null", {"project_id": None}, "alpha", ("reject", "expected_text")),
            ("invalid label", {"priority": "urgent"}, "alpha", ("reject", "unknown_label")),
            ("extra action field", {"action": "send"}, "alpha", ("reject", "unexpected_fields")),
            ("empty summary", {"summary": " "}, "alpha", ("reject", "invalid_summary")),
            ("long summary", {"summary": "x" * 241}, "alpha", ("reject", "invalid_summary")),
        ]
        for name, change, scope, expected in cases:
            with self.subTest(name=name):
                self.assertEqual(expected, validate(json.dumps(self.base | change), scope))

    def test_wire_input(self):
        cases = [
            ("[", "invalid_json"),
            ("[]", "expected_object"),
            ("null", "expected_object"),
            ("{}", "unexpected_fields"),
            ('{"category":"bug","category":"request"}', "invalid_json"),
            ('{"priority":NaN}', "invalid_json"),
        ]
        for raw, reason in cases:
            with self.subTest(raw=raw):
                self.assertEqual(("reject", reason), validate(raw, "alpha"))
