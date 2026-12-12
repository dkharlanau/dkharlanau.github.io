"""An explicit bibliography must not acquire unrelated evidence or lose access limits."""
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urldefrag

import pytest
import yaml

from scripts import knowledge_publication_loop as publication


def source(ref, **extra):
    return {
        "id": ref, "title": f"Source {ref}", "url": f"https://example.test/{ref}",
        "publisher": "Example", "source_type": "official_help",
        "accessed_at": "2026-12-11", "status": "needs_review", **extra,
    }


def registry(tmp_path, monkeypatch, entries, name="fixture"):
    monkeypatch.setattr(publication, "SOURCES", tmp_path)
    (tmp_path / f"{name}.yml").write_text(
        yaml.safe_dump({"sources": entries}, sort_keys=False), encoding="utf-8"
    )
    return name


def test_explicit_selection_preserves_order_and_excludes_unrelated_urls(tmp_path, monkeypatch):
    registry(tmp_path, monkeypatch, [
        source("ONE", notes="Discussion at https://example.test/not-a-citation"),
        source("UNRELATED"), source("TWO"),
    ])
    selected = publication.source_links_for_binding("", {
        "registries": ["fixture"], "source_ids": ["TWO", "ONE"],
    })
    assert [entry["id"] for entry in selected] == ["TWO", "ONE"]
    assert [entry["url"] for entry in selected] == [
        "https://example.test/TWO", "https://example.test/ONE",
    ]


@pytest.mark.parametrize("references, message", [
    (["UNKNOWN"], "Unresolved source_ids.*UNKNOWN"),
    (["ONE", "ONE"], "Duplicate IDs"),
    ([], "non-empty list"),
    ("ONE", "non-empty list"),
    ([None], "non-empty list"),
])
def test_invalid_selection_cannot_fall_back_to_all_sources(tmp_path, monkeypatch, references, message):
    registry(tmp_path, monkeypatch, [source("ONE")])
    with pytest.raises(ValueError, match=message):
        publication.source_links_for_binding("", {"registries": ["fixture"], "source_ids": references})


def test_duplicate_registry_id_is_ambiguous_even_if_urls_agree(tmp_path, monkeypatch):
    registry(tmp_path, monkeypatch, [source("ONE")], "first")
    registry(tmp_path, monkeypatch, [source("ONE")], "second")
    with pytest.raises(ValueError, match="Duplicate source ID ONE in first and second"):
        publication.selected_source_links(["first", "second"], ["ONE"])


def test_explicit_source_requires_a_public_link(tmp_path, monkeypatch):
    registry(tmp_path, monkeypatch, [source("ONE", url=None)])
    with pytest.raises(ValueError, match="ONE has no HTTP"):
        publication.selected_source_links(["fixture"], ["ONE"])
    with pytest.raises(ValueError, match="Unknown source registry: missing"):
        publication.selected_source_links(["missing"], ["ONE"])


def test_explicit_sources_and_provenance_survive_existing_consumers(tmp_path, monkeypatch):
    entries = [source(f"REF-{i:02}") for i in range(15)]
    entries[0].update({
        "access_scope": "public_preview", "product_scope": "Example 2608",
        "notes": "Public preview only; protected resolution was not read.",
    })
    entries[1].update({"status": "source_verified", "verified_at": "2026-12-10"})
    entries[2]["accessed_at"] = None
    registry(tmp_path, monkeypatch, entries)
    selected = publication.selected_source_links(["fixture"], [entry["id"] for entry in entries])
    base = publication.load_base()
    record = {
        "route": "/labs/example/", "title": "Example", "description": "Example study",
        "primary_topic": "sap-s4hana", "tags": set(), "ai_sidecar": "/ai/pages/example.json",
    }
    # Frontmatter/JSON-LD use a compact projection; the sidecar carries the full record.
    frontmatter = yaml.safe_load(base.managed_block(record, [], selected, {}))
    assert frontmatter["source_links"] == [{"title": e["title"], "url": e["url"]} for e in entries]
    payload = json.loads(json.dumps(base.sidecar_payload(record, [], selected, None, {})))
    assert payload["sources"] == entries
    assert len(payload["sources"]) == 15
    assert payload["sources"][0]["status"] == "needs_review"
    assert "verified_at" not in payload["sources"][0]
    assert payload["sources"][2]["accessed_at"] is None


def test_yaml_date_scalars_are_serializable_without_changing_the_date(tmp_path, monkeypatch):
    registry(tmp_path, monkeypatch, [source("ONE", accessed_at=date(2026, 12, 11))])
    selected = publication.selected_source_links(["fixture"], ["ONE"])
    assert json.loads(json.dumps(selected))[0]["accessed_at"] == "2026-12-11"


def test_ordinary_binding_keeps_legacy_projection_and_limit(tmp_path, monkeypatch):
    entries = [source(f"REF-{i:02}", notes="Prior review; not a product validation.") for i in range(15)]
    registry(tmp_path, monkeypatch, entries)
    expected = [{"title": e["title"], "url": e["url"]} for e in entries[:12]]
    assert publication.source_links_for_binding("", {"registries": ["fixture"]}) == expected
    assert publication.source_links_for_binding("site.data.labs.enterprise_context.sources.fixture") == expected


def test_graph_selection_remains_separate(monkeypatch):
    expected = [{"title": "Graph source", "url": "https://example.test/graph"}]
    monkeypatch.setattr(publication, "graph_source_links", lambda name, registries: expected)
    assert publication.source_links_for_binding("", {"source_graph": "existing"}) == expected
    with pytest.raises(ValueError, match="cannot combine"):
        publication.source_links_for_binding("", {"source_graph": "existing", "source_ids": ["ONE"]})


def test_solution_bindings_resolve_only_sources_cited_on_their_page():
    root = Path(__file__).resolve().parents[1]
    bindings = publication.load_yaml(root / "_data/labs/source_bindings.yml")["routes"]
    selected_routes = {
        route: binding for route, binding in bindings.items()
        if route.startswith("/labs/solution-architecture-bytes/") and "source_ids" in binding
    }
    assert selected_routes, "Solution Architecture Bytes needs explicit provenance bindings"
    for route, binding in selected_routes.items():
        text = (root / route.strip("/") / "index.md").read_text(encoding="utf-8")
        body = text.split("---", 2)[2]
        selected = publication.source_links_for_binding(body, binding)
        assert [entry["id"] for entry in selected] == binding["source_ids"]
        cited_urls = {urldefrag(url)[0] for url in re.findall(publication.URL_RE, body)}
        for entry in selected:
            assert urldefrag(entry["url"])[0] in cited_urls, f"{route}: unrelated source {entry['id']}"
