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
    assert [x["url"].partition("#")[0] for x in groups["ai-engineering"]["items"]] == expected
    for key in ("ai-engineering", "architecture-bytes"):
        items = groups[key]["items"]
        assert [x["number"] for x in items] == list(range(1, len(items) + 1))


def test_curated_learning_outcomes_and_resource_index_match():
    import importlib.util
    spec = importlib.util.spec_from_file_location("podcast_resource_index", ROOT / "scripts/generate_podcast_resource_index.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    generated = json.loads((ROOT / "_data/podcast_resource_index.json").read_text())
    assert generated == module.build(ROOT)
    entries = [entry for group in data() for entry in group["items"]]
    assert len(generated["resources"]) == len(entries)
    for entry in entries:
        assert entry["teaches"].strip()
        assert entry["educational_level"] in {"Beginner", "Intermediate", "Advanced"}
        route = entry["url"].split("#", 1)[0]
        resource = generated["resources"][route]
        assert all(resource[key] == entry[key] for key in ("teaches", "educational_level", "url", "words", "minutes_low", "minutes_high"))
        assert not {"audio", "duration", "audio_url", "recorded", "personal_progress"} & resource.keys()
        if resource.get("image"):
            assert resource["image"] != "/assets/og/diagnostic-signal-default.jpg"
            assert (ROOT / resource["image"].lstrip("/")).is_file()
    assert len({i["teaches"] for i in entries}) == len(entries)


def test_historical_core_narrative_update_is_not_new_publication_date():
    entries = next(g["items"] for g in data() if g["id"] == "ai-engineering")
    for entry in entries:
        front, body = (ROOT / entry["source"]).read_text().split("\n---\n", 1)
        meta = yaml.safe_load(front.removeprefix("---\n"))
        assert str(meta["last_modified_at"]) >= "2026-12-24"
        assert 'datetime="2026-12-24"' in body and 'pull/740' in body


def test_editorial_signal_audit_locates_each_current_script_boundary():
    import importlib.util
    spec = importlib.util.spec_from_file_location("podcast_manuscript_audit", ROOT / "scripts/audit_podcast_manuscripts.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    results = module.audit(ROOT)
    entries = [entry for group in data() for entry in group["items"]]
    assert [row["url"] for row in results["items"]] == [entry["url"] for entry in entries]
    assert all(row["status"] == "editorial signals only" and row["candidate_words_approx"] > 500 for row in results["items"])
    # A mention does not stop the narrative; a practice heading does.
    body = "# Title\n\nImagine that after listening you explain the principle.\n\n**After listening: practise.** Do not include this."
    candidate = module.spoken_candidate(body, {"url": "/example/", "stop_before": "After listening"})
    assert "explain the principle" in candidate and "Do not include" not in candidate
    assert module.spoken_candidate("There is no stop heading", {"url": "/example/", "stop_before": "After listening"}) is None
