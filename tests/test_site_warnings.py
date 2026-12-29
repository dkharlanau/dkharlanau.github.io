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


def test_historical_resolutions_include_repeated_fingerprints():
    before, after = sample("old", "old", "current"), sample("old", "current")
    delta = site_warnings.group(after, {"old"}, before)["comparison"]
    assert len(delta["historical_resolved"]) == 1
    assert not delta["historical_returned"] and not delta["resolved"]
    assert len(site_warnings.group(before, {"old"}, after)["comparison"]["historical_returned"]) == 1


def test_strict_mode_rejects_even_baselined_debt(monkeypatch, tmp_path):
    (tmp_path / "config").mkdir()
    (tmp_path / "config/content-quality-baseline.json").write_text('{"items":["old"]}')
    monkeypatch.setattr(site_warnings, "ROOT", tmp_path)
    monkeypatch.setattr(site_warnings, "REPORT", tmp_path / "in.json")
    monkeypatch.setattr(site_warnings, "OUTPUT", tmp_path / "out.json")
    site_warnings.REPORT.write_text(json.dumps(sample("old")))
    assert site_warnings.main([]) == 0
    assert site_warnings.main(["--historical", "--strict"]) == 1
    site_warnings.REPORT.write_text(json.dumps(sample()))
    assert site_warnings.main(["--strict"]) == 0


def test_topic_plan_preserves_body_and_rejects_stale_or_unplanned_edits(tmp_path):
    from scripts import site_topics as topics
    root = tmp_path.resolve()
    (root / "skill-hub").mkdir()
    source = '---\ntitle: Test article\nrobots: noindex\n---\n# Body\n\nKeep this.\n'
    for name in ("first", "second"):
        (root / f"skill-hub/{name}.md").write_text(source)
    rows = topics.plan(root)
    assert [r["topics"] for r in rows] == [["skill-hub", "first"], ["skill-hub", "second"]]
    for forbidden in ("index.md", "legal/privacy.md", "services/work.md", "skill-hub/../../other.md"):
        assert not topics.suggest(forbidden)
    first, second = [root / r["path"] for r in rows]
    second.write_text(source + "concurrent edit")
    with pytest.raises(ValueError, match="changed"):
        topics.apply(root, rows, rows)
    assert first.read_text() == source
    with pytest.raises(ValueError, match="Unrecognized"):
        topics.apply(root, [dict(rows[0], path="../other.md")], rows)
    with pytest.raises(ValueError, match="repeated"):
        topics.apply(root, rows[:1] * 2, rows)
    topics.apply(root, rows[:1], rows)
    assert first.read_text() == source.replace("title:", 'topics: ["skill-hub", "first"]\ntitle:')
    pending = topics.plan(root)
    assert [row["path"] for row in pending] == ["skill-hub/second.md"]
    assert pending[0]["sha256"] != rows[1]["sha256"]


def test_dataset_map_covers_collection_directories_and_excludes_manual_hubs():
    assert "scripts/dataset_reading.json" in site_map.dataset_owners("datasets/DAMA/index.md")
    assert not site_map.dataset_owners("datasets/incident-lab/index.md")
    assert "content-tests" in site_map.checks(["scripts/site_topics.py"], [])


def test_preservation_checks_identity_and_actual_mappings():
    from scripts.site_preserve import compare
    first = dict(id="alpha", title="Text", skills=["SD"], suggested_skills=["X"])
    old = [first, dict(id="beta")]
    new = [dict(first, title="Shorter", suggested_skills=[]), dict(id="gamma")]
    delta = compare(old, new, ("id",), ("skills",))
    assert not delta["changed"] and delta["removed"] == [("beta",)] and delta["added"] == [("gamma",)]
    new[0]["skills"] = []
    assert compare(old, new, ("id",), ("skills",))["changed"] == [
        dict(key=("alpha",), fields=["skills"])]
    with pytest.raises(ValueError, match="Duplicate"):
        compare(old, [first, first], ("id",), ("skills",))


def test_preserve_shows_derived_priority_drift_without_treating_it_as_approval():
    from scripts.site_preserve import recommendations
    roadmap = {"skills": []}
    before = dict(source_file="topic.md", state="mapped", skills=[])
    pending = dict(before, suggested_skills=[{"skill_id": "unmapped"}])
    report = recommendations([before], [pending], roadmap, roadmap)
    assert report["changed_suggestions"] == ["topic.md"]
    assert report["workbook_priorities"] == {"topic.md": ["P3", "P2"]}
