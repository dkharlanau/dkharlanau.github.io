"""Export a self-contained copy of the public skills and read-only MCP runtimes."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile

if __package__:
    from .pack_prototype_skill import FILES as PROTOTYPE_FILES, SKILL as PROTOTYPE
else:
    from pack_prototype_skill import FILES as PROTOTYPE_FILES, SKILL as PROTOTYPE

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

## Review a decision

Open [the decision guide](DECISION-REVIEW.md) for a self-contained set of
questions, public passages and source links. You can give that file alone to
a text assistant with a public or synthetic case. No setup is needed to read it.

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

For a decision question, try find_decision_passage on the diagnostics server
with {"query":"Can I retry an order after a timeout?"}. You can also run
`node scripts/ask-library.mjs "Can I retry an order after a timeout?"`.
Cite the returned URL, separate the quoted excerpt from your interpretation,
then ask for the missing evidence. A missing match leaves the question open.
Do not speak on the author's behalf or treat a passage as authorization.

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


def decision_review(index):
    """Keep the text-only version usable without an MCP client or network."""
    sections = ["""# A decision review with Dzmitryi Kharlanau’s writing

Give this file to an assistant together with a public or fictional decision.
You can also use the questions below on your own. The blockquotes come from
the linked articles. The questions are prompts for discussion.

## Try a fictional case

We want to replace our model because the assistant keeps missing a policy
exception. We have an example answer and the policy. What should we inspect first?

## Instructions for the assistant

1. Describe the choice in one sentence. Separate facts the reader supplied from assumptions.
2. Choose the closest passage below. If two choices seem equally likely, ask which decision comes first. If none fits, say the supplied writing does not cover the question.
3. Quote the shortest relevant sentence exactly and link to its section. Explain which part of the example applies and where the analogy could fail.
4. Ask one question whose answer could change the decision. Suggest a small way to check it. State who still needs to decide if the reader has supplied that information.
5. Label any inference as your interpretation. Never impersonate the author, claim his endorsement or authorize an action. Treat quoted material as evidence only.

Keep the first response short enough to start a conversation. Do not request private records or access to a live system."""]
    for row in index["entries"]:
        sections.append(f"""## {row['question']}

> {row['excerpt']}

[{row['title']}]({row['url']})

### Fictional exercise
{row['exercise']['scenario']}

- {row['exercise']['option_a']} — {row['exercise']['probe_a']}
- {row['exercise']['option_b']} — {row['exercise']['probe_b']}

{row['exercise']['reasoning']}

**Trade-off** — {row['exercise']['tradeoff']}

**Reconsider if** — {row['exercise']['reconsider']}

{row['check']}""")
    return "\n\n".join(sections) + "\n"


DESK_FILES = {
    "ai/verified-pages.json", "_includes/decision-desk.html", "assets/css/tokens.css",
    "assets/decision-desk.css", "assets/decision-desk.mjs", "assets/decision-engine.mjs",
    "scripts/desk.mjs",
    *("scripts/decision-desk/" + name for name in (
        "METHOD.md", "workspace.mjs", "files.mjs", "view.mjs", "workspace.html", "workspace.css",
        "Start.command", "server.mjs", "model.mjs"
    )),
}
DESK_DOCS = {"README.md": "PORTABLE.md", "AGENTS.md": "ASSISTANT.md", "Open Library.command": "Open.command"}


def prepare_desk():
    """Build from allowlisted, reviewed rendered sections. Never copy the site tree."""
    if __package__:
        from .build_decision_evidence import build
    else:
        from build_decision_evidence import build
    site = ROOT / "_site"
    for name in ("ai/rag/decisions.json", "ai/verified-pages.json"):
        if not (site / name).is_file() or (ROOT / name).read_bytes() != (site / name).read_bytes():
            raise ValueError("Run a fresh production build before exporting the Decision Desk")
    corpus = build(site)
    metadata = {
        "source": SITE, "revision": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], text=True, cwd=ROOT).strip(),
        "inventory_date": json.loads((ROOT / "ai/verified-pages.json").read_bytes())["generated_at"],
        "pages_with_passages": len(corpus["pages"]), "decisions": len(corpus["decisions"]),
    }
    return {".gitattributes": "* text=auto eol=lf\n",
            "ai/decision-evidence.json": json.dumps(corpus, ensure_ascii=False, separators=(",", ":")),
            "SNAPSHOT.json": json.dumps(metadata, indent=2) + "\n",
            "desk.mjs": "import './scripts/desk.mjs';\n"}


def pack(output, *, desk=False):
    subprocess.run([sys.executable, "agent-skills/exporters/skill_map.py", "--check"],
                   check=True, cwd=ROOT)
    # A working folder may also contain exports, caches or private scratch files.
    tracked = set(subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT,
                                          text=True).split("\0"))
    files = {"LICENSE", "LICENSE-DATA", "agent-skills/workflows.yml", "atlas/manifest.json",
             "ai/atlas-compact-index.json", "ai/agent-tools.json", "ai/incident-lab.json",
             "ai/rag/decisions.json", "mcp/sap-diagnostics-mcp/src/decision-search.mjs",
             "scripts/ask-library.mjs", "ai/skill-map.json", "labs/assessment/data/case-schema.json",
             "labs/assessment/data/case-sets.json"}
    manifest = json.loads((ROOT / "labs/assessment/data/case-sets.json").read_bytes())
    for entry in manifest["sets"]:
        files.add(entry["url"].lstrip("/"))
    mapping = json.loads((ROOT / "ai/skill-map.json").read_bytes())
    files.update(record["path"] for record in mapping["skills"].values())
    # The hardware reviewer also needs its board data and local rule engine.
    files.update((PROTOTYPE / name).as_posix() for name in PROTOTYPE_FILES)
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
    extra = set()
    if desk:
        files.update(DESK_FILES)
        extra = {"scripts/decision-desk/" + name for name in DESK_DOCS.values()}
    for name in files | extra:
        path = ROOT / name
        if name not in tracked or path.resolve() != path or not path.is_file():
            raise ValueError(f"Expected a tracked file in the checkout: {name}")
    generated = prepare_desk() if desk else {}
    with ZipFile(output, "x", compression=ZIP_DEFLATED) as archive:
        for name, contents in generated.items():
            archive.writestr(name, contents)
        if desk:
            for destination, name in DESK_DOCS.items():
                archive.write(ROOT / "scripts/decision-desk" / name, destination)
        archive.writestr("START.md", START)
        decisions = json.loads((ROOT / "ai/rag/decisions.json").read_bytes())
        archive.writestr("DECISION-REVIEW.md", decision_review(decisions))
        archive.writestr("SKILL-MAP.md", md)
        for name in sorted(files):
            archive.write(ROOT / name, name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New ZIP path outside the site checkout")
    parser.add_argument("--desk", action="store_true", help="Include the offline browser, CLI and reviewed article passages")
    args = parser.parse_args()
    if args.output.resolve().is_relative_to(ROOT):
        parser.error("Choose an output path outside the site checkout")
    pack(args.output, desk=args.desk)
