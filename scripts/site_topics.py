#!/usr/bin/env python3
"""Suggest topic metadata from curated collection paths. Apply reviewed rows only."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

if __package__:
    from . import content_quality as quality
else:
    import content_quality as quality

OUTPUT = quality.REPORT_DIR / "local-review" / "topics.json"


def suggest(path):
    parts = Path(path).with_suffix("").parts
    if ".." in parts or not path.endswith(".md"):
        return []
    if parts[0] == "skill-hub":
        area = parts[1] if len(parts) == 3 else "skill-hub"
    elif parts[:2] == ("research", "skill-hub"):
        area = "skill-hub"
    elif parts[0] == "_glossary":
        area = "glossary"
    else:
        return []
    name = parts[-1].lower().replace("_", "-").removesuffix("-working-skill")
    labels = [area] if name in {"index", "readme", area} else [area, name]
    return labels if all(re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", x) for x in labels) else []


def plan(root):
    config = quality.load_config()
    pages, errors = quality.discover_pages(root, config["excluded_paths"])
    if errors:
        raise ValueError("Invalid source metadata. Run the publication audit first.")
    findings, _ = quality.check_source_pages(pages, [], config)
    missing = {f.path for f in findings if f.rule_id == "FM008_MISSING_TOPIC_TAGS"}
    rows = []
    for page in pages:
        path = page.relative_path
        if path not in missing or "topics" in page.frontmatter or "tags" in page.frontmatter:
            continue
        topics = suggest(path)
        if topics:
            rows.append(dict(path=path, title=page.title, topics=topics,
                             sha256=hashlib.sha256((root / path).read_bytes()).hexdigest()))
    return sorted(rows, key=lambda r: r["path"])


def apply(root, reviewed, candidates):
    # Only fresh, locally computed paths and values can enter a write.
    if not isinstance(reviewed, list) or not reviewed:
        raise ValueError("Select at least one row from a fresh plan.")
    pending = {}
    for row in reviewed:
        if row not in candidates:
            raise ValueError("Unrecognized or stale proposal. Regenerate and review the plan.")
        path = root / row["path"]
        if path.resolve() != path or path in pending:
            raise ValueError("Symlink or repeated path in plan.")
        data = path.read_bytes()
        if not data.startswith(b"---\n") or hashlib.sha256(data).hexdigest() != row["sha256"]:
            raise ValueError(f"Unexpected or changed source for {row['path']}")
        field = "topics: " + json.dumps(row["topics"]) + "\n"
        pending[path] = (data, data[:4] + field.encode() + data[4:])
    for path, (original, replacement) in pending.items():
        if path.read_bytes() != original:
            raise ValueError(f"Concurrent edit in {path.name}. Inspect git diff before retrying.")
        path.write_bytes(replacement)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", type=Path, help="Reviewed subset of the local JSON plan")
    args = parser.parse_args()
    try:
        root = quality.REPO_ROOT.resolve()
        rows = plan(root)
        if args.apply:
            reviewed = json.loads(args.apply.read_text())
            apply(root, reviewed, rows)
            print(f"Added topics to {len(reviewed)} sources. Review the diff and rebuild.")
        else:
            OUTPUT.parent.mkdir(parents=True, exist_ok=True)
            OUTPUT.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
            print(f"{len(rows)} topic proposals in {OUTPUT.relative_to(root)}. No source changes.")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
