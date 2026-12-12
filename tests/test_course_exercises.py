"""Keep the downloadable exercises and published credit examples reproducible."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def test_course_archive_matches_current_exercises():
    subprocess.run([sys.executable, "scripts/package_ai_course.py", "--check"], check=True, cwd=ROOT)


def test_credit_decisions_do_not_change_on_transport_replay():
    result = subprocess.run(
        [sys.executable, "labs/solution-architecture-bytes/experiments/credit_capacity.py"],
        check=True, capture_output=True, text=True, cwd=ROOT,
    )
    assert result.stdout.splitlines() == [
        "stale snapshot: exposure=110,000",
        "serialized: A=reserved, B=hold, exposure=90,000",
        "after payment: replay B=hold, exposure=80,000",
        "new decision: B=reserved, exposure=100,000",
    ]
