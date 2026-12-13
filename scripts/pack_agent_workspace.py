"""Export a self-contained copy of the public skills and read-only MCP runtimes."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://dkharlanau.github.io/"
RAW = "https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/"
SERVERS = ("sap-diagnostics-mcp", "sap-assessment-mcp")
START = """# SAP workspace

Open [the local map](SKILL-MAP.md) and choose one workflow. The instructions
and references are local. Links to full articles still need internet access.
Use the path field in the JSON catalog for local files. URLs and source_page
identify the upstream references. Keep this directory structure intact.

Try this task with an agent that can read files in this directory.

> Follow the IDoc workflow in SKILL-MAP.md with a synthetic outbound IDoc.
> We see status 03 at the sender and no matching document at the receiver.
> Separate observed facts from hypotheses. List the missing evidence and
> who should supply it. Stop before any operational action.

## Optional tools

Use Node.js 20+ and an MCP client with stdio support. Add a server with the
command node and the absolute path of its src/server.js as the single argument.
The two entry points are mcp/sap-diagnostics-mcp/src/server.js and
mcp/sap-assessment-mcp/src/server.js. Leave data directory overrides unset.
Each server reads its bundled public data. No SAP connection is needed.

Call get_skill_workflow on the diagnostics server with {} to list workflows
or {"id":"idoc"} for the example. Use find_agent_skills with
{"query":"replication","limit":3} to search. A workflow can suggest tools
on the assessment server. It does not execute them for you.

Run these checks in the extracted folder.

```sh
npm --prefix mcp/sap-diagnostics-mcp test
npm --prefix mcp/sap-diagnostics-mcp run smoke
npm --prefix mcp/sap-assessment-mcp test
npm --prefix mcp/sap-assessment-mcp run smoke
```

Use public or synthetic inputs. Keep private data out of prompts.
See LICENSE, LICENSE-DATA and the server licenses. To refresh, regenerate
this workspace from the site repository following agent-skills/README.md.
"""


def pack(output):
    subprocess.run([sys.executable, "agent-skills/exporters/skill_map.py", "--check"],
                   check=True, cwd=ROOT)
    # A working folder may also contain exports, caches or private scratch files.
    tracked = set(subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT,
                                          text=True).split("\0"))
    files = {"LICENSE", "LICENSE-DATA", "agent-skills/workflows.yml", "atlas/manifest.json",
             "ai/atlas-compact-index.json", "ai/agent-tools.json", "ai/incident-lab.json",
             "ai/skill-map.json", "labs/assessment/data/case-schema.json",
             "labs/assessment/data/case-sets.json"}
    manifest = json.loads((ROOT / "labs/assessment/data/case-sets.json").read_bytes())
    for entry in manifest["sets"]:
        files.add(entry["url"].lstrip("/"))
    mapping = json.loads((ROOT / "ai/skill-map.json").read_bytes())
    files.update(record["path"] for record in mapping["skills"].values())
    files.update(f"agent-skills/profiles/{key}.yml" for key in mapping["profiles"])
    for path in tracked:
        if path.startswith("agent-skills/skills/") and path.endswith((".md", ".csv", ".yaml", ".yml")):
            files.add(path)
    md = (ROOT / ".well-known/agent-skills/skill-map.md").read_text()
    md = md.replace(RAW, "").replace(SITE + "ai/skill-map.json", "ai/skill-map.json")
    md = md.replace(SITE + "machine/#agent-setup", "START.md")
    for server in SERVERS:
        prefix = f"mcp/{server}/"
        md = md.replace(SITE + prefix, prefix + "README.md")
        files.update(prefix + name for name in ("LICENSE", "README.md", "SECURITY.md",
                                                "src/server.js", "package.json"))
        files.update(p for p in tracked if p.startswith(prefix + "test/") and p.endswith(".js"))
    for name in files:
        path = ROOT / name
        if name not in tracked or path.resolve() != path or not path.is_file():
            raise ValueError(f"Expected a tracked file in the checkout: {name}")
    with ZipFile(output, "x", compression=ZIP_DEFLATED) as archive:
        archive.writestr("START.md", START)
        archive.writestr("SKILL-MAP.md", md)
        for name in sorted(files):
            archive.write(ROOT / name, name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New ZIP path outside the site checkout")
    args = parser.parse_args()
    if args.output.resolve().is_relative_to(ROOT):
        parser.error("Choose an output path outside the site checkout")
    pack(args.output)
