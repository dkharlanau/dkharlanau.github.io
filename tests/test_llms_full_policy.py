"""Verify llms-full.txt only contains verified, indexable Atlas pages.

This test provides defense-in-depth on top of scripts/check_indexing_policy.py
and scripts/generate_atlas_artifacts.py --check.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
FRONT_MATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
PAGE_RE = re.compile(r"^PAGE: (.+)$", re.MULTILINE)
URL_RE = re.compile(r"^URL: (.+)$", re.MULTILINE)


def _parse_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    match = FRONT_MATTER_RE.match(text)
    if not match:
        return {}
    try:
        return yaml.safe_load(match.group(1)) or {}
    except Exception:
        return {}


def _build_permalink_map() -> dict[str, Path]:
    mapping: dict[str, Path] = {}
    for md_path in REPO_ROOT.rglob("*.md"):
        rel = md_path.relative_to(REPO_ROOT).as_posix()
        if any(
            rel.startswith(x)
            for x in (
                "_site/",
                ".git/",
                "vendor/",
                "node_modules/",
            )
        ):
            continue
        fm = _parse_frontmatter(md_path)
        permalink = fm.get("permalink", "")
        if permalink:
            mapping[f"https://dkharlanau.github.io{permalink}"] = md_path
    return mapping


def test_llms_full_exists():
    path = REPO_ROOT / "llms-full.txt"
    assert path.exists(), "llms-full.txt should exist"
    assert path.stat().st_size > 0, "llms-full.txt should not be empty"


def test_atlas_text_preserves_reading_order_columns_and_code():
    from scripts.generate_atlas_artifacts import atlas_full_text

    body = """<nav class="breadcrumbs">Home</nav>
<h2>Checks</h2><p>Read <strong>both</strong> values.</p>
<table><tr><th>Value</th><th>Result</th></tr><tr><td>0</td>
<td>Review &amp; retry</td></tr></table>
<ol><li>First</li><li>Second</li></ol>
<pre><code>if 0 &lt;= count &lt; 2:
    print("&amp;lt;")</code></pre>
{% include atlas/status-badge.html %}{{ page.title }}"""
    assert atlas_full_text(body) == (
        'Checks\nRead both values.\nValue | Result\n0 | Review & retry\n'
        'First\nSecond\nif 0 <= count < 2:\n    print("&lt;")'
    )


def test_atlas_text_preserves_source_labels_without_rewriting_sentences():
    from scripts.generate_atlas_artifacts import atlas_full_text

    body = """<p>The <a href="https://example.org/doc?x=1&amp;y=2"><em>official</em> guide</a> explains it.</p>
<p><a href="https://example.org/doc?x=1&amp;y=2">Read again</a>.</p>
<script>ignored</script><style>ignored</style><template>ignored</template>
<a href="javascript:ignored">No script</a>
<a href="https://ignored@example.org/">No credentials</a>
<a href="https://example.org/{{ ignored }}">No dynamic targets</a>"""
    text = atlas_full_text(body)
    assert "The official guide explains it." in text
    assert text.count("https://") == 1
    assert "official guide — https://example.org/doc?x=1&y=2" in text
    assert "ignored" not in text


def test_llms_full_only_includes_verified_reviewed_pages():
    llms_path = REPO_ROOT / "llms-full.txt"
    text = llms_path.read_text(encoding="utf-8")

    titles = PAGE_RE.findall(text)
    urls = URL_RE.findall(text)
    assert len(titles) == len(urls), "Every PAGE must have a URL"

    permalink_map = _build_permalink_map()
    failures: list[str] = []

    for title, url in zip(titles, urls):
        source = permalink_map.get(url)
        if not source:
            failures.append(f"{title}: URL {url} has no matching source markdown")
            continue

        fm = _parse_frontmatter(source)
        verified = fm.get("verified", False)
        status = fm.get("status", "")
        robots = fm.get("robots", "")
        sitemap = fm.get("sitemap", True)

        if not verified:
            failures.append(f"{title}: source {source.relative_to(REPO_ROOT)} is not verified")
        if status != "reviewed":
            failures.append(f"{title}: source {source.relative_to(REPO_ROOT)} status is '{status}', expected 'reviewed'")
        if "noindex" in robots.lower():
            failures.append(f"{title}: source {source.relative_to(REPO_ROOT)} has robots:noindex")
        if sitemap is False:
            failures.append(f"{title}: source {source.relative_to(REPO_ROOT)} has sitemap:false")

    if failures:
        pytest.fail("llms-full.txt contains non-indexable/unverified pages:\n" + "\n".join(failures))


def test_llms_full_contains_no_private_path_patterns():
    llms_path = REPO_ROOT / "llms-full.txt"
    text = llms_path.read_text(encoding="utf-8")

    forbidden = ["/Users/", "source_files", "private-source", "kb-drafts", ".env"]
    found: list[str] = []
    for pattern in forbidden:
        if pattern.lower() in text.lower():
            found.append(pattern)

    assert not found, f"llms-full.txt contains private path patterns: {found}"


def test_llms_full_no_linkedin_export_references():
    llms_path = REPO_ROOT / "llms-full.txt"
    text = llms_path.read_text(encoding="utf-8")

    assert "Basic_LinkedInDataExport" not in text
    assert "Basic_LinkInDataExport" not in text


def test_llms_full_includes_all_verified_atlas_articles():
    """Every verified+reviewed Atlas article must appear in llms-full.txt."""
    llms_path = REPO_ROOT / "llms-full.txt"
    text = llms_path.read_text(encoding="utf-8")
    llms_urls = set(URL_RE.findall(text))

    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    import generate_atlas_artifacts as gen

    missing: list[str] = []
    for rel_path in gen.discover_atlas_articles():
        abs_path = REPO_ROOT / rel_path
        fm, _ = gen.parse_frontmatter(abs_path)
        if fm.get("verified") is True and fm.get("status") == "reviewed":
            url = f"https://dkharlanau.github.io{fm.get('permalink', '')}"
            if url and url not in llms_urls:
                missing.append(f"{rel_path}: {url}")

    assert not missing, "llms-full.txt missing verified Atlas articles:\n" + "\n".join(missing)
