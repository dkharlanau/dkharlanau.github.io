"""Regression tests for overlapping native and custom Pages deployments."""

import json
from pathlib import Path
import subprocess

import pytest
import yaml

from scripts import indexnow_pages, indexnow_submit


def stub_deployments(monkeypatch, histories):
    # Deployment creation order can differ from the order that builds finish.
    data = {"repos/owner/site/deployments?environment=github-pages&ref=main&per_page=12": [
        {"id": number, "sha": "release"} for number in histories
    ]}
    for number, states in histories.items():
        data[f"repos/owner/site/deployments/{number}/statuses"] = [
            {"state": state, "created_at": f"2026-01-01T12:00:{second:02d}Z"}
            for state, second in states
        ]
    monkeypatch.setattr(indexnow_pages, "api", data.__getitem__)


def test_active_release_can_be_created_before_an_inactive_one(monkeypatch, tmp_path):
    stub_deployments(monkeypatch, {
        4: [("inactive", 36), ("success", 30)],
        3: [("success", 35)],
        2: [("inactive", 31), ("success", 20)],
    })
    active, prior = indexnow_pages.deployed("owner/site")
    assert active[0]["id"] == 3
    assert prior[0]["id"] == 4
    assert prior[1]["state"] == "success"
    stale = indexnow_pages.prepare("owner/site", {"deployment": {"id": 4}}, tmp_path / "release")
    assert stale == {"state": "superseded", "deployment": 4}

    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/site")
    indexnow_submit.verify_active_pages({"deployment": 3}, {"commit": "release"})
    with pytest.raises(ValueError, match="production changed"):
        indexnow_submit.verify_active_pages({"deployment": 4}, {"commit": "release"})
    with pytest.raises(ValueError, match="production changed"):
        indexnow_submit.verify_active_pages({"deployment": 3}, {"commit": "other"})


def test_previous_release_follows_completion_time(monkeypatch):
    stub_deployments(monkeypatch, {
        5: [],
        4: [("in_progress", 38)],
        3: [("success", 35)],
        2: [("inactive", 21), ("success", 10)],
        1: [("inactive", 36), ("success", 20)],
    })
    assert [row[0]["id"] for row in indexnow_pages.deployed("owner/site")] == [3, 1]


def test_no_current_success_cannot_fall_back_to_inactive_history(monkeypatch):
    stub_deployments(monkeypatch, {
        2: [("failure", 36)],
        1: [("inactive", 35), ("success", 20)],
    })
    with pytest.raises(ValueError, match="No active successful"):
        indexnow_pages.deployed("owner/site")


def test_native_pages_does_not_submit_or_advance_baseline(monkeypatch, tmp_path):
    repo = "owner/site"
    active = ({"id": 18, "sha": "a" * 40}, {
        "log_url": f"https://github.com/{repo}/actions/runs/99/job/123",
    }, "success")
    monkeypatch.setattr(indexnow_pages, "deployed", lambda repo: [active])
    run = {"path": "dynamic/pages/pages-build-deployment", "head_branch": "main", "head_sha": "a" * 40}
    monkeypatch.setattr(indexnow_pages, "api", {f"repos/{repo}/actions/runs/99": run}.__getitem__)
    root = tmp_path / "release"
    context = indexnow_pages.prepare(repo, {"deployment": {"id": 18}}, root)
    assert context["state"] == "native_pages"
    (root / "release.json").write_text(json.dumps(context))
    report = tmp_path / "report.json"
    assert indexnow_submit.main(["--pages-release", str(root), "--report", str(report), "--submit"]) == 0
    assert json.loads(report.read_text())["status"] == "native_pages"
    assert not (root / "manifest.json").exists()
    run["head_sha"] = "b" * 40
    with pytest.raises(ValueError, match="does not match"):
        indexnow_pages.prepare(repo, {}, tmp_path / "mismatch")


def test_stable_pages_runs_on_every_main_push():
    root = Path(__file__).resolve().parents[1]
    workflow = yaml.safe_load((root / ".github/workflows/publish-stable-pages.yml").read_text())
    # PyYAML treats the unquoted workflow key 'on' as True.
    assert workflow[True]["push"] == {"branches": ["main"]}


def test_automatic_and_manual_limits_are_separate(tmp_path):
    root = Path(__file__).resolve().parents[1]
    workflow = yaml.safe_load((root / ".github/workflows/indexnow.yml").read_text())
    steps = workflow["jobs"]["indexnow"]["steps"]
    command = next(step["run"] for step in steps if step.get("id") == "release")
    # Intercept the Python command in the runner shell. Never contact the provider.
    script = 'python() { printf "%s\\n" "$@"; }\n' + command

    def limits(event, maximum=""):
        env = {"GITHUB_EVENT_NAME": event, "INPUT_MAX_URLS": maximum, "RUNNER_TEMP": str(tmp_path)}
        args = subprocess.check_output(["bash", "-e", "-c", script], env=env, text=True).splitlines()
        return args[args.index("--max-urls"):]

    assert limits("deployment_status") == ["--max-urls", "10000", "--max-inventory-changes", "100"]
    assert limits("workflow_dispatch") == ["--max-urls", "100"]
    assert limits("workflow_dispatch", "17") == ["--max-urls", "17"]


def test_stable_artifact_waits_for_the_matching_native_run(monkeypatch):
    sha = "a" * 40
    native = {"path": indexnow_pages.NATIVE_PAGES, "head_sha": sha, "status": "queued"}
    unrelated = [dict(native, head_sha="b" * 40), dict(native, path=".github/workflows/ci.yml")]
    results = iter([["queued"], ["in_progress"], ["completed"], []])
    pauses = []

    def runs(route):
        assert route.startswith("repos/owner/site/actions/runs?") and f"head_sha={sha}" in route
        return {"workflow_runs": unrelated + [dict(native, status=s) for s in next(results)]}

    monkeypatch.setattr(indexnow_pages, "api", runs)
    monkeypatch.setattr(indexnow_pages.time, "sleep", pauses.append)
    indexnow_pages.wait_for_native("owner/site", sha)
    assert len(pauses) == 2
    indexnow_pages.wait_for_native("owner/site", sha)  # No native build scheduled.
    assert len(pauses) == 2


def test_native_wait_precedes_the_stable_deployment():
    root = Path(__file__).resolve().parents[1]
    jobs = yaml.safe_load((root / ".github/workflows/publish-stable-pages.yml").read_text())["jobs"]
    assert jobs["deploy"]["needs"] == "build"
    assert jobs["build"]["permissions"]["actions"] == "read"
    wait = next(s for s in jobs["build"]["steps"] if "wait_for_native" in s.get("run", ""))
    assert wait["timeout-minutes"] > 0
    assert 'GITHUB_SHA' in wait["run"]
