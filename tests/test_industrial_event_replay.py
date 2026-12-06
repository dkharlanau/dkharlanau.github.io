"""Run the downloadable workshop tests in the site's normal regression suite."""

import subprocess
import sys
from pathlib import Path


def test_downloadable_replay_lab():
    lab = Path(__file__).resolve().parents[1] / "labs" / "industrial-ai" / "event-replay"
    subprocess.run(
        [sys.executable, "-B", "-m", "unittest", "-v", "test_replay_station", "test_durable_delivery"],
        cwd=lab,
        check=True,
    )
