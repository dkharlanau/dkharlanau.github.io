"""Write a reviewable record for the offline course fixture, not a release approval."""
import argparse
import hashlib
import json
from pathlib import Path

from packing_replay import replay, summarize


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_receipt(cases, expected):
    if not cases or set(cases) != set(expected):
        raise ValueError("expected a nonempty, complete answer key for this case set")
    rows = []
    for case_id, case in cases.items():
        observed = replay(case)
        reference = expected[case_id]
        rows.append({
            "id": case_id,
            "matches_key": summarize(observed) == reference,
            "expected": reference,
            "observed": observed,
        })
    passed = sum(row["matches_key"] for row in rows)
    return {
        "scope": "Local practice cases only; no model, SAP system, or production write",
        "verdict": "lab_checks_passed" if passed == len(rows) else "hold",
        "matched": passed,
        "case_count": len(rows),
        "cases": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    here = Path(__file__).parent
    parser.add_argument("--cases", type=Path, default=here / "packing-cases.json")
    parser.add_argument("--key", type=Path, default=here / "expected-outcomes.json")
    cfg = parser.parse_args()
    try:
        receipt = build_receipt(
            json.loads(cfg.cases.read_text(encoding="utf-8")),
            json.loads(cfg.key.read_text(encoding="utf-8")),
        )
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    receipt["sha256"] = {
        "input_cases": digest(cfg.cases),
        "answer_key": digest(cfg.key),
        "decision_code": digest(here / "packing_replay.py"),
    }
    print(json.dumps(receipt, ensure_ascii=False, indent=2))
    return 0 if receipt["verdict"] == "lab_checks_passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
