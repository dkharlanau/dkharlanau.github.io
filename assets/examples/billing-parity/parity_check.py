"""Compare classroom observations against stated business outcomes, offline."""
import argparse
import json
from pathlib import Path


def differences(expected, observed):
    return sorted(key for key, value in expected.items()
                  if key not in observed or type(observed[key]) is not type(value)
                  or observed[key] != value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", nargs="?", type=Path,
                        default=Path(__file__).with_name("cases.json"))
    args = parser.parse_args()
    cases = json.loads(args.cases.read_text(encoding="utf-8"))
    if not cases:
        parser.error("At least one case is required.")
    hold = False
    for case in cases:
        legacy = differences(case["expected"], case["legacy"])
        candidate = differences(case["expected"], case["candidate"])
        print(f'{case["id"]}: legacy={legacy or "matches"}; candidate={candidate or "matches"}')
        hold = hold or bool(candidate)
    print("Candidate: HOLD" if hold else "Candidate: matches these practice cases")
    return int(hold)


if __name__ == "__main__":
    raise SystemExit(main())
