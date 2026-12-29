from pathlib import Path

from scripts.audit_internal_links import normalize_local_path


def test_normalize_local_path_preserves_static_file_extensions(tmp_path: Path):
    site_dir = tmp_path / "_site"
    page_dir = site_dir / "ai"
    page_dir.mkdir(parents=True)
    target = site_dir / "ai" / "catalog.json"
    target.write_text("{}", encoding="utf-8")

    resolved = normalize_local_path("/ai/catalog.json?version=1", site_dir, page_dir)

    assert resolved == target


def test_normalize_local_path_resolves_relative_pretty_urls(tmp_path: Path):
    site_dir = tmp_path / "_site"
    page_dir = site_dir / "atlas" / "diagnostics"
    target = site_dir / "atlas" / "concepts" / "index.html"
    target.parent.mkdir(parents=True)
    target.write_text("<html></html>", encoding="utf-8")

    resolved = normalize_local_path("../concepts/", site_dir, page_dir)

    assert resolved == target


def test_document_sections_resolve_relative_routes_fragments_and_named_anchors():
    from scripts.check_links import LinkParser, missing_sections

    parser = LinkParser()
    parser.feed('<h2 id="entrée">Section</h2><a name="legacy"></a>')
    anchors = {"index.html": {"start"}, "a/b.html": parser.anchors, "a/index.html": {"list"}}
    links = [("a/b.html", url) for url in (
        "#entr%C3%A9e", "?q=test#legacy", "/#start", "../a/#list", "#top", "#:~:text=Section",
        "https://example.org/#other", "/file.pdf#page=2", "#absent", "/a/#removed",
    )]
    assert list(missing_sections(anchors, links)) == [("a/b.html", "#absent"), ("a/b.html", "/a/#removed")]


def test_only_known_reader_records_resolve_as_client_routes(tmp_path):
    from scripts.check_links import routed_sections

    (tmp_path / "ai").mkdir()
    (tmp_path / "ai/incident-lab.json").write_text('{"cases":[{"id":"case-one"}]}')
    (tmp_path / "ai/career-roadmap.json").write_text('{"tracks":{"track-one":{}}}')
    assert routed_sections(tmp_path, "agent-tools/incident-lab/index.html") == {"case-one"}
    assert routed_sections(tmp_path, "labs/interview-readiness/roadmap/index.html") == {"track-one"}
    assert not routed_sections(tmp_path, "unrelated/index.html")
