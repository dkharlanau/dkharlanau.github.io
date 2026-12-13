"""Fail closed on unexpected hidden files before enabling the Pages upload option."""
import hashlib
import json
from pathlib import Path
import sys

ORIGIN = "https://dkharlanau.github.io/.well-known/agent-skills/"


def check(site):
    directory = site / ".well-known/agent-skills"
    index = json.loads((directory / "index.json").read_bytes())
    allowed = {"index.json"}
    for item in index["skills"]:
        name = item["url"].removeprefix(ORIGIN)
        if not name.endswith(".md") or name.startswith(".") or "/" in name or name in allowed:
            raise ValueError(f"Invalid discovery URL {item['url']}")
        if hashlib.sha256((directory / name).read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError(f"Invalid checksum for {name}")
        allowed.update([name, name[:-3] + "/index.html"])
    if "skill-map.md" not in allowed or not (site / "ai/skill-map.json").is_file():
        raise ValueError("Missing skill map")
    for path in site.rglob("*"):
        relative = path.relative_to(site)
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink {relative}")
        if any(part.startswith(".") for part in relative.parts) and path.is_file():
            if not path.is_relative_to(directory) or path.relative_to(directory).as_posix() not in allowed:
                raise ValueError(f"Unexpected hidden file {relative}")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
    print("Checked agent discovery files and hidden upload contents.")
