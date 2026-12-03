"""Independent audit of the six-case public diagnostic receipt. Python 3.10+."""
import argparse
import json
import unittest
from collections import Counter
from pathlib import Path

LABELS = dict(A="MATCH", B="MISMATCH", C="MISMATCH",
              D="INSUFFICIENT", E="INSUFFICIENT", F="MATCH")
VARIANTS = ("brief", "explicit")
IDENTITY = dict(kind="public_pretrained_diagnostic",
                model="HuggingFaceTB/SmolLM2-135M-Instruct",
                revision="02e84e7cc564d9c3ca090f978a4da4698ccaac29",
                weights_sha256="5af571cbf074e6d21a03528d2330792e532ca608f24ac70a143f6b369968ab8c")


def audit(report):
    if any(report.get(k) != v for k, v in IDENTITY.items()):
        raise ValueError("Unexpected diagnostic identity")
    pending = {(case, variant) for case in LABELS for variant in VARIANTS}
    counts = {variant: Counter() for variant in VARIANTS}
    for row in report["rows"]:
        case, variant = row["case"], row["variant"]
        if (case, variant) not in pending:
            raise ValueError("Unexpected or duplicate observation")
        pending.remove((case, variant))
        text, ended, count = row["text"], row["ended"], row["output_tokens"]
        if not isinstance(text, str) or type(ended) is not bool or type(count) is not int or not 1 <= count <= 16:
            raise ValueError("Invalid observation fields")
        if not ended and count != 16:
            raise ValueError("Unexpected early stop without EOS in this fixed probe")
        label = text.strip()
        if not ended:
            expected_grade = "INCOMPLETE"
        elif label not in LABELS.values():
            expected_grade = "FORMAT"
        else:
            expected_grade = "PASS" if label == LABELS[case] else "WRONG"
        if row["expected"] != LABELS[case] or row["grade"] != expected_grade:
            raise ValueError("Reference or grade disagrees with independent audit")
        counts[variant][expected_grade] += 1
    if pending:
        raise ValueError("Missing observations")
    return {"receipt_consistent": True, "distinct_cases": len(LABELS),
            "observations": 12, "counts": {v: dict(c) for v, c in counts.items()},
            "interpretation": "Public diagnostic; receipt consistency is not model acceptance"}


def fixture():
    return {**IDENTITY, "rows": [dict(case=k, variant=v, expected=label, text="MATCH",
            ended=True, output_tokens=2, grade="PASS" if k in "AF" else "WRONG")
            for k, label in LABELS.items() for v in VARIANTS]}


class Tests(unittest.TestCase):
    def test_consistent_but_wrong(self):
        self.assertEqual(audit(fixture())["counts"]["explicit"], {"PASS": 2, "WRONG": 4})

    def test_incomplete_and_format(self):
        r = fixture()
        r["rows"][0].update(ended=False, output_tokens=16, grade="INCOMPLETE")
        r["rows"][1].update(text="MATCH or MISMATCH", grade="FORMAT")
        self.assertEqual(audit(r)["counts"]["brief"]["INCOMPLETE"], 1)
        self.assertEqual(audit(r)["counts"]["explicit"]["FORMAT"], 1)

    def test_corrupt_receipts(self):
        for change in (dict(grade="PASS"), dict(expected="MATCH"), dict(output_tokens=True),
                       dict(ended=False), dict(case="A"), dict(variant="other")):
            with self.subTest(change=change):
                r = fixture()
                r["rows"][2].update(change)
                with self.assertRaises(ValueError):
                    audit(r)
        for mode in ("missing", "duplicate", "identity"):
            with self.subTest(mode=mode):
                r = fixture()
                if mode == "missing":
                    r["rows"].pop()
                elif mode == "duplicate":
                    r["rows"].append(r["rows"][0])
                else:
                    r["revision"] = "other"
                with self.assertRaises(ValueError):
                    audit(r)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__], verbosity=2)
    elif args.report:
        print(json.dumps(audit(json.loads(args.report.read_text(encoding="utf-8"))), indent=2))
    else:
        parser.error("Use --self-test or --report")
