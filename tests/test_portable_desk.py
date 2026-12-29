"""A real export must be runnable from an unrelated directory without the source checkout."""
import json
import shutil
import subprocess
from zipfile import ZipFile

import pytest
from scripts.pack_agent_workspace import ROOT, pack


@pytest.mark.skipif(not (ROOT / ".git").exists() or not shutil.which("node"), reason="Requires checkout and Node")
def test_portable_edition(tmp_path, monkeypatch):
    from scripts import pack_agent_workspace as exporter

    if not (ROOT / "_site/ai/verified-pages.json").is_file():
        # Pre-Jekyll CI still exercises the clean-copy path using the reviewed case catalogue.
        monkeypatch.setattr(exporter, "prepare_desk", lambda: {"desk.mjs": "import './scripts/desk.mjs';\n"})
    dest = tmp_path / "library copy"
    archive = tmp_path / "library.zip"
    pack(archive, desk=True)
    with ZipFile(archive) as exported:
        assert "AGENTS.md" in exported.namelist()
        assert "scripts/desk.mjs" in exported.namelist()
        assert not any(name.startswith(("_site/", ".git/", "reports/")) for name in exported.namelist())
        exported.extractall(dest)

    def run(*args, check=True):
        return subprocess.run(["node", str(dest / "desk.mjs"), *args], cwd=tmp_path,
                              capture_output=True, text=True, check=check, timeout=30)

    stats = json.loads(run("verify", "--json").stdout)
    assert "visual-study-authoring" in run("workflow", "article").stdout
    assert "## Decision rules" in run("skill", "visual-study-authoring").stdout
    assert (dest / "agent-skills/skills/visual-study-authoring/references/examples.md").is_file()
    if (dest / "SNAPSHOT.json").exists():
        assert stats["full"] and stats["passages"] > stats["decisions"]
        assert "## Quoted evidence" in run("brief", "IDoc status 03", "--workflow", "idoc").stdout
    assert "#a-timeout-after-an-order-request" in run("ask", "Can I retry an order after a timeout?").stdout
    assert "interface-ownership" in run("workflow", "idoc").stdout
    assert "Required inputs" in run("skill", "sap-idoc-diagnostics").stdout
    assert run("skill", "../../outside", check=False).returncode != 0
    (dest / "agent-skills/skills/sap-idoc-diagnostics/SKILL.md").write_text("modified")
    result = run("verify", check=False)
    assert result.returncode != 0 and "checksum mismatch" in result.stderr
