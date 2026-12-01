"""Offline enterprise adapter exercise. No SAP connection, credentials or writes."""
import argparse
import json
import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class Reply:
    status: int
    batch: str  # trusted ingestion metadata, NOT an SAP response property
    body: dict


MAPPING = {"100": "0000000900", "200": "0000000800"}
TYPE_MAP = {"A": "Z1", "B": "Z2"}  # invented project-specific conversion
BATCH = "cutover-01"


def reply(key, kind, batch=BATCH):
    return Reply(200, batch, {"d": {"BusinessPartner": key,
                                      "BusinessPartnerType": kind}})


class FixturePort:
    def __init__(self, source, target):
        self.rows = {"source": source, "target": target}
        self.calls = []

    def read(self, system, key):
        self.calls.append((system, key))
        return self.rows[system]


def project(response, expected_key, batch):
    if response.status != 200:
        return None, "HTTP_" + str(response.status)
    if response.batch != batch:
        return None, "WRONG_BATCH"
    row = response.body.get("d") if isinstance(response.body, dict) else None
    if not isinstance(row, dict) or row.get("BusinessPartner") != expected_key:
        return None, "WRONG_ENTITY"
    value = row.get("BusinessPartnerType")
    if not isinstance(value, str) or not value:
        return None, "MISSING_TYPE"
    return value, "OK"


def diagnose(port, source_key, allowed_source, allowed_target, mapping=MAPPING):
    # Scopes and mapping are supplied by trusted application configuration.
    if source_key not in allowed_source:
        return "DENIED", "SOURCE_SCOPE"
    target_key = mapping.get(source_key)
    if not target_key or list(mapping.values()).count(target_key) != 1:
        return "INSUFFICIENT", "IDENTITY_MAPPING"
    if target_key not in allowed_target:
        return "DENIED", "TARGET_SCOPE"
    values = []
    for system, key in (("source", source_key), ("target", target_key)):
        try:
            value, reason = project(port.read(system, key), key, BATCH)
        except OSError:
            return "INSUFFICIENT", system + ":TRANSPORT"
        if reason != "OK":
            return "INSUFFICIENT", system + ":" + reason
        values.append(value)
    expected = TYPE_MAP.get(values[0])
    if expected is None:
        return "INSUFFICIENT", "VALUE_MAPPING"
    return ("MATCH" if expected == values[1] else "MISMATCH"), "COMPARED"


def scenarios():
    s = reply("100", "A")
    t = reply("0000000900", "Z1")
    return [
        ("mapped match", s, t, {"100"}, {"0000000900"}, MAPPING, "MATCH", 2),
        ("mapped difference", s, reply("0000000900", "Z2"), {"100"}, {"0000000900"}, MAPPING, "MISMATCH", 2),
        ("wrong identity", s, reply("0000000800", "Z1"), {"100"}, {"0000000900"}, MAPPING, "INSUFFICIENT", 2),
        ("old batch", s, reply("0000000900", "Z1", "old"), {"100"}, {"0000000900"}, MAPPING, "INSUFFICIENT", 2),
        ("not found", Reply(404, BATCH, {}), t, {"100"}, {"0000000900"}, MAPPING, "INSUFFICIENT", 1),
        ("target denied", s, t, {"100"}, set(), MAPPING, "DENIED", 0),
        ("ambiguous mapping", s, t, {"100"}, {"0000000900"}, {"100": "0000000900", "200": "0000000900"}, "INSUFFICIENT", 0),
        ("unknown conversion", reply("100", "C"), t, {"100"}, {"0000000900"}, MAPPING, "INSUFFICIENT", 2),
        ("upstream forbidden", s, Reply(403, BATCH, {}), {"100"}, {"0000000900"}, MAPPING, "INSUFFICIENT", 2),
    ]


def run(row):
    name, s, t, a, b, mapping, want, count = row
    port = FixturePort(s, t)
    status, reason = diagnose(port, "100", a, b, mapping)
    return {"case": name, "status": status, "reason": reason, "reads": len(port.calls),
            "pass": status == want and len(port.calls) == count}


class Tests(unittest.TestCase):
    def test_scenarios(self):
        for row in scenarios():
            with self.subTest(case=row[0]):
                self.assertTrue(run(row)["pass"])

    def test_key_not_number(self):
        self.assertEqual(project(reply("900", "Z1"), "0000000900", BATCH)[1], "WRONG_ENTITY")

    def test_missing_and_malformed(self):
        for body in ({}, {"d": {"BusinessPartner": "100", "BusinessPartnerType": None}}):
            self.assertIsNone(project(Reply(200, BATCH, body), "100", BATCH)[0])

    def test_source_scope(self):
        p = FixturePort(reply("100", "A"), reply("0000000900", "Z1"))
        self.assertEqual(diagnose(p, "100", set(), {"0000000900"}), ("DENIED", "SOURCE_SCOPE"))
        self.assertEqual(p.calls, [])

    def test_transport_failure(self):
        class Broken:
            def read(self, system, key):
                raise TimeoutError()
        self.assertEqual(diagnose(Broken(), "100", {"100"}, {"0000000900"}),
                         ("INSUFFICIENT", "source:TRANSPORT"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    else:
        rows = [run(row) for row in scenarios()]
        print(json.dumps(rows, indent=2))
        raise SystemExit(0 if all(r["pass"] for r in rows) else 1)
