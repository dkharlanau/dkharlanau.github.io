import json
from pathlib import Path

import pytest
import yaml

from scripts.build_search_metadata import ORIGIN, SCRIPT_RE, build, complete_page
from scripts.check_structured_data import validate_breadcrumb_links

ROOT = Path(__file__).resolve().parents[1]
URL = ORIGIN + "fixture/"


def render(node):
    return '<script type="application/ld+json">' + json.dumps(node) + '</script>'


def test_rendered_evidence_is_safe_repeatable_and_limited_to_json_ld():
    article = {"@type": ["Article", "TechArticle"], "@id": URL + "#article"}
    crumb = {"@type": "BreadcrumbList", "itemListElement": []}
    source = '''<body><nav aria-label="Breadcrumb">
    <a href="/learn/">Learn</a><a href="/course/">AI &amp; <em>ML</em></a></nav>
    <main><h1>Case &lt;/script&gt; 1</h1>
    <a href="https://help.sap.com/docs/ref">Reference &amp; notes</a>
    <a href="https://help.sap.com/docs/ref">Second link</a>
    <a href="https://help.sap.com.invalid/docs/a">Other host</a>
    <a href="https://help.sap.com/login">Login</a>
    <a rel="sponsored" href="https://help.sap.com/sponsored">Ad</a>
    <aside><a href="https://help.sap.com/docs/aside">Sidebar</a></aside>
    <div hidden><a href="https://help.sap.com/docs/hidden">Hidden</a></div>
    <img alt="Author" src="/assets/img/person.webp">
    <img alt="Flow" src="/assets/img/learning/flow.svg">
    </main>''' + render(article) + render(crumb) + '</body>'
    result = complete_page(source, URL)
    assert complete_page(result, URL) == result
    assert complete_page(source, ORIGIN) == source
    assert SCRIPT_RE.sub("", result) == SCRIPT_RE.sub("", source)
    assert result.count("</script>") == 2
    data, trail = map(json.loads, SCRIPT_RE.findall(result))
    assert data["citation"] == [{"@type": "WebPage", "url": "https://help.sap.com/docs/ref",
                                 "name": "Reference & notes"}]
    assert data["image"] == ORIGIN + "assets/img/learning/flow.svg"
    assert "datePublished" not in data
    assert [item["name"] for item in trail["itemListElement"]] == ["Learn", "AI & ML", "Case </script> 1"]
    assert trail["itemListElement"][-1]["item"] == URL


def test_keep_manual_article_fields_and_distinct_alternative_trails():
    article = {"@type": "Article", "@id": URL + "#article", "citation": [{"url": URL}], "image": URL + "manual.jpg"}
    first = {"@type": "BreadcrumbList", "@id": URL + "#breadcrumb", "itemListElement": [{"item": URL}]}
    second = {"@type": "BreadcrumbList", "itemListElement": [{"item": ORIGIN}, {"item": URL}]}
    source = '<main><a href="https://www.nist.gov/ai">AI</a></main>' + ''.join(map(render, [first, second, article]))
    assert complete_page(source, URL) == source
    errors = []
    page = {"breadcrumb": {"@id": URL + "#breadcrumb"}}
    validate_breadcrumb_links([page, first, second], URL, "test", errors)
    assert not errors
    validate_breadcrumb_links([page, second, second], URL, "test", errors)
    assert len(errors) == 2
    assert any("duplicate" in error for error in errors)
    assert any("unresolved" in error for error in errors)


@pytest.mark.parametrize("canonical,robots", [(URL, "noindex"), (ORIGIN, "index")])
def test_block_sitemap_conflicts_and_never_write_the_homepage(tmp_path, canonical, robots):
    home = f'<link rel="canonical" href="{ORIGIN}"><body>Home</body>'
    (tmp_path / "index.html").write_text(home)
    (tmp_path / "fixture").mkdir()
    (tmp_path / "fixture/index.html").write_text(
        f'<meta name="robots" content="{robots}"><link rel="canonical" href="{canonical}">')
    (tmp_path / "sitemap-pages.xml").write_text(
        f'<urlset><url><loc>{ORIGIN}</loc></url><url><loc>{URL}</loc></url></urlset>')
    with pytest.raises(ValueError, match="conflict"):
        build(tmp_path)
    assert (tmp_path / "index.html").read_text() == home


def test_topic_and_release_fallbacks_have_public_sources():
    data = ROOT / "_data"
    entities = yaml.safe_load((data / "knowledge_entities.yml").read_text())["entities"]
    topics = yaml.safe_load((data / "article_topics.yml").read_text())
    releases = yaml.safe_load((data / "article_releases.yml").read_text())
    for route, record in topics.items():
        assert record["primary"] in entities, route
        assert all(entity in entities for entity in record.get("mentions", [])), route
    for route, record in releases.items():
        assert record["deployment"] > 0, route
        assert record["published"], route
    for route in topics.keys() | releases.keys():
        path = ROOT / route.strip("/")
        candidates = [path.with_suffix(".md"), path / "index.md", path / "index.html", path.with_suffix(".html")]
        if route.startswith(("/atlas/glossary/", "/notes/")):
            candidates.append(ROOT / ("_" + path.parent.name) / (path.name + ".md"))
        assert any(p.is_file() for p in candidates), route


def test_rendered_glossary_search_uses_the_documented_revision():
    from datetime import datetime

    path = ROOT / "_site/search/index.html"
    if not (ROOT / "_site").is_dir():
        pytest.skip("Requires the production search page")
    assert path.is_file(), f"Production search page missing from built site: {path}"
    records = json.JSONDecoder().raw_decode(path.read_text().split("const SEARCH_INDEX = ")[1])[0]
    by_url = {entry["url"]: entry for entry in records}
    source = (ROOT / "_glossary/business-partner.md").read_text()
    meta = yaml.safe_load(source.split("---", 2)[1])
    record = by_url[meta["permalink"]]
    assert record["type"] == "glossary"
    assert datetime.fromisoformat(record["date"]) == datetime.fromisoformat(str(meta["last_modified_at"]))
