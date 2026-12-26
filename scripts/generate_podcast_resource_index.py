#!/usr/bin/env python3
"""Compile the public recording-ready manifest into a route-keyed metadata lookup.

The list is a source of written resources, never a feed of audio episodes.
"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = "_data/podcast_resource_index.json"
GENERIC = "/assets/og/diagnostic-signal-default.jpg"
# Restrict the illustrative fallback to images actually displayed in the source.
IMAGE = re.compile(r"(?:<img\b[^>]*?\bsrc=[\"']|!\[[^\]]*\]\()(/assets/[^\s\"')<>]+\.(?:svg|webp|png|jpe?g))", re.I)


def load_yaml(root, name):
    return yaml.safe_load((root / name).read_text(encoding="utf-8"))


def build(root=ROOT):
    groups = json.loads((root / "_data/podcast_reading_list.json").read_text())["groups"]
    courses = load_yaml(root, "_data/study_courses.yml")
    ai = load_yaml(root, "_data/ai_course.yml")
    art = load_yaml(root, "_data/ai_course_illustrations.yml")
    by_route, course_routes = {}, {}
    for key, course in courses.items():
        slugs = [x["slug"] for x in ai["lessons"]] if course.get("lesson_source") == "ai_course" else course["lessons"]
        for route in [course["path"], *[course["path"] + x + "/" for x in slugs]]:
            if route in course_routes:
                raise ValueError(f"Duplicate course route: {route}")
            course_routes[route] = key
    for group in groups:
        for e in group["items"]:
            route = e["url"].split("#", 1)[0]
            if route in by_route:
                raise ValueError(f"Duplicate recording-ready route: {route}")
            source = root / e["source"]
            if not source.resolve().is_relative_to(root.resolve()) or not source.is_file():
                raise ValueError(f"Invalid source for {route}")
            front, body = source.read_text(encoding="utf-8").split("\n---\n", 1)
            meta = yaml.safe_load(front.removeprefix("---\n"))
            if route != meta["permalink"] or meta.get("status") != "reviewed" or meta.get("verified") is not True or "noindex" in str(meta.get("robots", "")):
                raise ValueError(f"Unreviewed or mismatched source: {route}")
            if not e.get("teaches") or not isinstance(e["teaches"], str) or not e["teaches"].strip():
                raise ValueError(f"Missing explicit learning outcome: {route}")
            if e.get("educational_level") not in {"Beginner", "Intermediate", "Advanced"}:
                raise ValueError(f"Missing technical level: {route}")
            if not (isinstance(e["words"], int) and e["words"] > 0 and 0 < e["minutes_low"] <= e["minutes_high"]):
                raise ValueError(f"Invalid spoken text estimate: {route}")
            # Media fields are disallowed until a separate published audio contract exists.
            if any(field in e for field in ("audio", "duration", "recorded", "personal_progress", "podcast_episode", "audio_url")):
                raise ValueError(f"Unpublished or private audio/progress in script manifest: {route}")
            image = meta.get("og_image")
            if not image or image == GENERIC:
                image = art.get(route.rstrip("/").split("/")[-1], {}).get("share") if group["id"] == "ai-engineering" else None
            if not image:
                image = next((p for p in IMAGE.findall(body) if (root / p.lstrip("/")).is_file()), None)
            if image and (not image.startswith("/assets/") or not (root / image.lstrip("/")).is_file()):
                raise ValueError(f"Missing representative image for {route}: {image}")
            item = {k: e[k] for k in ("url", "title", "teaches", "educational_level", "words", "minutes_low", "minutes_high", "stop_before")}
            item["group"] = group["id"]
            if image and image != GENERIC:
                item["image"] = image
            by_route[route] = item
    return {"schema": "written-podcast-resource-index/v1", "resources": by_route, "course_routes": course_routes}


def main():
    args = argparse.ArgumentParser(); args.add_argument("--check", action="store_true"); opts = args.parse_args()
    result = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    out = ROOT / OUTPUT
    if opts.check:
        if not out.exists() or out.read_text() != result:
            raise SystemExit("Podcast resource lookup is stale; regenerate it")
    else:
        out.write_text(result)
    print(f"Written podcast resource lookup: {len(json.loads(result)['resources'])} entries")


if __name__ == "__main__":
    main()
