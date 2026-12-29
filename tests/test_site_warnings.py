"""The compact review must keep real defects and publication changes visible."""
from copy import deepcopy
import json

import pytest

from scripts import site_map, site_warnings
from scripts.lib.content_model import discover_pages
from scripts.lib.content_signals import RenderedPage


def sample(*fingerprints):
    return {
        "provenance": {"source_pages": 1, "built_html_sha256": "rendered", "config_sha256": "one"},
        "summary": {"changed_paths": [], "warnings": len(fingerprints), "hard_blockers": 0,
                    "new_regressions": sum(k != "old" for k in fingerprints)},
        "generated_at": "fixture",
        "pages": [{"source_path": "notes/a.md", "permalink": "/a/", "content_model": "reference",
                   "canonical_url": "https://example.org/a/", "verified": True, "status": "reviewed",
                   "indexable": True, "retrieval_eligible": True}],
        "findings": [dict(rule_id="SAMPLE", severity="warning", source_path="notes/a.md",
                          fingerprint=key) for key in fingerprints],
    }


def test_repeated_warnings_baseline_filter_and_hard_blockers():
    before, after = sample("old", "a", "a"), sample("old", "a", "b")
    after["findings"].append(dict(severity="error", fingerprint="old"))
    after["summary"]["hard_blockers"] = 1
    result = site_warnings.group(after, {"old"}, before, historical=True)
    assert result["historical"] == 1 and result["groups"][0]["count"] == 1
    assert result["outstanding"] == 2 and len(result["errors"]) == 1
    assert [r["fingerprint"] for r in result["comparison"]["resolved"]] == ["a"]
    assert [r["fingerprint"] for r in result["comparison"]["introduced"]] == ["b"]


def test_clear_gate_does_not_mean_preserved_routes_or_status():
    before = sample("a")
    after = sample()
    after["pages"][0].update(verified=False, content_model="landing_page")
    diff = site_warnings.group(after, set(), before)["comparison"]
    assert diff["changed_publication"] == {"notes/a.md": ["verified"]}
    assert diff["changed_models"] == {"notes/a.md": ["reference", "landing_page"]}
    after["pages"][0]["source_path"] = "other.md"
    assert site_warnings.group(after, set(), before)["comparison"]["removed_pages"] == ["notes/a.md"]


def test_reject_unrendered_partial_and_different_policy():
    before = sample("old")
    with pytest.raises(ValueError):
        site_warnings.group(before, set())
    for section, key, replacement in [("summary", "changed_paths", ["notes/a.md"]),
                                      ("provenance", "built_html_sha256", None),
                                      ("provenance", "config_sha256", "changed")]:
        after = deepcopy(before)
        after[section][key] = replacement
        with pytest.raises(ValueError):
            site_warnings.group(after, {"old"}, before)


def test_dataset_ownership_follows_manifest():
    root = site_map.ROOT
    for record in json.loads((root / "datasets/manifest.json").read_text())["entries"]:
        owners = site_map.dataset_owners(f"datasets/view/{record['dataset']}/{record['id']}.md")
        assert owners[-1] == "datasets/" + record["path"]
        assert all((root / owner).is_file() for owner in owners)
    assert site_map.dataset_owners("datasets/types/ams-byte/index.md")
    for path in ("datasets/index.md", "datasets/view/../secret.md", "datasets/README.md"):
        assert not site_map.dataset_owners(path)


def test_worked_examples_resolve_to_public_reviewed_material():
    root = site_map.ROOT
    pages, errors = discover_pages(root, site_map.quality.load_config()["excluded_paths"])
    assert not errors
    by_route = {p.permalink: p for p in pages if p.permalink}
    examples = [p for p in pages if "page.evidence_urls.first" in p.body]
    assert examples
    for page in examples:
        assert page.evidence_urls, page.relative_path
        url = page.evidence_urls[0]
        assert url != page.permalink and by_route[url].retrieval_eligible, page.relative_path
        if (root / "_site/index.html").exists():
            html = (root / "_site" / page.permalink.strip("/") / "index.html").read_text()
            assert (url, True) in RenderedPage(html).links, page.relative_path
            assert "page.evidence_urls.first" not in html


def test_map_handles_multiple_dataset_inputs(tmp_path, monkeypatch, capsys):
    route = "/datasets/view/ams/ams-050/"
    file = "datasets/view/ams/ams-050.md"
    page = {"source": file, "deps": site_map.dataset_owners(file), "layout": "default"}
    index = dict(templates={}, source_users={file: [route]}, rendered_users={}, components={},
                 pages={route: page}, incoming={}, built_html=0, parse_errors=[])
    monkeypatch.setattr(site_map, "load_map", lambda refresh: index)
    monkeypatch.setattr(site_map, "REPORTS", tmp_path)
    assert site_map.main([route]) == 0
    captured = capsys.readouterr().out
    assert "bin/generate_dataset_pages.py" in captured and "datasets/ams/ams-050.json" in captured
    assert "datasets/manifest.json" in captured
