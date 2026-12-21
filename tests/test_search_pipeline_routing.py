"""Search routing must respect review gates and remain independent of legacy offers."""

import json
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://dkharlanau.github.io"


def page_metadata(url: str) -> dict:
    assert url.startswith(ORIGIN + "/"), url
    relative = url.removeprefix(ORIGIN).strip("/")
    candidates = (
        [ROOT / "index.md", ROOT / "index.html"]
        if not relative
        else [
            ROOT / relative / "index.md",
            ROOT / relative / "index.html",
            ROOT / f"{relative}.md",
            ROOT / f"{relative}.html",
        ]
    )
    source = next((path for path in candidates if path.is_file()), None)
    assert source is not None, f"No concrete page source found for {url}"
    content = source.read_text(encoding="utf-8")
    assert content.startswith("---\n"), source
    metadata = yaml.safe_load(content.split("---", 2)[1])
    if source.name not in {"index.md", "index.html"}:
        assert metadata.get("permalink") == f"/{relative}/", source
    return metadata


def test_personal_lab_search_entries_are_reviewed_and_indexable():
    focus = yaml.safe_load((ROOT / "_data/site_focus.yml").read_text(encoding="utf-8"))
    assert len(focus["directions"]) == 2
    for direction in focus["directions"]:
        search_owner = direction["search_owner"]
        assert search_owner in direction["indexable_entry_points"]
        for url in direction["indexable_entry_points"]:
            metadata = page_metadata(url)
            assert metadata.get("verified") is True, url
            assert metadata.get("status") == "reviewed", url
            assert "noindex" not in metadata.get("robots", "").lower(), url
            assert metadata.get("sitemap") is True, url


def test_noindex_personal_lab_hubs_are_not_search_targets():
    focus = yaml.safe_load((ROOT / "_data/site_focus.yml").read_text(encoding="utf-8"))
    directions = {d["id"]: d for d in focus["directions"]}
    knowledge = directions["knowledge-practice"]
    lab = directions["ai-engineering-lab"]
    assert knowledge["human_entry"] == ORIGIN + "/knowledge/"
    assert knowledge["human_entry_status"] == "review-gated"
    assert knowledge["search_state"] == "staged"
    assert ORIGIN + "/radar/" in lab["non_indexable_supporting_routes"]
    for url in (ORIGIN + "/knowledge/", ORIGIN + "/radar/"):
        assert "noindex" in page_metadata(url).get("robots", "").lower()
        assert all(url not in d["indexable_entry_points"] for d in directions.values())


def test_recovery_priorities_are_real_lab_pages_not_commercial_routes():
    cfg = json.loads((ROOT / "config/indexation-recovery.json").read_text(encoding="utf-8"))
    priority_paths = {item["path"] for item in cfg["priority_routes"]}
    for required in ("/", "/about/", "/lab/", "/labs/", "/labs/ai-ready/"):
        assert required in priority_paths
    assert not any(path.startswith("/services/") for path in priority_paths)
    assert "/knowledge/" not in priority_paths
    assert "/radar/" not in priority_paths
    assert not any(rule["prefix"].startswith("/services/") for rule in cfg["prefix_rules"])


def test_added_recovery_routes_are_reviewed_and_indexable():
    cfg = json.loads((ROOT / "config/indexation-recovery.json").read_text(encoding="utf-8"))
    for item in cfg["priority_routes"]:
        if not item["path"].startswith(("/lab/", "/labs/")):
            continue
        metadata = page_metadata(ORIGIN + item["path"])
        assert metadata.get("verified") is True, item["path"]
        assert metadata.get("status") == "reviewed", item["path"]
        assert "noindex" not in metadata.get("robots", "").lower(), item["path"]
        assert metadata.get("sitemap") is True, item["path"]


def test_ai_search_answer_route_agrees_with_the_current_focus_owner():
    focus = yaml.safe_load((ROOT / "_data/site_focus.yml").read_text(encoding="utf-8"))
    knowledge = next(d for d in focus["directions"] if d["id"] == "knowledge-practice")
    profile = json.loads((ROOT / "ai/ai-search-profile.json").read_text(encoding="utf-8"))
    assert profile["modules"]["answerPages"]["url"] == knowledge["search_owner"]


def test_post_deploy_search_audit_and_safe_indexnow_gate():
    google = (ROOT / ".github/workflows/google-search.yml").read_text(encoding="utf-8")
    indexnow = (ROOT / ".github/workflows/indexnow.yml").read_text(encoding="utf-8")
    workflow = yaml.load(google, Loader=yaml.BaseLoader)
    # Both GitHub-managed Pages and the stable publisher create production
    # deployment statuses; a workflow run display name is not a deploy receipt.
    assert "deployment_status" in workflow["on"]
    assert "workflow_run" not in workflow["on"]
    assert workflow["jobs"]["google-search"]["if"].split() == (
        "github.event_name != 'deployment_status' || "
        "( github.event.deployment_status.state == 'success' && "
        "github.event.deployment.environment == 'github-pages' && "
        "github.event.deployment.ref == 'main' )"
    ).split()
    assert workflow["concurrency"]["cancel-in-progress"] == "false"
    assert "post-deploy priority refresh" in google
    assert "GOOGLE_SEARCH_CONSOLE_SERVICE_ACCOUNT" in google

    # Both pipelines start from a successful production Pages deployment.
    assert "deployment_status:" in indexnow
    assert "github.event.deployment_status.state == 'success'" in indexnow
    assert "github.event.deployment.sha" in indexnow
    assert "indexnow-production-release" in indexnow
    assert "--require-key-file" in indexnow
