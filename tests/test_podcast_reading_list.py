"""Contract for the curated, public recording queue."""
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def data():
    return json.loads((ROOT / "_data/podcast_reading_list.json").read_text())["groups"]


def test_podcast_queue_only_links_reviewed_public_sources():
    entries = [entry for group in data() for entry in group["items"]]
    assert len(entries) == len({entry["url"] for entry in entries})
    assert len(entries) == len({entry["source"] for entry in entries})
    for entry in entries:
        source = ROOT / entry["source"]
        front, body = source.read_text().split("\n---\n", 1)
        meta = yaml.safe_load(front.removeprefix("---\n"))
        route, _, anchor = entry["url"].partition("#")
        assert route == meta["permalink"], entry
        assert meta["status"] == "reviewed" and meta["verified"] is True, entry
        assert "noindex" not in meta.get("robots", ""), entry
        assert meta["title"] == entry["title"], entry
        assert not anchor or anchor in body, entry
        assert entry["stop_before"].casefold() in body.casefold(), entry
        assert entry["words"] >= 500
        assert 0 < entry["minutes_low"] <= entry["minutes_high"]
        assert "recorded" not in entry and "personal_progress" not in entry


def test_course_and_case_order_remains_accessible():
    groups = {group["id"]: group for group in data()}
    course = yaml.safe_load((ROOT / "_data/ai_course.yml").read_text())
    expected = [f"/labs/ai-ready/video-lessons/{x['slug']}/" for x in course["lessons"]]
    assert [x["url"] for x in groups["ai-engineering"]["items"]] == expected
    for key in ("ai-engineering", "architecture-bytes"):
        items = groups[key]["items"]
        assert [x["number"] for x in items] == list(range(1, len(items) + 1))
