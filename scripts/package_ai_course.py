"""Bundle the exact public exercises called by the AI Engineering syllabus."""
import argparse
import json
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


SHIFT_GUIDE = """AI Engineering | The sixth tray
https://dkharlanau.github.io/labs/ai-ready/engineering-course/

Start with worksheet.txt. Use fictional data only. To run the optional lab,
extract the whole folder and open a terminal inside ai-engineering.
Use Python 3.10 or later. No packages, API keys or network access are needed.

python3 receiving.py hold
python3 receiving.py --test
python3 experiments.py investigate --incident A
python3 experiments.py search
python3 experiments.py replay
python3 experiments.py compare
python3 shift.py intake
python3 shift.py search --depth 2
python3 shift.py search --depth 3
python3 shift.py resume
python3 shift.py review
python3 review_gate.py
python3 review_gate.py --mode count
python3 judge_calibration.py
python3 -m unittest -v test_receiving test_shift

review_gate.py compares three approval policies on six simulated resumes.
The first two intentionally fail. The revision policy should pass all six.
shift.py uses a temporary SQLite file, discarded at the end of each run.
judge_calibration.py is a separate five-pair comparison using scripted verdicts.

The tool names and model responses are simulated. No inventory is changed.
Change a single observation in receiving.py and predict which tests will fail.
"""


def package(guide, files):
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        for name in ("README.txt", *files):
            # Fixed timestamp, permissions and stored bytes make drift testable.
            member = ZipInfo("ai-engineering/" + name)
            member.create_system = 3
            member.external_attr = 0o100644 << 16
            data = guide.encode() if name == "README.txt" else files[name].read_bytes()
            archive.writestr(member, data)
    return buffer.getvalue()


def outputs():
    # Keep the earlier protocol experiments available at their original URL.
    core = runpy.run_path(str(COURSE / "check_course.py"))["INPUTS"]
    yield ARCHIVE, package(GUIDE, {name: COURSE / name for name in (*core, *EXERCISES)})
    files = {name: COURSE / name for name in (
        "receiving.py", "experiments.py", "test_receiving.py",
        "shift.py", "test_shift.py", "judge_calibration.py", "review_gate.py",
    )}
    files["worksheet.txt"] = ARCHIVE.with_name("ai-engineering-worksheet.txt")
    yield ARCHIVE.with_name("ai-engineering-receiving.zip"), package(SHIFT_GUIDE, files)

    # Render the same synthetic observations in the browser and the Python lab.
    lab = runpy.run_path(str(COURSE / "receiving.py"))
    rows = [lab["run"](scene) for scene in lab["CASES"]]
    if lab["evaluate"]()["failed"]:
        raise ValueError("Receiving decisions disagree with the exercise key")
    history = []
    for time, revision, quality in lab["OBSERVATIONS"]:
        entry = next(scene for scene in lab["CASES"] if scene.name == ("hold" if quality == "hold" else "clear"))
        history.append({"time": time, "revision": revision, "quality": quality,
                        "eligible": lab["run"](entry)["eligible"]})
    data = {"actions": lab["ACTIONS"], "scenes": rows, "history": history}
    yield ROOT / "_data/labs/receiving_drill.json", (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    for path, data in outputs():
        if check:
            if not path.is_file() or path.read_bytes() != data:
                raise SystemExit(f"Refresh {path.name} with python3 scripts/package_ai_course.py")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
