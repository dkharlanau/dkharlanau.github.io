"""Exercise publishing against disposable local remotes, including a real push race."""
import os
from pathlib import Path
import subprocess

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[1]
SYNC = ROOT / "scripts/publish_repository_state.sh"
PAGES = ROOT / ".github/workflows/publish-stable-pages.yml"


def git(repo, *args):
    return subprocess.check_output(["git", *args], text=True, cwd=repo).strip()


def setup_repo(repo):
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.name", "Publication fixture")
    git(repo, "config", "user.email", "test@example.invalid")


def commit(repo):
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "fixture")


@pytest.fixture
def runner(tmp_path):
    source = tmp_path / "source"
    setup_repo(source)
    (source / "scripts").mkdir()
    (source / "tests").mkdir()
    (source / "input").write_text("old")
    (source / "scripts/sync_repository_state.py").write_text(
        "from pathlib import Path\n"
        "Path('output').write_text(Path('input').read_text())\n"
    )
    (source / "tests/test_generation.py").write_text(
        "from pathlib import Path\n"
        "def test_output():\n"
        "    assert Path('output').read_text() == Path('input').read_text()\n"
        "    assert not Path('reject').exists()\n"
    )
    commit(source)
    remote = tmp_path / "main.git"
    git(tmp_path, "clone", "-q", "--bare", str(source), str(remote))
    workspace = tmp_path / "runner"
    git(tmp_path, "clone", "-q", str(remote), str(workspace))
    git(source, "remote", "add", "origin", str(remote))
    return source, workspace, remote


def publish(workspace):
    env = dict(os.environ, GITHUB_ACTIONS="true", GITHUB_REF="refs/heads/main",
               PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", GIT_ALLOW_PROTOCOL="file")
    return subprocess.run(["bash", str(SYNC)], cwd=workspace, env=env, text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)


def test_rebuild_on_branch_advance_and_idempotent_rerun(runner):
    source, workspace, remote = runner
    (source / "input").write_text("new")
    (source / "print.pdf").write_text("independent change")
    commit(source)
    git(source, "push", "-q", "origin", "main")
    released = git(source, "rev-parse", "HEAD")
    result = publish(workspace)
    assert result.returncode == 0, result.stdout
    assert "attempt 2" in result.stdout
    assert git(remote, "rev-parse", "main^") == released
    assert git(remote, "show", "main:output") == "new"
    assert git(remote, "show", "main:print.pdf") == "independent change"
    tip = git(remote, "rev-parse", "main")
    again = publish(workspace)
    assert again.returncode == 0, again.stdout
    assert git(remote, "rev-parse", "main") == tip


def test_failing_tests_on_newer_revision_prevent_publication(runner):
    source, workspace, remote = runner
    (source / "reject").touch()
    commit(source)
    git(source, "push", "-q", "origin", "main")
    result = publish(workspace)
    assert result.returncode != 0 and "attempt 2" in result.stdout, result.stdout
    assert git(remote, "rev-parse", "main") == git(source, "rev-parse", "HEAD")


def test_rejection_without_branch_advance_is_not_retried(runner):
    _, workspace, remote = runner
    hook = remote / "hooks/pre-receive"
    hook.write_text("#!/bin/sh\nexit 1\n")
    hook.chmod(0o755)
    result = publish(workspace)
    assert result.returncode != 0
    assert "without a fast-forward" in result.stdout, result.stdout
    assert "attempt 2" not in result.stdout


def test_print_dependency_gate(tmp_path):
    workflow = yaml.safe_load(PAGES.read_text())
    steps = workflow["jobs"]["build"]["steps"]
    script = next(step["run"] for step in steps if step.get("id") == "print")
    assert sum(s.get("if") == "steps.print.outputs.generate == 'true'" for s in steps) == 3
    source = tmp_path / "publication"
    setup_repo(source)
    log = tmp_path / "outputs"

    def decision(event="push"):
        subprocess.run(["bash", "-c", script], cwd=source, check=True,
                       env=dict(os.environ, GITHUB_OUTPUT=str(log), GITHUB_EVENT_NAME=event))
        return log.read_text().splitlines()[-1]

    page = source / "labs/assessment/leadership-toolkit/index.md"
    renderer = source / "scripts/generate_leadership_print_pdf.py"
    pdf = source / "assets/downloads/sap-lead-leadership-toolkit-print.pdf"
    for path in (page, renderer, pdf):
        path.parent.mkdir(parents=True)
    page.write_text("first")
    renderer.write_text("renderer")
    commit(source)
    assert decision() == "generate=true"
    pdf.write_bytes(b"%PDF-" + b"x" * 26000)
    commit(source)
    (source / "unrelated.md").touch()
    commit(source)
    assert decision() == "generate=false"
    assert decision("workflow_dispatch") == "generate=true"
    page.write_text("revision")
    commit(source)
    (source / "unrelated.md").write_text("another edit after a failed print job")
    commit(source)
    assert decision() == "generate=true"
    pdf.write_bytes(b"%PDF-" + b"y" * 26000)
    commit(source)
    assert decision() == "generate=false"
    renderer.write_text("new renderer")
    commit(source)
    assert decision() == "generate=true"


def test_ci_runs_complete_python_suite_after_site_artifacts():
    workflow = yaml.safe_load((ROOT / ".github/workflows/ci.yml").read_text())
    steps = workflow["jobs"]["validate"]["steps"]
    commands = [step.get("run", "") for step in steps]
    build = next(i for i, cmd in enumerate(commands) if "bundle exec jekyll build" in cmd)
    evidence = next(i for i, cmd in enumerate(commands) if "scripts/build_decision_evidence.py _site" in cmd)
    suites = [i for i, cmd in enumerate(commands) if "python3 -m pytest -ra tests" in cmd]
    assert len(suites) == 1
    assert build < evidence < suites[0]
    assert "test -s _site/index.html" in commands[suites[0]]
