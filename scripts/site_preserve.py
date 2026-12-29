#!/usr/bin/env python3
"""Detect unexpected inventory or evidence changes during an editorial batch."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

import yaml

if __package__:
    from .generate_sap_lead_assessment_workbook import topic_priority
else:
    from generate_sap_lead_assessment_workbook import topic_priority

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "reports/local-review/preservation.json"
PROJECTIONS = {
    "atlas/manifest.json": ("entries", ("url",), ("verified", "status", "last_reviewed", "related")),
    "ai/verified-pages.json": ("entries", ("url",), ("verified", "status", "last_reviewed", "expert_context")),
    "ai/rag/related.json": ("edges", ("source_url", "target_url"), ("valid", "source_status", "source_verified")),
    "ai/career-factory.json": ("lab_inventory", ("source_file",), ("route", "state", "career_impact", "skills", "reason")),
    "datasets/manifest.json": ("entries", ("dataset", "id"), ("path", "entity_type")),
}
EXACT = ("index.md", "about.md", "_data/podcast_reading_list.json", "_data/podcast_resource_index.json",
         "_data/expert_context.yml", "config/content-quality.yml", "config/content-quality-baseline.json")


def inventory(rows, keys, fields):
    records = {}
    for row in rows:
        key = tuple(row[k] for k in keys)
        if key in records:
            raise ValueError(f"Duplicate identity {key!r}")
        records[key] = {f: row[f] for f in fields if f in row}
    return records


def compare(previous, current, keys, fields):
    left, right = (inventory(rows, keys, fields) for rows in (previous, current))
    return dict(before=len(left), after=len(right), removed=sorted(left.keys() - right.keys()),
                added=sorted(right.keys() - left.keys()),
                changed=[dict(key=k, fields=sorted(f for f in fields if left[k].get(f) != right[k].get(f)
                                                  or (f in left[k]) != (f in right[k])))
                         for k in sorted(left.keys() & right.keys()) if left[k] != right[k]])


def recommendations(previous, current, old_roadmap, new_roadmap):
    """Show suggestions separately from the reviewed mappings used by the gate."""
    old, new = [{row["source_file"]: row for row in items} for items in (previous, current)]
    skills = [{s["id"]: s for s in roadmap["skills"]} for roadmap in (old_roadmap, new_roadmap)]
    changed, priorities = [], {}
    for key in sorted(old.keys() & new.keys()):
        if old[key].get("suggested_skills") != new[key].get("suggested_skills"):
            changed.append(key)
        before = topic_priority(old[key], skills[0])
        after = topic_priority(new[key], skills[1])
        if before != after:
            priorities[key] = [before, after]
    return dict(changed_suggestions=changed, workbook_priorities=priorities)


def review(base):
    ref = subprocess.check_output(["git", "rev-parse", "--verify", "--end-of-options", base + "^{commit}"],
                                  cwd=ROOT, text=True).strip()

    def original(name):
        return subprocess.check_output(["git", "show", f"{ref}:{name}"], cwd=ROOT)

    results, advisory = {}, {}
    for name, (field, keys, fields) in PROJECTIONS.items():
        left = json.loads(original(name))[field]
        right = json.loads((ROOT / name).read_bytes())[field]
        results[name] = compare(left, right, keys, fields)
        if field == "lab_inventory":
            roadmap = "_data/career/roadmap.yml"
            advisory = recommendations(left, right, yaml.safe_load(original(roadmap)),
                                       yaml.safe_load((ROOT / roadmap).read_bytes()))
    return dict(base=ref, projections=results, advisory=advisory,
                changed_files=[p for p in EXACT if original(p) != (ROOT / p).read_bytes()])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, help="Local commit to compare against the current working tree")
    args = parser.parse_args()
    try:
        result = review(args.base)
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps(result, indent=2) + "\n")
    except (OSError, ValueError, TypeError, KeyError, yaml.YAMLError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    failed = bool(result["changed_files"])
    for name, delta in result["projections"].items():
        changes = sum(len(delta[k]) for k in ("removed", "added", "changed"))
        print(f"{name} · {delta['before']} to {delta['after']} · {changes} differences")
        failed |= bool(changes)
    print(f"Review {len(result['advisory']['changed_suggestions'])} changed skill suggestions and "
          f"{len(result['advisory']['workbook_priorities'])} derived priority changes")
    print(f"{len(result['changed_files'])} protected file changes · {OUTPUT.relative_to(ROOT)}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
