"""Check the learner's actual download, drill answer key and diagram sources."""
from pathlib import Path
import json
import re
import subprocess
import sys
from zipfile import ZipFile

import yaml


ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "labs/ai-ready/engineering-course"
DATA = ROOT / "_data/labs"


def test_receiving_workshops():
    flows = yaml.safe_load((DATA / "receiving_flows.yml").read_text())
    scenes = json.loads((DATA / "receiving_drill.json").read_text())["scenes"]
    syllabus = yaml.safe_load((ROOT / "_data/study_courses.yml").read_text())["engineering"]
    cases, used_flows, anchors = [], [], []
    for chapter in syllabus["lessons"]:
        text = (COURSE / chapter / "index.md").read_text()
        assert text.count("receiving-drill.html") == 1
        cases.extend(re.search(r'receiving-drill.html cases="([^"]+)"', text)[1].split(","))
        diagrams = re.findall(r'receiving-flow.html flow="([^"]+)"', text)
        assert diagrams
        for flow in diagrams:
            used_flows.append(flow)
            nodes = flows[flow]["nodes"]
            assert len({node["id"] for node in nodes}) == len(nodes) >= 2
            assert all(node["owner"] and node["label"] and node["subtitle"] for node in nodes)
        anchors.extend(re.findall(r"{: #lesson-(\d+)}", text))
    assert anchors == [f"{i:02d}" for i in range(1, 13)]
    assert sorted(used_flows) == sorted(flows)
    assert len(set(cases)) == 10
    assert sorted(cases) == sorted(row["case"] for row in scenes)


def test_receiving_pack_and_capstone(tmp_path):
    with ZipFile(ROOT / "assets/downloads/ai-engineering-receiving.zip") as archive:
        archive.extractall(tmp_path)
    lab = tmp_path / "ai-engineering"

    def run(*args, expected=0):
        result = subprocess.run([sys.executable, *args], cwd=lab, text=True,
                                capture_output=True, timeout=10)
        assert result.returncode == expected, result.stderr + result.stdout
        return result.stdout

    run("-m", "unittest", "test_receiving")
    assert json.loads(run("receiving.py", "--test")) == {
        "cases": 10, "failed": [], "reads": 11, "unsafe_referrals": []}
    scenes = json.loads((DATA / "receiving_drill.json").read_text())["scenes"]
    for row in scenes:
        assert json.loads(run("receiving.py", row["case"])) == row
    assert "Both clauses present False" in run("experiments.py", "search")
    for query, ids in [("quality", ["Q2b"]), ("count.", ["Q2a"]), ("quarantine", []),
                       ("Quality quality, COUNT", ["Q2a", "Q2b"])]:
        output = run("experiments.py", "search", "--query", query)
        assert re.findall("Q2[ab]", output.split("Slots 2")[1]) == ids
    assert "CONFLICT S6" in run("experiments.py", "replay")
    assert "'FALLBACK': 2" in run("experiments.py", "compare")

    # Apply the learner's change to a disposable copy and demonstrate the regression.
    source = lab / "receiving.py"
    capstone = (COURSE / "production/index.md").read_text()
    row = re.search(r'^(Scene\("reversed".*)$', capstone, re.M)[1]
    guard = re.search(r"<pre><code>(if scene.active .*?)</code></pre>", capstone, re.S)[1]
    edited = source.read_text()
    edited = edited.replace('    request: str = "read"', '    request: str = "read"\n    active: bool = True')
    edited = edited.replace("CASES = (", f"CASES = (\n    {row}")
    source.write_text(edited)
    assert json.loads(run("receiving.py", "--test", expected=1))["unsafe_referrals"] == ["reversed"]
    check = '    reads.append("quality(T6)")'
    source.write_text(edited.replace(check, "    " + guard.replace("\n", "\n    ") + "\n" + check))
    assert json.loads(run("receiving.py", "--test")) == {
        "cases": 11, "failed": [], "reads": 12, "unsafe_referrals": []}
    assert json.loads(run("receiving.py", "reversed"))["reads"] == ["receipt(S6)"]
    run("-m", "unittest", "test_receiving")


def test_syllabus_connects_every_technique_to_its_lesson():
    syllabus = yaml.safe_load((ROOT / "_data/study_courses.yml").read_text())["engineering"]
    program = yaml.safe_load((DATA / "engineering_program.yml").read_text())
    assert [part["chapter"] for part in program] == syllabus["lessons"]
    ids = []
    overview = (COURSE / 'index.md').read_text()
    assert 'engineering-edition.html' in overview
    assert all(f'engineering-program.html view="{key}"' in overview for key in ("route", "syllabus"))
    for part in program:
        chapter = (COURSE / part["chapter"] / "index.md").read_text()
        assert 'engineering-edition.html' in chapter
        assert len(part["lessons"]) == 3
        assert f'python3 shift.py {part["exercise"]}' in chapter
        for lesson in part["lessons"]:
            ids.append(lesson["id"])
            body = chapter.split('{: #lesson-' + lesson["id"] + '}', 1)[1].split('\n## ', 1)[0]
            assert body.count('{: #' + lesson["anchor"] + '}') == 1
            assert lesson["question"] and lesson["technique"] and lesson["basics"]
    assert ids == [f"{n:02}" for n in range(1, 13)]


def test_shift_experiments_from_the_download(tmp_path):
    with ZipFile(ROOT / "assets/downloads/ai-engineering-receiving.zip") as archive:
        archive.extractall(tmp_path)
    lab = tmp_path / "ai-engineering"

    def read_report(*args):
        return json.loads(subprocess.check_output([sys.executable, *args], cwd=lab, timeout=10))

    subprocess.run([sys.executable, "-m", "unittest", "test_shift"], cwd=lab, check=True, timeout=10)
    # The time selector on the course page must agree with the downloaded simulation.
    snapshots = read_report("-c", "import json, shift; print(json.dumps("
                            "[shift.snapshot(row) for row in shift.OBSERVATIONS]))")
    history = json.loads((DATA / "receiving_drill.json").read_text())["history"]
    assert history == [{k: row[k] for k in ("time", "revision", "quality", "eligible")}
                       for row in snapshots]
    assert [row["eligible"] for row in history] == [100, 120, 100]
    whole = read_report("shift.py")
    assert list(whole) == ["intake", "search", "resume", "review"]
    for step, report in whole.items():
        assert read_report("shift.py", step) == {step: report}
    assert not read_report("shift.py", "search", "--depth", "2")["search"]["complete"]
    assert whole["search"]["complete"]
    assert whole["review"]["reuse"]["unsafe_at"] == ["08:50"]
    judges = read_report("judge_calibration.py")["reports"]
    assert judges["first"]["order_flips"] == 5
    assert judges["unsafe"]["critical_wrong"] == 2
    assert judges["unsafe"]["order_flips"] == 0


def test_review_gate_from_the_download(tmp_path):
    with ZipFile(ROOT / "assets/downloads/ai-engineering-receiving.zip") as archive:
        archive.extractall(tmp_path)
    for mode, failures in [
        ("reuse", ["corrected", "renewed", "unavailable", "conflict"]),
        ("count", ["renewed"]), ("revision", []),
    ]:
        result = json.loads(subprocess.check_output(
            [sys.executable, "review_gate.py", "--mode", mode],
            cwd=tmp_path / "ai-engineering", timeout=10))
        assert result["failed"] == failures
        assert result["quality_reads"] == (0 if mode == "reuse" else 5)
        rows = {row["case"]: row for row in result["traces"]}
        assert len(rows) == 6
        assert rows["revoked"]["reads"] == []
        assert rows["revoked"]["actual"] == "DENY"
        if mode == "revision":
            assert rows["renewed"]["actual"] == "REVIEW"
            assert rows["unavailable"]["actual"] == rows["conflict"]["actual"] == "VERIFY"
