import json

import pytest

from scripts import knowledge_publication_loop as publication


def test_lesson_sources_follow_graph_order_and_require_known_ids(tmp_path, monkeypatch):
    sources = tmp_path / "sources"
    graphs = tmp_path / "graphs"
    sources.mkdir()
    graphs.mkdir()
    monkeypatch.setattr(publication, "SOURCES", sources)
    records = [
        {"id": code, "title": code.upper(), "url": f"https://example.org/{code}"}
        for code in ("unrelated", "first", "second")
    ]
    (sources / "lesson.json").write_text(json.dumps({"sources": records}))
    graph = graphs / "lesson.yml"
    graph.write_text("current_primary_source_refs: [second, first]\n")

    links = publication.graph_source_links("lesson", ["lesson"])
    assert [item["url"] for item in links] == ["https://example.org/second", "https://example.org/first"]

    graph.write_text("current_primary_source_refs: [missing]\n")
    with pytest.raises(ValueError, match="Unresolved sources for lesson"):
        publication.graph_source_links("lesson", ["lesson"])
