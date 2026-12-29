#!/usr/bin/env python3
"""Rebuild and stage public agent artifacts for source-based Pages publishing.

Run from a clean, reviewed checkout. The archive records the source commit
used for the build. Commit the resulting files after reviewing their diff.
"""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "_site"


def run(*command: str, env=None) -> None:
    print("+", " ".join(command), flush=True)
    subprocess.run(command, cwd=ROOT, env=env, check=True)


def main() -> None:
    env = {**os.environ, "JEKYLL_ENV": "production"}
    run("bundle", "exec", "jekyll", "build", "--trace", env=env)
    run(sys.executable, "scripts/build_search_metadata.py", str(SITE))
    run(sys.executable, "scripts/build_decision_evidence.py", str(SITE))
    with tempfile.TemporaryDirectory(prefix="site-public-artifacts-") as tmp:
        staging = Path(tmp)
        desk = staging / "decision-library.zip"
        run(sys.executable, "scripts/pack_agent_workspace.py", "--desk", str(desk))
        run(sys.executable, "scripts/pack_prototype_skill.py", str(staging))
        sources = {
            SITE / "assets/decision-evidence.json": ROOT / "assets/decision-evidence.json",
            desk: ROOT / "assets/downloads/decision-library.zip",
            staging / "prototype-review.zip": ROOT / "assets/downloads/prototype-review.zip",
        }
        for source, target in sources.items():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            print("Updated", target.relative_to(ROOT), flush=True)


if __name__ == "__main__":
    main()
