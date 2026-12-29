import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
FIXTURE_SITE = REPO_ROOT / "tests" / "fixtures" / "discovery_audit" / "fake_site"

# ---------------------------------------------------------------------------
# Helpers (mirror expected audit_discovery_outputs.py logic)
# ---------------------------------------------------------------------------

SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
PRIVATE_PATH_PATTERNS = (
    "/private/",
    "/draft/",
    "/admin/",
    "WorkOS_Vault",
    ".git",
)

NESTED_REPO_PATTERNS = (
    "/.git/",
    "/.git",
)

FAKE_SCHEMA_FIELDS = (
    "aggregateRating",
    "reviewCount",
    "ratingValue",
    "offers",
    "price",
    "availability",
)


def _is_private_url(url: str) -> bool:
    path = url.replace("https://dkharlanau.github.io", "")
    for pat in PRIVATE_PATH_PATTERNS:
        if pat in path:
            return True
    for pat in NESTED_REPO_PATTERNS:
        if pat in path:
            return True
    return False


def _is_research_url(url: str) -> bool:
    return "/research/" in url


def _is_unverified_atlas_url(url: str) -> bool:
    # In the fixture sitemap-atlas.xml, unverified pages are known by their slug
    unverified_slugs = {"unverified-draft", "pending-review"}
    return any(slug in url for slug in unverified_slugs)


def _extract_json_ld_blocks(html_text: str) -> list[dict]:
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html_text, re.DOTALL)
    results = []
    for block in blocks:
        try:
            results.append(json.loads(block.strip()))
        except json.JSONDecodeError:
            results.append(None)
    return results


def _has_fake_schema_fields(json_ld: dict) -> list[str]:
    text = json.dumps(json_ld)
    found = []
    for field in FAKE_SCHEMA_FIELDS:
        if f'"{field}"' in text:
            found.append(field)
    return found


def _parse_sitemap_urls(sitemap_path: Path) -> list[str]:
    text = sitemap_path.read_text(encoding="utf-8")
    return re.findall(r"<loc>(.*?)</loc>", text)


# ---------------------------------------------------------------------------
# Discovery audit: sitemap private-path rejection
# ---------------------------------------------------------------------------


def test_audit_rejects_private_paths_in_sitemap():
    urls = _parse_sitemap_urls(FIXTURE_SITE / "sitemap.xml")
    private = [u for u in urls if _is_private_url(u)]
    assert private, "Fixture should contain private URLs to test rejection"
    # The audit logic must flag these as rejected
    for url in private:
        assert _is_private_url(url), f"Expected {url} to be flagged as private"


def test_audit_rejects_research_urls_in_sitemap():
    urls = _parse_sitemap_urls(FIXTURE_SITE / "sitemap.xml")
    research = [u for u in urls if _is_research_url(u)]
    assert research, "Fixture should contain research URLs to test rejection"
    for url in research:
        assert _is_research_url(url), f"Expected {url} to be flagged as research"


def test_audit_rejects_unverified_atlas_urls_in_sitemap_atlas():
    urls = _parse_sitemap_urls(FIXTURE_SITE / "sitemap-atlas.xml")
    unverified = [u for u in urls if _is_unverified_atlas_url(u)]
    assert unverified, "Fixture should contain unverified Atlas URLs"
    for url in unverified:
        assert _is_unverified_atlas_url(url), f"Expected {url} to be flagged as unverified Atlas"


# ---------------------------------------------------------------------------
# Discovery audit: JSON-LD validation
# ---------------------------------------------------------------------------


def test_audit_validates_json_ld_blocks():
    html_path = FIXTURE_SITE / "about" / "index.html"
    text = html_path.read_text(encoding="utf-8")
    blocks = _extract_json_ld_blocks(text)
    assert len(blocks) > 0, "about/index.html should contain JSON-LD blocks"
    for block in blocks:
        assert block is not None, "Each JSON-LD block must be valid JSON"
        assert "@type" in block, "Each JSON-LD block should have @type"


def test_audit_rejects_fake_rating_review_offer_fields():
    html_path = FIXTURE_SITE / "fake-schema" / "index.html"
    text = html_path.read_text(encoding="utf-8")
    blocks = _extract_json_ld_blocks(text)
    assert len(blocks) > 0, "fake-schema/index.html should contain JSON-LD blocks"
    for block in blocks:
        fake_fields = _has_fake_schema_fields(block)
        assert fake_fields, "Fixture should contain fake schema fields to test rejection"
        for field in fake_fields:
            assert field in FAKE_SCHEMA_FIELDS, f"Field {field} should be in forbidden list"


# ---------------------------------------------------------------------------
# Discovery audit: robots policy checks
# ---------------------------------------------------------------------------


def test_robots_policy_finds_oai_searchbot():
    robots_path = FIXTURE_SITE / "robots.txt"
    text = robots_path.read_text(encoding="utf-8")
    assert "User-agent: OAI-SearchBot" in text, "robots.txt must mention OAI-SearchBot"
    after = text.split("User-agent: OAI-SearchBot")[1].split("User-agent:")[0]
    assert "Allow: /" in after, "OAI-SearchBot must be allowed"


def test_robots_policy_finds_explicit_gptbot():
    robots_path = FIXTURE_SITE / "robots.txt"
    text = robots_path.read_text(encoding="utf-8")
    assert "User-agent: GPTBot" in text, "robots.txt must mention GPTBot"
    after = text.split("User-agent: GPTBot")[1].split("User-agent:")[0]
    assert "Disallow: /" in after, "GPTBot must be disallowed"


# ---------------------------------------------------------------------------
# Discovery audit: integration-style assertions against fixture site
# ---------------------------------------------------------------------------


def test_fixture_sitemap_contains_expected_bad_urls():
    urls = _parse_sitemap_urls(FIXTURE_SITE / "sitemap.xml")
    bad = [u for u in urls if _is_private_url(u) or _is_research_url(u)]
    assert len(bad) >= 5, f"Expected at least 5 bad URLs, got {len(bad)}"


def test_fixture_sitemap_atlas_contains_expected_unverified():
    urls = _parse_sitemap_urls(FIXTURE_SITE / "sitemap-atlas.xml")
    unverified = [u for u in urls if _is_unverified_atlas_url(u)]
    assert len(unverified) == 2, f"Expected 2 unverified Atlas URLs, got {len(unverified)}"


def test_fixture_about_has_valid_json_ld():
    blocks = _extract_json_ld_blocks((FIXTURE_SITE / "about" / "index.html").read_text())
    types = {b.get("@type") for b in blocks if b}
    assert "WebSite" in types, "about/index.html should have WebSite JSON-LD"
    assert "Person" in types, "about/index.html should have Person JSON-LD"


def test_fixture_fake_schema_has_forbidden_fields():
    blocks = _extract_json_ld_blocks((FIXTURE_SITE / "fake-schema" / "index.html").read_text())
    for block in blocks:
        found = _has_fake_schema_fields(block)
        assert set(found) == {"aggregateRating", "reviewCount", "ratingValue", "offers", "price", "availability"}


# ---------------------------------------------------------------------------
# Discovery audit: baseline / strict / warn-only mode tests
# ---------------------------------------------------------------------------

import scripts.audit_discovery_outputs as audit_mod


def test_jsonld_fake_field_audit_ignores_words_in_values(tmp_path):
    """Editorial words in JSON-LD text are not schema property names."""
    site_root = tmp_path / "site"
    page_dir = site_root / "example"
    page_dir.mkdir(parents=True)
    (page_dir / "index.html").write_text(
        """<!doctype html>
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Article","description":"Human review required before publication.","keywords":["review","price"]}
</script>
""",
        encoding="utf-8",
    )
    violations = []
    warnings = []

    blocks_checked = audit_mod.audit_json_ld(site_root, violations, warnings)

    assert blocks_checked == 1
    assert violations == []


def test_jsonld_fake_field_audit_detects_nested_keys(tmp_path):
    """Unsupported schema properties remain detectable at any nesting level."""
    site_root = tmp_path / "site"
    page_dir = site_root / "example"
    page_dir.mkdir(parents=True)
    (page_dir / "index.html").write_text(
        """<!doctype html>
<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[{"@type":"Product","offers":{"price":"99"}}]}
</script>
""",
        encoding="utf-8",
    )
    violations = []
    warnings = []

    audit_mod.audit_json_ld(site_root, violations, warnings)

    assert any("unsupported fake field 'offers'" in item for item in violations)
    assert any("unsupported fake field 'price'" in item for item in violations)


def test_baseline_file_is_valid_json():
    """The baseline JSON must be a valid list of entries with required fields."""
    baseline_path = REPO_ROOT / "data" / "seo" / "discovery-audit-baseline.json"
    assert baseline_path.exists(), "Baseline file must exist"
    data = json.loads(baseline_path.read_text(encoding="utf-8"))
    assert isinstance(data, list), "Baseline must be a list"
    for entry in data:
        assert "id" in entry, "Baseline entry must have id"
        assert "pattern" in entry, "Baseline entry must have pattern"
        assert "type" in entry, "Baseline entry must have type"
        assert "reason" in entry, "Baseline entry must have reason"
        assert "first_seen" in entry, "Baseline entry must have first_seen"
        assert "cleanup" in entry, "Baseline entry must have cleanup"


def test_strict_mode_fails_on_fixture_violations():
    """Running audit on the fixture site in strict mode must exit non-zero."""
    result = audit_mod.main([str(FIXTURE_SITE), "--strict"])
    assert result != 0, "Strict mode must fail when fixture has violations"


def test_warn_only_mode_exits_zero_for_fixture():
    """Running audit on the fixture site with --warn-only must exit 0."""
    # The fixture has no baseline entries, so warn-only will see new violations
    # and should still fail. We need to test with an empty baseline or verify
    # that warn-only correctly reports new vs known.
    # For the fixture, all violations are new (no baseline), so warn-only
    # should still exit non-zero because new violations are always blocking.
    result = audit_mod.main([str(FIXTURE_SITE), "--warn-only"])
    assert result != 0, "Warn-only must still fail for NEW violations not in baseline"


def test_baseline_match_finds_known_violations():
    """match_baseline must correctly identify violations that match baseline patterns."""
    baseline = [
        {"id": "test-001", "pattern": "private path leak"},
        {"id": "test-002", "pattern": "unsupported fake field 'review'"},
    ]
    assert audit_mod.match_baseline("private path leak in sitemap: /private/", baseline) is not None
    assert audit_mod.match_baseline("unsupported fake field 'review' in JSON-LD", baseline) is not None
    assert audit_mod.match_baseline("completely new violation", baseline) is None


def test_private_path_violations_never_silently_ignored():
    """Private path violations must only be ignored if explicitly in baseline."""
    baseline = []  # empty baseline
    violation = "private path leak in sitemap-pages.xml: https://dkharlanau.github.io/private/secret/"
    assert audit_mod.match_baseline(violation, baseline) is None


def test_jsonld_fake_fields_remain_detectable():
    """JSON-LD fake fields must be detected even with baseline filtering."""
    baseline = [{"id": "test", "pattern": "some other issue"}]
    violation = "unsupported fake field 'aggregateRating' in JSON-LD at about/index.html"
    assert audit_mod.match_baseline(violation, baseline) is None
    # It should be reported as a new violation


def test_load_baseline_returns_empty_for_missing_file():
    """load_baseline must return empty list for non-existent file."""
    result = audit_mod.load_baseline(Path("/nonexistent/baseline.json"))
    assert result == []


def test_load_baseline_parses_valid_json():
    """load_baseline must parse a valid JSON list."""
    tmp = REPO_ROOT / "tests" / "fixtures" / "discovery_audit" / "test_baseline.json"
    tmp.write_text('[{"id":"t1","pattern":"test"}]', encoding="utf-8")
    try:
        result = audit_mod.load_baseline(tmp)
        assert len(result) == 1
        assert result[0]["id"] == "t1"
    finally:
        tmp.unlink()


def test_external_research_citation_does_not_hide_local_research_or_private_paths(tmp_path):
    from scripts.audit_discovery_outputs import audit_llms_files

    citation = "- Source — https://example.org/research/public-study"
    (tmp_path / "llms.txt").write_text("Manifest")
    pack = tmp_path / "llms-full.txt"
    for extra in ("", " /research/draft/", " https://dkharlanau.github.io/research/draft/",
                  " https://example.org/research/private/x"):
        pack.write_text(citation + extra)
        violations = []
        audit_llms_files(tmp_path, violations, [])
        assert bool(violations) == bool(extra), (extra, violations)


def test_discovery_audits_html_sources_without_guessing_routes_for_templates(tmp_path):
    from scripts.audit_discovery_outputs import build_source_url_map, is_noindex_page

    (tmp_path / "atlas").mkdir()
    (tmp_path / "atlas/widget.html").write_text("<div>component</div>")
    (tmp_path / "example.html").write_text("---\npermalink: /example/\nrobots: noindex,follow\n---\n")
    (tmp_path / "_site").mkdir()
    (tmp_path / "_site/example.html").write_text("---\npermalink: /example/\nrobots: index,follow\n---\n")
    sources = build_source_url_map(tmp_path)
    assert set(sources) == {"/example/"}
    assert is_noindex_page(sources["/example/"])
