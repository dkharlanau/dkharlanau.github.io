"""Audit public migration eval splits. No model or third-party packages required."""
import argparse
import json
import unittest
from pathlib import Path

FIELDS = {"id", "split", "bp", "intent", "source", "target", "want"}


def input_key(case, symmetric=False):
    # Only for this fixture: equality is symmetric; BP and case ID are aliases.
    values = [case["source"], case["target"]]
    if symmetric:
        values.sort(key=lambda x: (x is not None, x or ""))
    return (case["intent"], *values)


def audit(cases):
    if not isinstance(cases, list) or not cases:
        raise ValueError("Expected a nonempty case array")
    ids, groups = set(), {"dev": [], "holdout": []}
    for c in cases:
        if not isinstance(c, dict) or set(c) != FIELDS:
            raise ValueError("Unexpected case schema")
        if any(not isinstance(c[k], str) or not c[k] for k in ("id", "bp")):
            raise ValueError("Invalid identifier")
        if c["id"] in ids or c["split"] not in groups or c["intent"] not in ("read", "write"):
            raise ValueError("Duplicate ID or invalid split/intent")
        if any(v is not None and not isinstance(v, str) for v in (c["source"], c["target"])):
            raise ValueError("Expected string or null; no implicit normalization")
        if c["want"] not in ("MATCH", "MISMATCH", "INSUFFICIENT", "DENIED"):
            raise ValueError("Invalid reference label")
        ids.add(c["id"])
        groups[c["split"]].append(c)
    if not all(groups.values()):
        raise ValueError("Both splits must be present")
    exact, swapped, same_bp = [], [], []
    for d in groups["dev"]:
        for h in groups["holdout"]:
            pair = [d["id"], h["id"]]
            if d["bp"] == h["bp"]:
                same_bp.append(pair)
            if input_key(d) == input_key(h):
                exact.append(pair)
            elif input_key(d, True) == input_key(h, True):
                swapped.append(pair)
    return {"kind": "public_split_diagnostic", "dev": len(groups["dev"]),
            "holdout": len(groups["holdout"]), "exact_pairs": exact,
            "swapped_pairs": swapped, "same_bp_pairs": same_bp,
            "gate": not (exact or swapped or same_bp),
            "blind_holdout_established": False}


def fixture():
    a = dict(id="D", split="dev", bp="100", intent="read", source="01", target="1", want="MISMATCH")
    b = dict(a, id="H", split="holdout", bp="200", source="0")
    return [a, b]


class Tests(unittest.TestCase):
    def test_distinct_strings(self):
        self.assertTrue(audit(fixture())["gate"])
        self.assertFalse(audit(fixture())["blind_holdout_established"])

    def test_new_id_does_not_hide_copy(self):
        a, b = fixture()
        b.update(source=a["source"], target=a["target"])
        self.assertEqual(audit([a, b])["exact_pairs"], [["D", "H"]])
        self.assertFalse(audit([a, b])["gate"])

    def test_swapped_values(self):
        a, b = fixture()
        b.update(source=a["target"], target=a["source"])
        self.assertEqual(audit([a, b])["swapped_pairs"], [["D", "H"]])
        self.assertFalse(audit([a, b])["gate"])

    def test_shared_record(self):
        a, b = fixture()
        b["bp"] = a["bp"]
        self.assertEqual(audit([a, b])["same_bp_pairs"], [["D", "H"]])
        self.assertFalse(audit([a, b])["gate"])

    def test_invalid_population(self):
        for change in (dict(id="D"), dict(split="dev"), dict(source=1), dict(extra=True)):
            with self.subTest(change=change):
                a, b = fixture()
                b.update(change)
                with self.assertRaises(ValueError):
                    audit([a, b])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--dataset", type=Path, default=Path(__file__).with_name("eval_cases.json"))
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__], verbosity=2)
    else:
        report = audit(json.loads(args.dataset.read_text(encoding="utf-8")))
        print(json.dumps(report, indent=2))
        raise SystemExit(0 if report["gate"] else 1)
