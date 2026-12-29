import json
from pathlib import Path
from urllib.error import HTTPError

import pytest

from scripts import indexnow_submit


def _write_sitemap(site_dir: Path, urls: list[str]) -> None:
    site_dir.mkdir(parents=True, exist_ok=True)
    rows = "\n".join(f"  <url><loc>{url}</loc></url>" for url in urls)
    (site_dir / "sitemap-pages.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{rows}\n"
        "</urlset>\n",
        encoding="utf-8",
    )


def test_robots_change_expands_to_core_public_urls():
    urls, reason = indexnow_submit.public_url_for_path("robots.txt")

    assert reason is None
    assert f"{indexnow_submit.BASE_URL}/" in urls
    assert f"{indexnow_submit.BASE_URL}/about/" in urls
    assert f"{indexnow_submit.BASE_URL}/services/" in urls
    assert len(urls) > 1


def test_robots_change_survives_sitemap_filter(tmp_path: Path):
    site_dir = tmp_path / "_site"
    expected = [
        f"{indexnow_submit.BASE_URL}/",
        f"{indexnow_submit.BASE_URL}/about/",
        f"{indexnow_submit.BASE_URL}/services/",
    ]
    _write_sitemap(site_dir, expected)

    candidates, reason = indexnow_submit.public_url_for_path("robots.txt")
    selected, skipped = indexnow_submit.filter_urls_by_sitemap(candidates, site_dir)

    assert reason is None
    assert set(expected).issubset(selected)
    assert f"{indexnow_submit.BASE_URL}/robots.txt" in skipped


def test_release_waits_for_live_parity_and_keeps_failed_baseline(tmp_path, monkeypatch):
    release = indexnow_submit.indexnow_release
    page = release.SearchDocument(
        '<html><head><title>SAP ATP Is Not Inventory</title>'
        '<link rel="canonical" href="https://dkharlanau.github.io/atlas/concepts/sap-atp-is-not-inventory/">'
        '</head><body><main><h1>SAP ATP is not inventory</h1></main></body></html>'
    )
    url = page.canonicals[0]
    base = {"commit": "a" * 40, "pages": {}}
    candidate = {"commit": "b" * 40, "generator": release.GENERATOR, "digest": "c" * 64,
                 "pages": {url: {"signature": release.digest(page.parts), "lastmod": None}}}
    root = tmp_path / "release"
    root.mkdir()
    (root / "release.json").write_text(json.dumps({
        "state": "ready", "baseline": "accepted_manifest", "deployment": 1,
        "commit": candidate["commit"], "artifact": {},
    }))
    base["digest"] = "d" * 64
    monkeypatch.setattr(release, "load_manifest", lambda *args: base)
    monkeypatch.setattr(release, "build_manifest", lambda *args: candidate)
    monkeypatch.setattr(indexnow_submit, "load_key", lambda: "test-key")
    monkeypatch.setattr(indexnow_submit, "verify_active_pages", lambda *args: None)
    sent = []
    monkeypatch.setattr(indexnow_submit, "submit", lambda urls, key, dry_run: sent.extend(urls) or 200)
    report = tmp_path / "report.json"
    args = ["--pages-release", str(root), "--submit", "--report", str(report)]
    # The deployed response still exposes the old signature.
    def stale(*args):
        raise ValueError("Live canonical HTML differs from the release")

    monkeypatch.setattr(release, "verify_live", stale)
    assert indexnow_submit.main(args) == 1
    assert not sent
    assert not (root / "manifest.json").exists()
    assert json.loads(report.read_text())["status"] == "blocked"

    monkeypatch.setattr(release, "verify_live", lambda *args: True)
    assert indexnow_submit.main(args) == 0
    assert sent == [url]
    assert json.loads(report.read_text())["http_status"] == 200
    assert json.loads((root / "manifest.json").read_text()) == candidate

    monkeypatch.setattr(release, "load_manifest", lambda *args: candidate)
    assert indexnow_submit.main(args) == 0
    assert sent == [url]
    assert json.loads(report.read_text())["status"] == "no_changes"


def test_large_release_requires_verified_updates_and_a_single_receipt(monkeypatch, tmp_path):
    release = indexnow_submit.indexnow_release
    origin = indexnow_submit.BASE_URL
    urls = [f"{origin}/example/{i:03}/" for i in range(791)]
    old = {u: {"signature": "a" * 64, "lastmod": None} for u in urls[2:]}
    new = {u: {"signature": "b" * 64, "lastmod": None} for u in urls}
    base = {"commit": "a" * 40, "digest": "1" * 64, "pages": old}
    current = {"commit": "b" * 40, "digest": "2" * 64, "generator": release.GENERATOR, "pages": new}
    context = {"state": "ready", "deployment": 1, "commit": current["commit"],
               "baseline": "accepted_manifest", "artifact": {}}
    (tmp_path / "release.json").write_text(json.dumps(context))
    monkeypatch.setattr(release, "load_manifest", lambda *args: base)
    monkeypatch.setattr(release, "build_manifest", lambda *args: current)
    monkeypatch.setattr(indexnow_submit, "load_key", lambda: "test-key")
    checks, posts = [], []
    monkeypatch.setattr(release, "verify_live", lambda url, page: checks.append(url) or True)
    monkeypatch.setattr(indexnow_submit, "verify_active_pages", lambda *args: checks.append("active"))
    receipt = 503

    def post(batch, key, dry_run):
        assert not dry_run and checks[-1] == "active"
        assert sorted(checks[:-1]) == batch == urls
        posts.append(batch)
        if receipt == 503:
            raise HTTPError(indexnow_submit.INDEXNOW_ENDPOINT, receipt, "Unavailable", {}, None)
        return receipt

    monkeypatch.setattr(indexnow_submit, "submit", post)
    report = tmp_path / "report.json"
    manifest = tmp_path / "manifest.json"
    args = ["--pages-release", str(tmp_path), "--report", str(report), "--submit"]
    automatic = [*args, "--max-urls", "10000", "--max-inventory-changes", "100"]
    assert indexnow_submit.main(args) == 1  # Manual default still applies.
    assert indexnow_submit.main([*automatic, "--max-urls", "10001"]) == 1
    assert not posts and not checks and not manifest.exists()

    assert indexnow_submit.main(automatic) == 1
    assert not manifest.exists()
    assert json.loads(report.read_text())["submitted"] == []
    assert json.loads(report.read_text())["http_status"] == 503
    assert posts == [urls]
    checks.clear()
    receipt = 200
    assert indexnow_submit.main(automatic) == 0
    assert json.loads(report.read_text())["submitted"] == urls
    assert json.loads(manifest.read_text()) == current

    monkeypatch.setattr(release, "load_manifest", lambda *args: current)
    checks.clear()
    assert indexnow_submit.main(automatic) == 0
    assert json.loads(report.read_text())["status"] == "no_changes"
    assert posts == [urls, urls] and checks == ["active"]


def test_automatic_limits_protect_inventory_and_unconfirmed_baselines():
    changed = {"added": ["new"], "deleted": ["gone"], "changed": ["update"] * 300}
    check = indexnow_submit.check_release_limits
    check(changed, "accepted_manifest", 10000, 100)
    with pytest.raises(ValueError, match="inventory"):
        check(changed, "accepted_manifest", 10000, 1)
    with pytest.raises(ValueError, match="inventory"):
        check(changed, "pages_artifact", 10000, 100)
    with pytest.raises(ValueError, match="batch"):
        check(changed, "accepted_manifest", 301, 100)
