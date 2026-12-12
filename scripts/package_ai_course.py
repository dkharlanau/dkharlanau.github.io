"""Bundle the exact public exercises called by the AI Engineering syllabus."""
import argparse
from io import BytesIO
from pathlib import Path
import runpy
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "labs/ai-ready/engineering-course"
ARCHIVE = ROOT / "assets/downloads/ai-engineering-offline.zip"
EXERCISES = ("evidence_coverage.py", "cancellation_receipt.py", "cancellation_order_eval.py",
             "responses_probe.py", "responses_integration.py")
GUIDE = """AI Engineering | Dzmitryi Kharlanau
https://dkharlanau.github.io/labs/ai-ready/engineering-course/

Extract this directory. Review the Python files before running them.
Use Python 3.10+ with the standard library. The exercises use fictional data,
subprocesses and temporary HTTP servers on loopback. Allow local connections.
No model, API token, external service or business data is needed.

Run these from the extracted directory, in order.
    python3 lab.py --gate
    python3 evidence_coverage.py
    python3 cancellation_order_eval.py
    python3 responses_integration.py

Run the separate core regression suite.
    python3 check_course.py --self-test
    python3 check_course.py --timeout 60 > course-report.json

Inspect the gate and individual results in course-report.json. Some negative
examples must fail for the gate to pass. This suite checks the core only.
The three additional phase experiments above have their own outputs.
Optional provider and pretrained model exercises are outside this package.
"""


def package():
    core = runpy.run_path(str(COURSE / "check_course.py"))["INPUTS"]
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        for name in ("README.txt", *core, *EXERCISES):
            # Fixed timestamp, permissions and stored bytes make drift testable.
            member = ZipInfo("ai-engineering/" + name)
            member.create_system = 3
            member.external_attr = 0o100644 << 16
            data = GUIDE.encode() if name == "README.txt" else (COURSE / name).read_bytes()
            archive.writestr(member, data)
    return buffer.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    if parser.parse_args().check:
        if not ARCHIVE.is_file() or ARCHIVE.read_bytes() != package():
            raise SystemExit("Refresh the exercises with python3 scripts/package_ai_course.py")
    else:
        ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
        ARCHIVE.write_bytes(package())
