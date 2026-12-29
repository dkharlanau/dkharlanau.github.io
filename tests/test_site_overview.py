import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.site_overview import ORIGIN, overview, search_summary

ROOT = Path(__file__).resolve().parents[1]


def fixture(tmp_path):
    site = tmp_path / "site"
    for name in ["ai", "assets", "lab", "old"]:
        (site / name).mkdir(parents=True)
    (site / "index.html").write_text('<a href="/old/">Old</a>')
    (site / "old/index.html").write_text(
        '<meta name="robots" content="noindex"><a href="/lab/">Lab</a>')
    (site / "lab/index.html").write_text('<title>Unneeded title</title><a href="/lab/">Self</a>')
    for name, paths in [("pages", ["/", "/lab/"]), ("atlas", []), ("data", ["/a.json"])]:
        items = "".join(f"<url><loc>{ORIGIN}{path}</loc></url>" for path in paths)
        (site / f"sitemap-{name}.xml").write_text(f"<urlset>{items}</urlset>")
    verified = {"url": ORIGIN + "/lab/", "status": "reviewed", "verified": True}
    (site / "ai/verified-pages.json").write_text(json.dumps({"entries": [verified]}))
    (site / "ai/skill-map.json").write_text(json.dumps({
        "profiles": {"ops": ["a", "b"]}, "workflows": [{"skills": ["b"]}],
        "skills": {"a": {}, "b": {}, "c": {}},
    }))
    (site / "assets/decision-evidence.json").write_text(json.dumps({
        "pages": [{"url": verified["url"], "sections": ["Unneeded excerpt"]}], "decisions": [],
    }))
    subprocess.run([sys.executable, str(ROOT / "scripts/audit_internal_links.py"), "--site-dir", str(site),
                    "--output-dir", str(tmp_path)], check=True)
    return site, next(tmp_path.glob("internal-link-graph-*.csv"))


def test_aggregate_excludes_content_and_counts_distinct_sources(tmp_path):
    site, graph = fixture(tmp_path)
    data = overview(site, graph)
    assert data["totals"] == {"html": 3, "indexable": 2, "broken_links": 0, "reviewed_inventory": 1,
                              "with_passages": 1, "single_inbound": 1, "only_noindex_inbound": 1,
                              "no_inbound": 0}
    assert not any(data["exceptions"].values())
    assert data["agent_resources"]["standalone_skills"] == ["c"]
    assert data["agent_resources"]["skills_in_profiles"] == 2
    assert data["agent_resources"]["skills_in_workflows"] == 1
    assert data["sections"]["/lab/"]["indexable"] == 1
    assert data["data_urls"] == 1 and data["search_console"] is None
    assert "Unneeded" not in json.dumps(data)
    os.utime(graph, (1, 1))
    with pytest.raises(ValueError, match="Stale link graph"):
        overview(site, graph)


def test_detects_inventory_and_sitemap_drift_in_both_directions(tmp_path):
    site, graph = fixture(tmp_path)
    (site / "sitemap-pages.xml").write_text(
        f"<urlset><url><loc>{ORIGIN}/</loc></url>" + f"<url><loc>{ORIGIN}/old/</loc></url>" * 2 + "</urlset>")
    (site / "ai/verified-pages.json").write_text(json.dumps({"entries": [
        {"url": ORIGIN + "/lab/", "status": "draft", "verified": False},
        {"url": ORIGIN + "/old/", "status": "reviewed", "verified": True},
    ]}))
    (site / "ai/skill-map.json").write_text('{"profiles":{"ops":["missing"]},"workflows":[],"skills":{}}')
    assert set(overview(site, graph)["exceptions"].values()) == {1}


def test_google_snapshot_is_scoped_and_excludes_queries():
    report = {"site_url": ORIGIN + "/", "summary": {"inspected_pages": 0},
              "generated_at": "2026-01-02", "last_inspection_at": "2026-01-01",
              "search_analytics": {"windows": {"28d": {"clicks": 1, "queries": ["Unneeded query"]}}},
              "urls": [{"kind": "page", "url": ORIGIN + "/", "status": "unknown"},
                       {"kind": "page", "url": ORIGIN + "/old/", "status": "indexed"},
                       {"kind": "data", "url": ORIGIN + "/a.json", "status": "skipped"}]}
    data = search_summary(report, {ORIGIN + "/", ORIGIN + "/new/"})
    assert data["current_html_status"] == {"unknown": 1, "untracked": 1}
    assert data["outside_current_html"] == 1 and data["new_inspections_in_report"] == 0
    assert data["property_28d"] == {"clicks": 1}
    assert "Unneeded" not in json.dumps(data)
    with pytest.raises(ValueError, match="Duplicate"):
        search_summary({**report, "urls": report["urls"] * 2}, set())
    with pytest.raises(ValueError, match="property"):
        search_summary({**report, "site_url": "https://example.org/"}, set())
