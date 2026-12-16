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
        flow = re.search(r'receiving-flow.html flow="([^"]+)"', text)[1]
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
