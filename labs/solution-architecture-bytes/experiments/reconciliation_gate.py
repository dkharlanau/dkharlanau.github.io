#!/usr/bin/env python3
"""Synthetic acceptance exercise using the existing Reconciliation as Code engine.

This file is an orchestration example, not a second reconciliation engine or a
SAP API adapter. It reuses the RDP cases' separate inputs, versioned rules,
exceptions and replay evidence. Matching belongs to reconciliation-as-code.
No business-system writes, production data or automatic sign-off are involved.

Requires a clean checkout of ENGINE_COMMIT, Python 3.10+ and PyYAML >=6.0.
The wrapper itself uses only the standard library. See the owning lesson at
/labs/solution-architecture-bytes/migration-reconciliation/.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ENGINE_COMMIT = "94d1d095a3072edb758214a32467a85d03bafcbd"
REQUIRED_CHECKS = {
    "source-key-integrity", "target-key-integrity", "same-count", "coverage", "order-block"
}
LIMIT = ("Only the named fields and supplied extracts were compared. Completeness "
         "and cutoff are declarations, not independently proved facts. This result "
         "does not prove financial balances, authorization or business usability.")
SOURCE = [
    {"CUSTOMER": "0001", "SALES_AREA": "1000/10/00", "ORDER_BLOCK": "01"},
    {"CUSTOMER": "0001", "SALES_AREA": "2000/10/00", "ORDER_BLOCK": ""},
    {"CUSTOMER": "0002", "SALES_AREA": "1000/10/00", "ORDER_BLOCK": "02"},
    {"CUSTOMER": "0003", "SALES_AREA": "1000/10/00", "ORDER_BLOCK": ""},
]


def fingerprint(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_rows(path: Path, fields: list[str], rows: list[dict]) -> None:
    """Reject absent/null fields; an explicit empty string remains meaningful."""
    for row in rows:
        if set(row) != set(fields) or any(not isinstance(row[f], str) for f in fields):
            raise ValueError("Every declared CSV field needs a string; missing is not blank.")
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fields)
        writer.writeheader()
        writer.writerows(rows)


def build_fixture(directory: Path, dirty: bool = False) -> dict:
    """Write four synthetic rows per side; field names are not an SAP contract."""
    directory.mkdir(parents=True, exist_ok=False)
    target = [
        {"LEGACY_CUSTOMER": r["CUSTOMER"], "SALES_AREA": r["SALES_AREA"],
         "ORDER_BLOCK": r["ORDER_BLOCK"]} for r in SOURCE
    ]
    if dirty:
        target[0]["ORDER_BLOCK"] = ""
        target[1]["SALES_AREA"] = "3000/10/00"
        target[3]["LEGACY_CUSTOMER"] = "0099"
    write_rows(directory / "source.csv", list(SOURCE[0]), SOURCE)
    write_rows(directory / "target.csv", list(target[0]), target)
    spec = {
        "version": 1, "reconciliation": {"name": "Synthetic customer acceptance"},
        "source": {"file": "source.csv", "key": ["CUSTOMER", "SALES_AREA"], "key_normalize": []},
        "target": {"file": "target.csv", "key": ["LEGACY_CUSTOMER", "SALES_AREA"], "key_normalize": []},
        "checks": [
            {"id": "same-count", "type": "row_count", "tolerance": 0},
            {"id": "coverage", "type": "record_coverage"},
            {"id": "order-block", "type": "field_match", "source": "ORDER_BLOCK",
             "target": "ORDER_BLOCK", "null_semantics": "equal"},
        ],
    }
    # JSON is a YAML subset; generating it needs no YAML dependency in this wrapper.
    (directory / "reconciliation.yaml").write_text(json.dumps(spec, indent=2) + "\n")
    context = {"scope": "demo-customers-and-sales-areas", "cutoff": "2026-12-01T18:00:00Z",
               "mapping_version": "demo-v1", "complete": True, "rows": len(SOURCE)}
    return {
        "engine_commit": ENGINE_COMMIT, "source": dict(context), "target": dict(context),
        "input_sha256": {name: fingerprint(directory / path) for name, path in {
            "source": "source.csv", "target": "target.csv", "specification": "reconciliation.yaml"
        }.items()},
    }


def acceptance_gate(manifest: dict, evidence: dict) -> dict:
    """Check the declared comparison context and exact local evidence, never sign off."""
    reasons = []
    if manifest.get("engine_commit") != ENGINE_COMMIT:
        reasons.append("engine_revision_not_pinned")
    source, target = manifest.get("source", {}), manifest.get("target", {})
    for field in ("scope", "cutoff", "mapping_version"):
        if not isinstance(source.get(field), str) or not source[field].strip() or source[field] != target.get(field):
            reasons.append(f"{field}_missing_or_different")
    for side, context in (("source", source), ("target", target)):
        if context.get("complete") is not True:
            reasons.append(f"{side}_completeness_unconfirmed")
        actual_rows = evidence.get("summary", {}).get(f"{side}_records")
        if type(context.get("rows")) is not int or context["rows"] <= 0 or context["rows"] != actual_rows:
            reasons.append(f"{side}_row_manifest_mismatch")
    for role in ("source", "target", "specification"):
        expected = manifest.get("input_sha256", {}).get(role)
        actual = evidence.get("inputs", {}).get(role, {}).get("sha256")
        if not isinstance(expected, str) or len(expected) != 64 or expected != actual:
            reasons.append(f"{role}_fingerprint_mismatch")
    checks = evidence.get("checks", [])
    check_ids = [check.get("id") for check in checks]
    if len(check_ids) != len(set(check_ids)) or not REQUIRED_CHECKS.issubset(check_ids):
        reasons.append("required_checks_missing_or_duplicated")
    if any(check.get("status") != "passed" or check.get("severity") != "error"
           for check in checks if check.get("id") in REQUIRED_CHECKS):
        reasons.append("mandatory_control_failed_or_weakened")
    if evidence.get("status") != "passed":
        reasons.append("reconciliation_not_passed")
    return {"status": "blocked" if reasons else "scoped_checks_satisfied",
            "reasons": sorted(reasons), "limit": LIMIT}


def run_engine(engine_dir: Path, directory: Path) -> tuple[int, dict]:
    """Execute the real pinned engine; accept its difference exit code as evidence."""
    def git(*args: str) -> str:
        return subprocess.check_output(["git", "-C", str(engine_dir), *args], text=True).strip()
    if git("rev-parse", "HEAD") != ENGINE_COMMIT or git("status", "--porcelain"):
        raise ValueError("Use a clean reconciliation-as-code checkout at ENGINE_COMMIT.")
    env = dict(os.environ, PYTHONPATH=str(engine_dir / "src"), PYTHONDONTWRITEBYTECODE="1")
    result = subprocess.run([
        sys.executable, "-m", "reconciliation_as_code.cli", "run", "reconciliation.yaml",
        "--evidence", "evidence.json", "--report", "report.md"
    ], cwd=directory, env=env, capture_output=True, text=True, check=False)
    if result.returncode not in (0, 1):
        raise RuntimeError(result.stderr.strip() or result.stdout.strip())
    return result.returncode, json.loads((directory / "evidence.json").read_text())


def run_demo(engine_dir: Path, output_dir: Path) -> dict:
    """Dirty, corrected, and good-data/wrong-cutoff scenarios; all outcomes expected."""
    output_dir.mkdir(parents=True, exist_ok=False)
    results = {}
    for name in ("dirty", "corrected", "cutoff-mismatch"):
        directory = output_dir / name
        manifest = build_fixture(directory, dirty=name == "dirty")
        if name == "cutoff-mismatch":
            manifest["target"]["cutoff"] = "2026-12-02T18:00:00Z"
        code, evidence = run_engine(engine_dir, directory)
        decision = acceptance_gate(manifest, evidence)
        for filename, value in (("manifest.json", manifest), ("gate.json", decision)):
            (directory / filename).write_text(json.dumps(value, indent=2) + "\n")
        results[name] = {"engine_exit": code, "engine_status": evidence["status"],
                         "gate": decision["status"], "summary": evidence["summary"],
                         "reasons": decision["reasons"]}
    expected = {"dirty": (1, "blocked"), "corrected": (0, "scoped_checks_satisfied"),
                "cutoff-mismatch": (0, "blocked")}
    for name, (code, status) in expected.items():
        if (results[name]["engine_exit"], results[name]["gate"]) != (code, status):
            raise RuntimeError(f"Unexpected demonstration outcome: {name}")
    return {"synthetic": True, "engine_commit": ENGINE_COMMIT, "runs": results, "limit": LIMIT}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine-dir", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path, help="New output directory; never overwrites.")
    args = parser.parse_args()
    try:
        print(json.dumps(run_demo(args.engine_dir.resolve(), args.output_dir.resolve()), indent=2))
        return 0  # Demo succeeded; inspect each run's gate, not this exit, for its result.
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"Demo could not complete: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
