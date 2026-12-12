"""Regression tests for the read-only knowledge impact projection."""
import json

import pytest

from scripts.knowledge_impact import KnowledgeGraph, main, route


def entry(key, related=(), eligible=True, source=None):
    return {"canonical_url": "https://dkharlanau.github.io" + key if key else "",
            "source_file": source or key.strip("/") + ".md",
            "related_urls": list(related),
            "status": "reviewed" if eligible else "needs_verification",
            "readiness": {"reviewed_retrieval_eligible": eligible}}


def inventory(*entries):
    return {"schema": "dkharlanau.markdown_clusters", "entries": list(entries)}


def fixture():
    return inventory(entry("/a/", ["/c/"]), entry("/b/", ["/a/#section"], False),
                     entry("/c/", ["https://dkharlanau.github.io/b/"]),
                     entry("/d/", ["/a/", "/missing/", "https://other.example/a/"]),
                     entry("/e/"), entry("", source="_drafts/example.md"))


def test_route_normalizes_only_same_site():
    assert route("https://dkharlanau.github.io/a/?x=1#title") == "/a"
    assert route("/") == "/"
    assert route("//other.example/a/") is None
    assert route("https://dkharlanau.github.io.other.example/a/") is None
    assert route("a.md") is None


def test_impact_is_inbound_bounded_cycle_safe_and_preserves_review():
    graph = KnowledgeGraph(fixture())
    one = graph.impact("a.md", depth=1)
    assert [row["route"] for row in one["candidates"]] == ["/b", "/d"]
    assert one["candidates"][0]["reviewed_retrieval_eligible"] is False
    two = graph.impact("/a/", depth=2)
    assert two["candidates"][-1]["link_chain"] == ["/c", "/b", "/a"]
    assert two["candidates"][-1]["distance"] == 2
    assert graph.impact("/a/", depth=5)["candidate_count"] == 3
    assert graph.impact("/a/", limit=1)["truncated"] is True


def test_check_is_advisory_and_distinguishes_missing_and_external():
    result = KnowledgeGraph(fixture()).check()
    assert result["advisory_only"] is True
    assert result["coverage"]["unique_routes"] == 5
    assert result["coverage"]["deferred_entries"] == 1
    assert result["coverage"]["resolved_edges"] == 4
    assert result["samples"]["unresolved"] == [("/d", "/missing")]
    assert result["coverage"]["unsupported_target_forms"] == 1
    assert result["samples"]["review_boundary"] == [("/c", "/b")]
    assert result["samples"]["isolated"] == ["/e"]


def test_duplicate_route_is_not_silently_resolved():
    graph = KnowledgeGraph(inventory(entry("/a/"), entry("/a", source="other.md"),
                                    entry("/b/", ["/a/"])))
    assert graph.check()["coverage"]["duplicate_routes"] == 1
    assert graph.check()["samples"]["unresolved"] == [("/b", "/a")]
    with pytest.raises(ValueError, match="Ambiguous"):
        graph.impact("/a/")


def test_malformed_field_and_bad_arguments():
    malformed = entry("/a/")
    malformed["related_urls"] = "not-a-list"
    graph = KnowledgeGraph(inventory(malformed))
    assert graph.check()["samples"]["malformed"] == ["/a"]
    with pytest.raises(ValueError):
        graph.impact("/a/", depth=0)
    with pytest.raises(ValueError):
        graph.impact("/unknown/")
    with pytest.raises(ValueError):
        KnowledgeGraph({"schema": "wrong", "entries": []})


def test_snapshot_cli_is_read_only_and_labels_freshness(tmp_path, capsys):
    path = tmp_path / "snapshot.json"
    original = json.dumps(fixture())
    path.write_text(original)
    assert main(["--snapshot", str(path), "impact", "/a/", "--limit", "1"]) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["provenance"]["mode"] == "snapshot"
    assert result["truncated"]
    assert path.read_text() == original


def test_live_projection_uses_existing_inventory():
    from scripts.generate_atlas_artifacts import generate_markdown_clusters

    graph = KnowledgeGraph(generate_markdown_clusters({}, check_mode=True))
    coverage = graph.check()["coverage"]
    assert coverage["unique_routes"] > 100
    assert coverage["resolved_edges"] > 0
