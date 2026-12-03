"""Run the browser tool's independent behavior checks in the repository CI suite."""
from pathlib import Path
import shutil
import subprocess
import pytest

ROOT = Path(__file__).resolve().parents[1]

@pytest.mark.skipif(shutil.which("node") is None, reason="Node is required for browser-module checks")
def test_documentation_contract_workbench():
    result = subprocess.run(["node", "--test", "tests/documentation_contract_workbench.test.mjs"], cwd=ROOT, text=True, capture_output=True)
    assert result.returncode == 0, result.stdout + result.stderr
