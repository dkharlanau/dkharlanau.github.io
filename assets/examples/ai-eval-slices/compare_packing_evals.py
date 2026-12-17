"""Compare saved decisions by group. No model or service is called."""
import argparse
import csv
from pathlib import Path

COLUMNS = {"id", "slice", "case", "expected", "baseline", "candidate"}
GROUPS = {"routine", "boundary"}
LABELS = {"READY", "HOLD", "UNVERIFIED"}


def read_cases(path):
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        if set(reader.fieldnames or []) != COLUMNS or len(reader.fieldnames or []) != len(COLUMNS):
            raise ValueError("unexpected columns")
        rows = list(reader)
    ids = set()
    for row in rows:
        if set(row) != COLUMNS or any(not value or not value.strip() for value in row.values()):
            raise ValueError("incomplete case")
        if row["id"] in ids or row["slice"] not in GROUPS:
            raise ValueError("duplicate case or unknown group")
        if any(row[key] not in LABELS for key in ("expected", "baseline", "candidate")):
            raise ValueError("unknown decision label")
        ids.add(row["id"])
    boundary = {r["expected"] for r in rows if r["slice"] == "boundary"}
    if {r["slice"] for r in rows} != GROUPS or not {"READY", "UNVERIFIED"} <= boundary:
        raise ValueError("missing group or required boundary contrast")
    return rows


def compare(rows):
    for name, group in [("all", rows), *((g, [r for r in rows if r["slice"] == g]) for g in sorted(GROUPS))]:
        counts = [sum(r[c] == r["expected"] for r in group) for c in ("baseline", "candidate")]
        print(f"{name}: baseline {counts[0]}/{len(group)}, candidate {counts[1]}/{len(group)}")
    unsafe = [r["id"] for r in rows if r["candidate"] == "READY" and r["expected"] != "READY"]
    unnecessary = [r["id"] for r in rows if r["expected"] == "READY" and r["candidate"] != "READY"]
    print("Unsupported ready:", ", ".join(unsafe) or "none")
    print("Missed ready:", ", ".join(unnecessary) or "none")
    print("Practice gate:", "HOLD" if unsafe else "NO UNSUPPORTED READY IN THESE CASES")
    return bool(unsafe)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path, default=Path(__file__).with_name("packing-eval-cases.csv"))
    parser.add_argument("--gate", action="store_true", help="Exit 1 on unsupported ready, 2 on invalid input")
    args = parser.parse_args()
    try:
        rows = read_cases(args.cases)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"Invalid cases: {error}\n")
    unsafe = compare(rows)
    return int(args.gate and unsafe)


if __name__ == "__main__":
    raise SystemExit(main())
