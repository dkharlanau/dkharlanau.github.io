"""One-worker exercise for a read-only report comparison. No model calls."""
import argparse
import sqlite3
from contextlib import closing

JOB = "compare-april-may"
# These labels stand for immutable fixture revisions, not names of live files.
REPORTS = {"April-v1": 128, "May-v1": 117}


def choose_comparison():
    """A saved tool suggestion stands in for the LLM turn."""
    return "compare_reports"


def compare_reports(old_version, new_version):
    return REPORTS[new_version] - REPORTS[old_version]


def after_compare(db, job_id, result):
    """The application's hook owns the durable completion record."""
    with db:
        db.execute(
            "UPDATE jobs SET result = ?, status = 'complete' WHERE id = ?",
            (result, job_id),
        )


def run(db, stop):
    db.execute(
        "CREATE TABLE IF NOT EXISTS jobs (id TEXT PRIMARY KEY, old_version TEXT, "
        "new_version TEXT, status TEXT, result INTEGER)"
    )
    with db:
        db.execute(
            "INSERT OR IGNORE INTO jobs VALUES (?, ?, ?, 'waiting', NULL)",
            (JOB, "April-v1", "May-v1"),
        )
    old, new, status, result = db.execute(
        "SELECT old_version, new_version, status, result FROM jobs WHERE id = ?",
        (JOB,),
    ).fetchone()
    if status == "complete":
        print(f"Saved result: {result}")
        return
    if choose_comparison() != "compare_reports":
        raise SystemExit("Tool suggestion not allowed")
    print("Running comparison", flush=True)
    result = compare_reports(old, new)
    if stop == "before-hook":
        raise SystemExit("Rehearsal stop before hook")
    after_compare(db, JOB, result)
    if stop == "after-hook":
        raise SystemExit("Rehearsal stop after hook")
    print(f"May change: {result}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database")
    parser.add_argument("--stop", choices=["before-hook", "after-hook"])
    args = parser.parse_args()
    with closing(sqlite3.connect(args.database)) as db:
        run(db, args.stop)
