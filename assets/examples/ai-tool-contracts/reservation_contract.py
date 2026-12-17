"""Read-only practice: keep the meaning of an age field through a contract change."""
import json
import unittest

CONFIRMED_ORDER = "A101"
MAX_AGE_SECONDS = 900
FORMATS = {1: ("age_minutes", 60), 2: ("age_seconds", 1)}


def check(raw, accepted_versions=(1, 2)):
    try:
        record = json.loads(raw)
    except (ValueError, RecursionError):
        return "unverified: invalid JSON"
    if not isinstance(record, dict):
        return "unverified: expected one record"
    version = record.get("version")
    if type(version) is not int or version not in accepted_versions or version not in FORMATS:
        return "unverified: unsupported version"
    field, units = FORMATS[version]
    if set(record) != {"version", "order_id", field}:
        return "unverified: fields do not match version"
    if record["order_id"] != CONFIRMED_ORDER:
        return "unverified: wrong order"
    age = record[field]
    if type(age) is not int or age < 0:
        return "unverified: invalid age"
    if age * units > MAX_AGE_SECONDS:
        return "unverified: stale"
    return "fresh evidence"


def provider_view(age_seconds, version):
    """Model a provider that still serves a v1 view to old readers.

    This fixture covers whole-minute input only. A finer time value cannot
    safely be converted to this legacy contract without an agreed policy.
    """
    if version == 1 and age_seconds % 60 == 0:
        return json.dumps({"version": 1, "order_id": CONFIRMED_ORDER,
                           "age_minutes": age_seconds // 60})
    if version == 2:
        return json.dumps({"version": 2, "order_id": CONFIRMED_ORDER,
                           "age_seconds": age_seconds})
    raise ValueError("no supported representation")


class ContractTests(unittest.TestCase):
    def test_rollout_matrix(self):
        # Twelve independently stated expectations: two ages across six pairings.
        pairs = [
            ("old reader / old provider", (1,), 1, "fresh evidence", "unverified: stale"),
            ("mixed reader / old provider", (1, 2), 1, "fresh evidence", "unverified: stale"),
            ("old reader / upgraded provider with legacy view", (1,), 1, "fresh evidence", "unverified: stale"),
            ("mixed reader / upgraded provider with legacy view", (1, 2), 1, "fresh evidence", "unverified: stale"),
            ("mixed reader / upgraded provider with new view", (1, 2), 2, "fresh evidence", "unverified: stale"),
            ("old reader / upgraded provider sends new view by mistake", (1,), 2,
             "unverified: unsupported version", "unverified: unsupported version"),
        ]
        for name, versions, provider_version, at_limit, too_old in pairs:
            for seconds, expected in ((900, at_limit), (960, too_old)):
                with self.subTest(pair=name, seconds=seconds):
                    self.assertEqual(check(provider_view(seconds, provider_version), versions), expected)

    def test_do_not_round_into_current(self):
        with self.assertRaises(ValueError):
            provider_view(901, 1)
        self.assertEqual(check(provider_view(901, 2)), "unverified: stale")

    def test_contract_pairs(self):
        cases = [
            ('{"version":1,"order_id":"A101","age_minutes":15}', (1,), "fresh evidence"),
            ('{"version":1,"order_id":"A101","age_minutes":16}', (1,2), "unverified: stale"),
            ('{"version":2,"order_id":"A101","age_seconds":900}', (1,2), "fresh evidence"),
            ('{"version":2,"order_id":"A101","age_seconds":901}', (1,2), "unverified: stale"),
            ('{"version":2,"order_id":"A101","age_seconds":120}', (1,), "unverified: unsupported version"),
            ('{"version":2,"order_id":"A101","age_minutes":1}', (1,2), "unverified: fields do not match version"),
            ('{"version":1,"order_id":"A101","age_minutes":true}', (1,2), "unverified: invalid age"),
            ('{"version":2,"order_id":"B202","age_seconds":120}', (1,2), "unverified: wrong order"),
            ('{"version":3,"order_id":"A101","age_seconds":120}', (1,2), "unverified: unsupported version"),
            ('{"order_id":"A101","age":16}', (1,2), "unverified: unsupported version"),
        ]
        for record, versions, expected in cases:
            with self.subTest(record=record, versions=versions):
                self.assertEqual(expected, check(record, versions))
                print(f"{versions} {record}: {expected}")


if __name__ == "__main__":
    unittest.main()
