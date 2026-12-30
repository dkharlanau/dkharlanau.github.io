"""Verify the identity classifier and demonstrate a real local Git combination."""
import itertools
import json
import re
import subprocess
from pathlib import Path

ARTICLE = Path(__file__).resolve().parents[1] / "labs/ai-ready/video-lessons/evidence-backed-ai-prs.md"


def load():
    section = ARTICLE.read_text().split("### Check the identity of the integration run", 1)[1]
    code = re.search(r"~~~python\n(.*?)\n~~~", section, re.S).group(1)
    ns = {}
    exec(compile(code, "integration_evidence.py", "exec"), ns)
    return ns


def test_published_fixture(capsys):
    load()
    assert "Eight integration-identity checks passed" in capsys.readouterr().out


def test_evidence_matrix():
    ns = load()
    target, run, assess = ns["Target"], ns["Run"], ns["assess"]
    expected = target("H", "B2", "M2")
    for scope, h, b, merge, actual, conclusion in itertools.product(
        ("head", "integration"), ("H", "H0"), ("B1", "B2"),
        ("M1", "M2"), ("M1", "M2", "H", None), ("success", "failure", "skipped"),
    ):
        obs = run(scope, target(h, b, merge), actual, conclusion)
        want = "not captured" if actual is None else (
            "not integration evidence" if scope != "integration" else
            "stale target" if (h, b, merge) != ("H", "B2", "M2") else
            "wrong checkout" if actual != "M2" else
            {"success": "integration run passed", "failure": "failed", "skipped": "not passed"}[conclusion]
        )
        assert assess(expected, obs) == want
    assert assess(expected, None) == "not captured"


def test_same_head_different_base_changes_real_merge_result(tmp_path):
    """No network, no external CI, no customer data; two non-conflicting changes."""
    def git(*args):
        return subprocess.check_output(
            ["git", "-c", "user.name=Course Test", "-c", "user.email=course@example.invalid",
             "-C", str(tmp_path), *args], text=True
        ).strip()

    def write(name, value):
        (tmp_path / name).write_text(json.dumps(value))

    def accepted(name):
        required = json.loads((tmp_path / "required.json").read_text())
        row = json.loads((tmp_path / name).read_text())
        return all(isinstance(row.get(key), str) and row[key].strip() for key in required)

    git("init", "-b", "main")
    write("required.json", ["customer"])
    write("baseline-row.json", {"customer": "0042"})
    git("add", ".")
    git("commit", "-m", "old import contract")
    b1 = git("rev-parse", "HEAD")
    git("switch", "-c", "feature")
    write("proposed-row.json", {"customer": "0042"})
    git("add", ".")
    git("commit", "-m", "proposed producer")
    head = git("rev-parse", "HEAD")
    git("switch", "-c", "old-integration", b1)
    git("merge", "--no-ff", "feature", "-m", "old combination")
    m1 = git("rev-parse", "HEAD")
    assert accepted("proposed-row.json")
    assert git("rev-list", "--parents", "-n", "1", m1).split()[1:] == [b1, head]

    git("switch", "main")
    write("required.json", ["customer", "salesArea"])
    write("baseline-row.json", {"customer": "0042", "salesArea": "EU"})
    git("add", ".")
    git("commit", "-m", "new import contract")
    b2 = git("rev-parse", "HEAD")
    assert accepted("baseline-row.json")
    git("switch", "-c", "new-integration")
    git("merge", "--no-ff", "feature", "-m", "new combination")
    m2 = git("rev-parse", "HEAD")
    assert m1 != m2 and b1 != b2 and git("rev-parse", "feature") == head
    assert git("rev-list", "--parents", "-n", "1", m2).split()[1:] == [b2, head]
    assert not accepted("proposed-row.json")
    assert accepted("baseline-row.json")
    ns = load()
    target, run, assess = ns["Target"], ns["Run"], ns["assess"]
    assert assess(target(head, b2, m2), run("integration", target(head, b1, m1), m1, "success")) == "stale target"
