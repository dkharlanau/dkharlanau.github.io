import json
from pathlib import Path
import shutil
import subprocess
from zipfile import ZipFile

import pytest

from scripts.pack_prototype_skill import FILES, ROOT, SKILL, package


def test_review_package_contains_only_reviewed_sources(tmp_path):
    package(tmp_path)
    path = tmp_path / "prototype-review.zip"
    contents = path.read_bytes()
    package(tmp_path)
    assert contents == path.read_bytes()
    with ZipFile(path) as archive:
        expected = {f"prototype-review/{name}": ROOT / SKILL / name for name in FILES}
        expected["prototype-review/LICENSE"] = ROOT / "LICENSE"
        assert sorted(archive.namelist()) == sorted(expected)
        for member, source in expected.items():
            assert archive.read(member) == source.read_bytes()
            assert archive.getinfo(member).external_attr >> 16 == 0o100644


@pytest.mark.skipif(not shutil.which("node"), reason="Offline runner needs Node.js")
def test_extracted_skill_works_outside_checkout(tmp_path):
    package(tmp_path)
    with ZipFile(tmp_path / "prototype-review.zip") as archive:
        archive.extractall(tmp_path)
    run = Path("prototype-review/scripts/run.mjs")
    result = subprocess.run(["node", run, "--case", "servo", "--json"], capture_output=True,
                            cwd=tmp_path, check=True, timeout=10)
    report = json.loads(result.stdout)
    assert report["specialist"]
    assert {row["id"] for row in report["checks"]} >= {"motion", "rail"}
    assert "-370 mA" in report["math"][0]
    assert "410 mA" in report["math"][1]

    trace = subprocess.run(["node", run, "--trace", "prototype-review/references/trace.json", "--json"],
                           capture_output=True, cwd=tmp_path, check=True, timeout=10)
    audit = json.loads(trace.stdout)
    assert audit["source"] == "example"
    assert audit["ambiguous"][0]["expected"] == [0, 1]
    assert "duplicate" in {row["id"] for row in audit["runs"][0]["issues"]}

    harness = subprocess.run(["node", run, "--harness", "prototype-review/references/harness.json", "--json"],
                             capture_output=True, cwd=tmp_path, check=True, timeout=10)
    cable = json.loads(harness.stdout)
    assert cable["stops"] == 2
    assert {row["id"] for row in cable["checks"] if row["level"] == "stop"} == {"pin-position", "pin-owner"}
