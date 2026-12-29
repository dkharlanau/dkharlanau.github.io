import json
from pathlib import Path

import pytest

from scripts import site_study as study, generate_atlas_artifacts as atlas

ROOT = Path(__file__).resolve().parents[1]
URL = study.desk.ORIGIN + "/labs/enterprise-context/atp/"
SOURCE = "https://example.org/check"
TEXT = "In this example the earlier requirement consumes most of the available stock."
EXAMPLE = dict(anchor="scope", name="Which supply counts?", description=TEXT)


def example_html():
    article = {"@type": "Article", "@id": URL + "#article", "url": URL}
    part = {"@type": "LearningResource", "@id": URL + "#scope", "url": URL + "#scope",
            "isPartOf": {"@id": article["@id"]}, "citation": SOURCE, **EXAMPLE}
    return (f'<link rel="canonical" href="{URL}"><meta name="description" content="Stock and demand">'
            f'<script type="application/ld+json">{json.dumps(article)}</script>'
            f'<script type="application/ld+json">{json.dumps(part)}</script>'
            f'<main><section id="case"><h2 id="scope">{EXAMPLE["name"]}</h2><p>{TEXT}</p>'
            f'<table></table><a href="{SOURCE}">Check</a></section></main>')


def test_study_example_requires_same_visible_passage_source_and_schema():
    def check(html, paragraphs=None):
        return study.inspect(html, URL, {"scope": [TEXT]} if paragraphs is None else paragraphs, EXAMPLE, SOURCE)
    html = example_html()
    assert check(html)[0]["desk_passage"]
    for old, new in [
        ("<p>", "<p hidden>"), ("<table>", '<table id="scope">'),
        (f'href="{SOURCE}"', 'href="/elsewhere/"'), ('"LearningResource"', '"WebPage"'),
        ('<main>', '<meta name="robots" content="noindex"><main>'),
        ('<main>', '<link rel="canonical" href="/other/"><main>'),
        (f'"description": "{TEXT}"', '"description": "Different"'),
    ]:
        with pytest.raises(ValueError):
            check(html.replace(old, new))
    with pytest.raises(ValueError):
        check(html, {"scope": ["Stale passage"]})


def test_skip_navigation_and_keep_nested_lists_in_their_section():
    html = example_html().replace("</main>", """
        <nav><h2 id="menu">Links</h2><ol></ol></nav>
        <section id="flow"><h2>Start here</h2><h3>Inputs</h3><ol></ol></section>
        <h2 id="trace">Evidence</h2><details><summary>Reveal</summary><table></table></details>
        </main>""")
    rows = study.inspect(html, URL, {})
    assert [(r["anchor"], r["suggestion"]) for r in rows] == [
        ("scope", "VERIFY"), ("flow", "VISUALIZE"), ("trace", "KEEP")]


def test_only_explicit_reviewed_html_can_join_the_inventory(tmp_path, monkeypatch):
    monkeypatch.setattr(atlas, "REPO_DIR", tmp_path)
    path = tmp_path / "labs/enterprise-context/atp/index.html"
    path.parent.mkdir(parents=True)
    meta = dict(permalink="/labs/enterprise-context/atp/", status="reviewed", verified=True, study_example=EXAMPLE)
    for change in ({}, {"study_example": None}, {"verified": False}, {"status": "draft"},
                   {"sitemap": False}, {"robots": "noindex,follow"}):
        path.write_text("---\n" + json.dumps({**meta, **change}) + "\n---\n")
        assert bool(list(atlas.study_pages())) == (not change)


def test_published_example_uses_only_the_reviewed_anchor():
    site = ROOT / "_site"
    if not (site / "index.html").is_file():
        pytest.skip("Requires a production build")
    body = (site / "labs/enterprise-context/atp/index.html").read_text()
    content = json.loads((site / "assets/decision-evidence.json").read_text())
    page, = [p for p in content["pages"] if p["url"] == URL]
    section, = page["sections"]
    source = ROOT / "labs/enterprise-context/atp/index.html"
    fm, _, _ = study.parse_frontmatter(source)
    example = fm["study_example"]
    records = study.site_review.coverage.register(example["registry"])
    ref, = [s for s in records if s["id"] == example["source"] and s["status"] == "source_verified"]
    rows = study.inspect(body, URL, {section["anchor"]: section["paragraphs"]}, example, ref["url"])
    block, = [r for r in rows if r["anchor"] == example["anchor"]]
    assert block["signals"] == ["details", "table"]
