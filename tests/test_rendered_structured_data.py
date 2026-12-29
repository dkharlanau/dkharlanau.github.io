import html
import json
import re
import unicodedata
import xml.etree.ElementTree as ET
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

import pytest
import yaml


REPO_ROOT = Path(__file__).resolve().parents[1]
SITE_DIR = REPO_ROOT / "_site"

SCRIPT_LD_RE = re.compile(
    r'<script\s+type=["\']application/ld\+json["\']\s*>(.*?)</script>',
    re.IGNORECASE | re.DOTALL,
)
ROBOTS_RE = re.compile(
    r'<meta[^>]+name=["\']robots["\'][^>]+content=["\'](.*?)["\']',
    re.IGNORECASE | re.DOTALL,
)
CANONICAL_RE = re.compile(
    r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\'](.*?)["\']',
    re.IGNORECASE | re.DOTALL,
)
SUMMARY_QUESTION_RE = re.compile(
    r'<summary\b[^>]*>(?:(?!</summary>).)*?<h2\b[^>]*>(.*?)</h2>(?:(?!</summary>).)*?</summary>',
    re.IGNORECASE | re.DOTALL,
)
TAG_RE = re.compile(r"<[^>]+>")

ALLOWED_NOINDEX_TYPES = {"DefinedTerm", "DefinedTermSet"}


def _require_site() -> Path:
    if not SITE_DIR.exists():
        pytest.skip("_site not built; this suite is rerun after the Jekyll build in CI")
    return SITE_DIR


def _html_files():
    site = _require_site()
    return sorted(site.rglob("*.html"))


def _jsonld_blocks(content: str, rel_path: Path):
    result = []
    for index, block in enumerate(SCRIPT_LD_RE.findall(content), start=1):
        try:
            result.append(json.loads(block))
        except json.JSONDecodeError as exc:
            pytest.fail(f"{rel_path}: invalid JSON-LD block {index}: {exc}")
    return result


def _collect_types(value, output=None):
    if output is None:
        output = set()
    if isinstance(value, dict):
        item_type = value.get("@type")
        if isinstance(item_type, str):
            output.add(item_type)
        elif isinstance(item_type, list):
            output.update(item for item in item_type if isinstance(item, str))
        for child in value.values():
            _collect_types(child, output)
    elif isinstance(value, list):
        for child in value:
            _collect_types(child, output)
    return output


def _top_level_nodes(value):
    if isinstance(value, dict) and isinstance(value.get("@graph"), list):
        return [item for item in value["@graph"] if isinstance(item, dict)]
    if isinstance(value, dict):
        return [value]
    if isinstance(value, list):
        return [item for item in value if isinstance(item, dict)]
    return []


def _node_types(value):
    item_type = value.get("@type") if isinstance(value, dict) else None
    if isinstance(item_type, str):
        return {item_type}
    return {item for item in item_type if isinstance(item, str)} if isinstance(item_type, list) else set()


def _plain_text(value: str) -> str:
    return " ".join(html.unescape(TAG_RE.sub(" ", value)).split())


def test_integration_diagnostics_use_resolvable_topics_and_links():
    site = _require_site()
    home = "https://dkharlanau.github.io"
    hub = "/labs/enterprise-context/integration-operations/"
    topics = {
        "/atlas/diagnostics/sap-idoc-diagnostics/": "sap-idoc",
        "/atlas/diagnostics/sap-idoc-status-diagnostics/": "sap-idoc-status",
        "/atlas/diagnostics/sap-qrfc-trfc-diagnostics/": "sap-rfc-monitoring",
    }
    registry = (site / "entities/index.html").read_text(encoding="utf-8")
    entity_ids = {
        node["@id"]
        for block in _jsonld_blocks(registry, Path("entities/index.html"))
        for node in _top_level_nodes(block)
        if node.get("name") and node.get("description") and "@id" in node
    }
    for route in (hub, *topics):
        file = Path(route.strip("/")) / "index.html"
        content = (site / file).read_text(encoding="utf-8")
        nodes = [
            node for block in _jsonld_blocks(content, file)
            for node in _top_level_nodes(block)
        ]
        article = next(node for node in nodes if node.get("@id") == f"{home}{route}#article")
        page = next(node for node in nodes if node.get("@id") == f"{home}{route}#webpage")
        topic = topics.get(route, "sap-integration")
        assert article["about"]["@id"] == f"{home}/entities/#{topic}"
        assert {item["@id"] for item in [article["about"], *article.get("mentions", [])]} <= entity_ids
        assert f'id="{topic}"' in registry
        assert article["author"]["@id"] == f"{home}/#dkharlanau"
        for target in topics if route == hub else (hub,):
            assert f"{home}{target}" in page["relatedLink"]
            assert f'href="{target}"' in content

    sidecar = json.loads((site / "ai/pages/labs--enterprise-context--integration-operations.json").read_text(encoding="utf-8"))
    links = {link["url"]: link["type"] for link in sidecar["relationships"]}
    assert all(links.get(route) == "diagnose_with" for route in topics)
    assert len(links) == 6
    hub_file = Path(hub.strip("/")) / "index.html"
    hub_html = (site / hub_file).read_text(encoding="utf-8")
    hub_article = next(node for node in _jsonld_blocks(hub_html, hub_file) if "TechArticle" in _node_types(node))
    html_title = re.search(r"<title>(.*?)</title>", hub_html, re.DOTALL).group(1)
    assert hub_article["headline"] == sidecar["title"] == _plain_text(html_title)

    profile_path = Path("about/index.html")
    profile = (site / profile_path).read_text(encoding="utf-8")
    export = json.loads((site / "ai/entity-graph.jsonld").read_text(encoding="utf-8"))
    about_person = next(node for node in _jsonld_blocks(profile, profile_path) if node.get("@type") == "Person")
    export_person = next(node for node in export["@graph"] if node.get("@type") == "Person")
    authored_topics = {f"{home}/entities/#{key}" for key in ("sap-integration", "sap-idoc", "sap-rfc-monitoring")}
    for person in (about_person, export_person):
        assert person["@id"] == f"{home}/#dkharlanau"
        assert authored_topics <= {item["@id"] for item in person["knowsAbout"] if isinstance(item, dict)}


def test_public_author_metadata_and_evidence_agree_across_surfaces():
    site = _require_site()
    identity = yaml.safe_load((REPO_ROOT / "_data/identity.yml").read_text(encoding="utf-8"))
    registry = yaml.safe_load((REPO_ROOT / "_data/knowledge_entities.yml").read_text(encoding="utf-8"))["entities"]
    origin = "https://dkharlanau.github.io"
    graph = json.loads((site / "ai/entity-graph.jsonld").read_text(encoding="utf-8"))["@graph"]

    def nodes(route):
        path = Path(route.strip("/")) / "index.html"
        blocks = _jsonld_blocks((site / path).read_text(encoding="utf-8"), path)
        return [node for block in blocks for node in _top_level_nodes(block)]

    evidence = {}
    for key, route in identity["expertise_topics"].items():
        article_id = f"{origin}{route}#article"
        article = next(node for node in nodes(route) if node.get("@id") == article_id)
        assert article["author"]["@id"] == identity["entity_id"], route
        assert article["about"]["@id"] == origin + registry[key]["id"], route
        html = (site / route.strip("/") / "index.html").read_text(encoding="utf-8")
        robots = ROBOTS_RE.search(html)
        assert robots and "noindex" not in robots.group(1).lower(), route
        evidence[origin + registry[key]["id"]] = article_id

    about = nodes("/about/")
    profile = next(node for node in about if node.get("@type") == "ProfilePage")
    assert profile["mainEntity"]["@id"] == identity["entity_id"]
    for source in (about, nodes("/cv/"), graph):
        (person,) = [node for node in source if node.get("@type") == "Person"]
        assert (person["@id"], person["name"], person["url"]) == (
            identity["entity_id"], identity["name"], identity["canonical_url"]
        )
        assert person["jobTitle"] == identity["role"]["title"]
        assert person["description"] == identity["positioning"]
        assert "email" not in person
        assert {
            topic["@id"]: topic["subjectOf"]["@id"]
            for topic in person["knowsAbout"]
            if isinstance(topic, dict)
        } == evidence

    exported_site = next(node for node in graph if node.get("@type") == "WebSite")
    homepage_site = next(node for node in nodes("/") if node.get("@type") == "WebSite")
    for field in ("@id", "url", "name", "description", "publisher", "about", "hasPart"):
        assert exported_site[field] == homepage_site[field], field


def test_publication_list_matches_the_public_register():
    site = _require_site()
    path = Path("publications/index.html")
    nodes = _jsonld_blocks((site / path).read_text(encoding="utf-8"), path)
    page = next(node for node in nodes if node.get("@type") == "WebPage")
    publication_list = next(node for node in nodes if node.get("@type") == "ItemList")
    records = yaml.safe_load((REPO_ROOT / "_data/publications.yml").read_text(encoding="utf-8"))["items"]
    identity = yaml.safe_load((REPO_ROOT / "_data/identity.yml").read_text(encoding="utf-8"))

    assert publication_list["mainEntityOfPage"]["@id"] == page["@id"]
    assert publication_list["numberOfItems"] == len(records)
    for position, (entry, record) in enumerate(zip(publication_list["itemListElement"], records, strict=True), 1):
        work = entry["item"]
        assert entry["@type"] == "ListItem" and entry["position"] == position
        assert work["@type"] == "CreativeWork"
        assert work["name"] == record["name"]
        assert work["url"] == record["url"].split("?trackingId=", 1)[0]
        assert work["author"]["@id"] == identity["entity_id"]
        if record.get("published"):
            assert work["datePublished"] == str(record["published"])
        else:
            assert "datePublished" not in work


def test_profile_sitemap_date_includes_schema_updates():
    site = _require_site()
    path = Path("about/index.html")
    nodes = _jsonld_blocks((site / path).read_text(encoding="utf-8"), path)
    profile = next(node for node in nodes if node.get("@type") == "ProfilePage")
    metadata = yaml.safe_load((REPO_ROOT / "about.md").read_text(encoding="utf-8").split("---", 2)[1])
    modified = datetime.fromisoformat(profile["dateModified"]).date()
    sitemap = ET.parse(site / "sitemap-pages.xml")
    entries = sitemap.findall("{*}url")
    entry = next(item for item in entries if item.findtext("{*}loc") == profile["url"])
    sitemap_modified = datetime.fromisoformat(entry.findtext("{*}lastmod")).date()

    assert modified >= metadata["schema_updated_at"]
    assert sitemap_modified == modified


def test_intent_starting_points_use_real_rendered_resources():
    site = _require_site()
    data = yaml.safe_load((REPO_ROOT / "_data/discovery_map.yml").read_text(encoding="utf-8"))

    class StartingPoints(HTMLParser):
        def __init__(self):
            super().__init__()
            self.active = False
            self.links = []
            self.in_problems = False
            self.in_problem_item = False
            self.problems = []

        def handle_starttag(self, tag, attrs):
            attrs = dict(attrs)
            if tag == "nav" and attrs.get("aria-labelledby") == "intent-starting-points-title":
                self.active = True
            elif self.active and tag == "a":
                self.links.append(attrs.get("href"))
            elif tag == "ol" and "intent-brief__list" in attrs.get("class", "").split():
                self.in_problems = True
            elif self.in_problems and tag == "li":
                self.in_problem_item = True
                self.problems.append("")

        def handle_data(self, data):
            if self.in_problem_item:
                self.problems[-1] += data

        def handle_endtag(self, tag):
            if tag == "nav" and self.active:
                self.active = False
            elif tag == "li" and self.in_problem_item:
                self.in_problem_item = False
            elif tag == "ol" and self.in_problems:
                self.in_problems = False

    for intent in data["intents"]:
        route = intent["permalink"]
        page = site / route.strip("/") / "index.html"
        content = page.read_text(encoding="utf-8")
        parser = StartingPoints()
        parser.feed(content)
        expected = [intent["related"][kind][0]["url"] for kind in ("notes", "services", "datasets")
                    if intent.get("related", {}).get(kind)]
        assert parser.links == expected, route
        assert [" ".join(p.split()) for p in parser.problems] == intent["target_problems"], route
        assert "Search signals</h3>" not in content, route
        for href in expected:
            target = site / urlparse(href).path.strip("/") / "index.html"
            assert target.is_file(), f"{route}: missing destination {href}"
        blocks = _jsonld_blocks(content, Path(route))
        collection = next(b for b in blocks if b.get("@type") == "CollectionPage" and b.get("@id", "").endswith("#intent"))
        assert {urlparse(item["url"]).path for item in collection["mentions"]}.issuperset(expected), route


def test_personal_lab_home_schema_matches_the_visible_entry_page():
    home = _require_site() / "index.html"
    blocks = _jsonld_blocks(home.read_text(encoding="utf-8"), Path("index.html"))
    types = set()
    for block in blocks:
        _collect_types(block, types)
    assert {"WebPage", "WebSite"}.issubset(types)
    assert not types.intersection({"ProfessionalService", "Service", "Offer", "OfferCatalog", "FAQPage"}), (
        "The personal lab homepage must not offer commercial services or mark up an absent FAQ."
    )
    about = _require_site() / "about/index.html"
    about_blocks = _jsonld_blocks(about.read_text(encoding="utf-8"), Path("about/index.html"))
    assert any("Person" in _collect_types(block) for block in about_blocks)


def test_rendered_jsonld_is_valid_json():
    for html_path in _html_files():
        content = html_path.read_text(encoding="utf-8", errors="ignore")
        _jsonld_blocks(content, html_path.relative_to(SITE_DIR))


@pytest.mark.parametrize("source_path", [
    "atlas/ai-operations/ai-agent-for-sap-support.md",
    "atlas/concepts/sap-extension-retain-rebuild-retire-framework.md",
    "atlas/automation/operational-memory-for-sap-ams.md",
])
def test_priority_article_citations_match_visible_sources(source_path):
    site = _require_site()
    source = (REPO_ROOT / source_path).read_text(encoding="utf-8")
    frontmatter = yaml.safe_load(source.split("---", 2)[1])
    route = Path(frontmatter["permalink"].strip("/")) / "index.html"
    content = (site / route).read_text(encoding="utf-8")

    class Links(HTMLParser):
        def __init__(self):
            super().__init__()
            self.hrefs = set()

        def handle_starttag(self, tag, attrs):
            if tag == "a":
                self.hrefs.add(dict(attrs).get("href"))

    links = Links()
    links.feed(content)
    article = next(block for block in _jsonld_blocks(content, route) if "TechArticle" in _node_types(block))
    assert "Article" in _node_types(article)
    expected = {item["url"]: item.get("schema_type", "WebPage") for item in frontmatter["source_links"]}
    actual = {item["url"]: item["@type"] for item in article["citation"]}

    assert actual == expected
    assert expected.keys() <= links.hrefs


def test_priority_article_update_dates_are_visible_and_match_jsonld():
    site = _require_site()
    urls = json.loads((REPO_ROOT / "config/google-search-monitor-urls.json").read_text())["urls"]
    atlas_urls = [url for url in urls if "/atlas/" in url]
    assert atlas_urls
    for url in atlas_urls:
        route = Path(urlparse(url).path.strip("/")) / "index.html"
        content = (site / route).read_text(encoding="utf-8")
        article = next(block for block in _jsonld_blocks(content, route) if "TechArticle" in _node_types(block))
        header = re.search(r'<header class="note-header">(.*?)</header>', content, re.DOTALL)
        assert header, route
        updated = re.findall(r'<time\s+datetime="([^"]+)"[^>]*>Updated ([^<]+)</time>', header.group(1))
        modified = article.get("dateModified")
        if modified:
            assert len(updated) == 1, route
            assert updated[0][0] == modified, route
            assert updated[0][1] == datetime.fromisoformat(modified.replace("Z", "+00:00")).strftime("%d %b %Y"), route
        else:
            assert not updated, route
        source = (REPO_ROOT / (str(route.parent) + ".md")).read_text(encoding="utf-8")
        frontmatter = yaml.safe_load(source.split("---", 2)[1])
        reviewed = frontmatter.get("last_reviewed_at") or frontmatter.get("last_reviewed")
        provenance = re.search(r'<aside class="atlas-author atlas-trust article-provenance".*?</aside>', content, re.DOTALL)
        assert provenance, route
        review_time = re.search(r'<time datetime="([^"]+)">Reviewed ', provenance.group(0))
        assert review_time and review_time.group(1) == str(reviewed)[:10], route
        review_method = frontmatter.get("review_method")
        if review_method == "agent_source_review":
            assert "An AI agent checked this page against the linked sources." in provenance.group(0), route
        elif review_method == "agent_editorial_review":
            assert "An AI agent checked the diagnostic steps" in provenance.group(0), route
        else:
            assert "A recorded human review does not automatically cover later updates." in provenance.group(0), route
        assert "Public vendor sources are used to verify facts" not in content


def test_provenance_does_not_turn_modification_date_into_review_date():
    content = (_require_site() / "atlas/index.html").read_text(encoding="utf-8")
    provenance = re.search(r'<aside class="atlas-author atlas-trust article-provenance".*?</aside>', content, re.DOTALL)
    assert provenance
    assert "<time" not in provenance.group(0)
    assert "Claims and wording checked before publication." not in provenance.group(0)


def test_rendered_article_graph_distinguishes_the_page_from_its_work():
    article_types = set()
    for html_path in _html_files():
        route = html_path.relative_to(SITE_DIR)
        content = html_path.read_text(encoding="utf-8", errors="ignore")
        nodes = [node for block in _jsonld_blocks(content, route) for node in _top_level_nodes(block)]
        for article in (node for node in nodes if _node_types(node) & {"Article", "TechArticle"}):
            types = _node_types(article)
            article_types.update(types & {"Article", "TechArticle"})
            if "TechArticle" in types:
                assert "Article" in types, route
            canonical = html.unescape(CANONICAL_RE.search(content).group(1))
            page_id = canonical + "#webpage"
            assert article["@id"] == canonical + "#article", route
            assert article["mainEntityOfPage"]["@id"] == page_id, route
            pages = [node for node in nodes if node.get("@id") == page_id]
            assert len(pages) == 1, route
            webpage = pages[0]
            assert webpage["@type"] == "WebPage", route
            assert webpage["url"] == article["url"] == canonical, route
            assert webpage["mainEntity"]["@id"] == article["@id"], route
            assert webpage["inLanguage"] == article["inLanguage"], route
            assert webpage["name"] == article["headline"], route
            assert all(key not in article for key in ("breadcrumb", "relatedLink")), route
            assert all(isinstance(mention, dict) for mention in article.get("mentions", [])), route
            crumbs = [node for node in nodes if node.get("@id") == webpage["breadcrumb"]["@id"]]
            assert len(crumbs) == 1 and crumbs[0]["@type"] == "BreadcrumbList", route
            assert crumbs[0]["itemListElement"][-1]["item"] == canonical, route
    assert article_types == {"Article", "TechArticle"}


def test_reviewed_directories_match_visible_links_and_indexable_targets():
    class DirectoryLinks(HTMLParser):
        def __init__(self):
            super().__init__()
            self.active = False
            self.links = []

        def handle_starttag(self, tag, attrs):
            attrs = dict(attrs)
            if tag == "section" and attrs.get("aria-labelledby") == "reviewed-directory-title":
                self.active = True
            elif self.active and tag == "a":
                self.links.append(attrs["href"])

        def handle_endtag(self, tag):
            if tag == "section":
                self.active = False

    site = _require_site()
    for route in ("atlas/diagnostics", "atlas/concepts"):
        content = (site / route / "index.html").read_text()
        parser = DirectoryLinks()
        parser.feed(content)
        lists = [block for block in _jsonld_blocks(content, Path(route))
                 if block.get("@id", "").endswith("#reviewed-directory")]
        assert len(lists) == 1, route
        directory = lists[0]
        entries = directory["itemListElement"]
        assert directory["@type"] == "ItemList"
        assert directory["numberOfItems"] == len(parser.links) == len(entries) > 0
        assert len(set(parser.links)) == len(parser.links)
        assert [urlparse(entry["url"]).path for entry in entries] == parser.links
        assert [entry["position"] for entry in entries] == list(range(1, len(entries) + 1))
        for entry in entries:
            target = site / urlparse(entry["url"]).path.strip("/") / "index.html"
            rendered = target.read_text()
            robots = ROBOTS_RE.search(rendered)
            assert robots and "noindex" not in robots.group(1).lower()
            assert html.unescape(CANONICAL_RE.search(rendered).group(1)) == entry["url"]


def test_no_rich_jsonld_on_noindex_pages():
    failures = []
    for html_path in _html_files():
        content = html_path.read_text(encoding="utf-8", errors="ignore")
        robots_match = ROBOTS_RE.search(content)
        robots = robots_match.group(1).lower() if robots_match else ""
        if "noindex" not in robots:
            continue
        blocks = _jsonld_blocks(content, html_path.relative_to(SITE_DIR))
        for block in blocks:
            types = _collect_types(block)
            if not types.issubset(ALLOWED_NOINDEX_TYPES):
                failures.append(
                    f"{html_path.relative_to(SITE_DIR)}: noindex page emits {sorted(types)}"
                )
                break
    assert not failures, "Rich JSON-LD found on noindex pages:\n" + "\n".join(failures[:50])


def test_no_deprecated_searchaction_schema():
    failures = []
    for html_path in _html_files():
        content = html_path.read_text(encoding="utf-8", errors="ignore")
        for block in _jsonld_blocks(content, html_path.relative_to(SITE_DIR)):
            if "SearchAction" in _collect_types(block):
                failures.append(str(html_path.relative_to(SITE_DIR)))
    assert not failures, "Deprecated SearchAction schema remains on: " + ", ".join(failures)


def test_no_conflicting_typed_top_level_ids():
    failures = []
    for html_path in _html_files():
        content = html_path.read_text(encoding="utf-8", errors="ignore")
        typed_ids = {}
        for block in _jsonld_blocks(content, html_path.relative_to(SITE_DIR)):
            for node in _top_level_nodes(block):
                item_id = node.get("@id")
                item_type = node.get("@type")
                if not isinstance(item_id, str) or not item_type:
                    continue
                typed_ids.setdefault(item_id, []).append(item_type)
        for item_id, types in typed_ids.items():
            if len(types) > 1:
                failures.append(
                    f"{html_path.relative_to(SITE_DIR)}: {item_id} declared with typed nodes {types}"
                )
    assert not failures, "Conflicting typed JSON-LD @id declarations:\n" + "\n".join(failures[:50])


def test_breadcrumbs_are_contiguous_and_end_at_canonical():
    failures = []
    for html_path in _html_files():
        content = html_path.read_text(encoding="utf-8", errors="ignore")
        canonical_match = CANONICAL_RE.search(content)
        canonical = html.unescape(canonical_match.group(1)).strip() if canonical_match else ""
        for block in _jsonld_blocks(content, html_path.relative_to(SITE_DIR)):
            for node in _top_level_nodes(block):
                if node.get("@type") != "BreadcrumbList":
                    continue
                items = node.get("itemListElement") or []
                positions = [item.get("position") for item in items if isinstance(item, dict)]
                if positions != list(range(1, len(items) + 1)):
                    failures.append(
                        f"{html_path.relative_to(SITE_DIR)}: breadcrumb positions {positions}"
                    )
                    continue
                item_urls = [
                    item.get("item")
                    for item in items
                    if isinstance(item, dict) and isinstance(item.get("item"), str)
                ]
                normalized_urls = [item_url.rstrip("/") for item_url in item_urls]
                if len(normalized_urls) != len(set(normalized_urls)):
                    failures.append(
                        f"{html_path.relative_to(SITE_DIR)}: breadcrumb contains duplicate URLs {item_urls}"
                    )
                malformed_urls = [
                    item_url for item_url in item_urls if "//" in urlparse(item_url).path
                ]
                if malformed_urls:
                    failures.append(
                        f"{html_path.relative_to(SITE_DIR)}: breadcrumb contains double-slash paths {malformed_urls}"
                    )
                if canonical and items:
                    terminal = items[-1].get("item") if isinstance(items[-1], dict) else None
                    if terminal != canonical:
                        failures.append(
                            f"{html_path.relative_to(SITE_DIR)}: breadcrumb ends at {terminal!r}, canonical is {canonical!r}"
                        )
    assert not failures, "Invalid breadcrumb chains:\n" + "\n".join(failures[:50])


def test_reviewed_scenario_emits_techarticle_and_product_breadcrumb():
    scenario_path = (
        _require_site()
        / "scenarios"
        / "ai-pilots-for-sap-support-fail-before-value"
        / "index.html"
    )
    assert scenario_path.is_file(), f"Reviewed scenario missing from built site: {scenario_path}"

    content = scenario_path.read_text(encoding="utf-8", errors="ignore")
    blocks = _jsonld_blocks(content, scenario_path.relative_to(SITE_DIR))
    articles = [
        block
        for block in blocks
        if "TechArticle" in _node_types(block)
    ]
    breadcrumbs = [
        block for block in blocks if isinstance(block, dict) and block.get("@type") == "BreadcrumbList"
    ]

    assert len(articles) == 1
    assert articles[0]["articleSection"] == "Scenarios"
    assert len(breadcrumbs) == 1
    items = breadcrumbs[0]["itemListElement"]
    assert [item["name"] for item in items[:2]] == ["Home", "Scenarios"]
    assert [item["item"] for item in items] == [
        "https://dkharlanau.github.io/",
        "https://dkharlanau.github.io/scenarios/",
        articles[0]["url"],
    ]


def test_faq_page_schema_matches_visible_questions():
    _require_site()
    faq_path = SITE_DIR / "faq" / "index.html"
    assert faq_path.exists(), "Built /faq/ page missing"
    content = faq_path.read_text(encoding="utf-8", errors="ignore")
    blocks = _jsonld_blocks(content, faq_path.relative_to(SITE_DIR))
    faq_blocks = [block for block in blocks if isinstance(block, dict) and block.get("@type") == "FAQPage"]
    assert len(faq_blocks) == 1, f"Expected one FAQPage block, found {len(faq_blocks)}"

    visible_questions = [_plain_text(item) for item in SUMMARY_QUESTION_RE.findall(content)]
    schema_questions = [
        item.get("name")
        for item in faq_blocks[0].get("mainEntity", [])
        if isinstance(item, dict) and item.get("@type") == "Question"
    ]

    assert len(visible_questions) == 10, f"Expected 10 visible FAQ questions, found {len(visible_questions)}"
    assert schema_questions == visible_questions


def test_agent_reviewed_diagnostics_show_review_method_and_linked_evidence():
    site = _require_site()
    origin = "https://dkharlanau.github.io"
    sitemap = ET.parse(site / "sitemap-atlas.xml")
    locations = [loc.text for loc in sitemap.findall(".//{*}loc")]
    directory = (site / "atlas/diagnostics/index.html").read_text(encoding="utf-8")
    checked = []
    for source in sorted((REPO_ROOT / "atlas/diagnostics").glob("*.md")):
        metadata = yaml.safe_load(source.read_text(encoding="utf-8").split("---", 2)[1])
        if metadata.get("review_method") != "agent_editorial_review" or not metadata.get("verified"):
            continue
        route = metadata["permalink"]
        content = (site / route.strip("/") / "index.html").read_text(encoding="utf-8")
        assert metadata["status"] == "reviewed" and metadata["sitemap"] is True, route
        assert locations.count(origin + route) == 1, route
        assert f'href="{route}"' in directory, route
        assert "An AI agent checked" in content, route
        assert "A recorded human review" not in content, route
        assert "noindex" not in ROBOTS_RE.search(content).group(1).lower(), route
        assert CANONICAL_RE.search(content).group(1) == origin + route, route
        article = next(node for node in _jsonld_blocks(content, route) if "TechArticle" in _node_types(node))
        sources = {item["url"] for item in metadata["source_links"]}
        assert sources and sources == {item["url"] for item in article["citation"]}, route
        assert sources <= set(re.findall(r'<a\b[^>]*\bhref="([^"]+)"', html.unescape(content))), route
        checked.append(route)
    assert checked, "No verified agent-reviewed diagnostic was checked"


def test_agent_source_reviewed_concepts_disclose_review_and_sources():
    site = _require_site()
    base = 'https://dkharlanau.github.io'
    sitemap = ET.parse(site / 'sitemap-atlas.xml')
    locations = [item.text for item in sitemap.findall('.//{*}loc')]
    names = (
        'synchronous-vs-asynchronous-integration',
        'rest-vs-odata-vs-soap-vs-idoc-vs-events',
    )
    for name in names:
        source = REPO_ROOT / 'atlas/concepts' / f'{name}.md'
        metadata = yaml.safe_load(source.read_text(encoding='utf-8').split('---', 2)[1])
        route = metadata['permalink']
        content = (site / route.strip('/') / 'index.html').read_text(encoding='utf-8')
        assert metadata['review_method'] == 'agent_source_review'
        assert metadata['verified'] is True and locations.count(base + route) == 1
        assert 'An AI agent checked this page against the linked sources' in content
        assert 'A recorded human review' not in content
        assert 'noindex' not in ROBOTS_RE.search(content).group(1).lower()
        assert CANONICAL_RE.search(content).group(1) == base + route
        linked = set(re.findall(r'<a\b[^>]*\bhref="([^"]+)"', html.unescape(content)))
        assert {item['url'] for item in metadata['source_links']} <= linked


def test_toolkit_schema_uses_the_visible_tools_and_source_repositories():
    site = _require_site()
    route = Path("lab/index.html")
    content = (site / route).read_text(encoding="utf-8")
    manifest = json.loads((site / "lab/toolkit.json").read_text(encoding="utf-8"))
    collection = next(node for node in _jsonld_blocks(content, route)
                      if node.get("@type") == "CollectionPage")
    nodes = _jsonld_blocks(content, route)
    assert sum(node.get("@id") == collection["@id"] for node in nodes) == 1
    assert collection["subjectOf"]["contentUrl"] == manifest["hub_url"] + "toolkit.json"
    assert collection["about"]["@id"].endswith("/entities/#sap-s4hana")
    listing = collection["mainEntity"]
    entries = listing["itemListElement"]
    assert listing["@type"] == "ItemList"
    assert listing["@id"] == manifest["hub_url"] + "#tools"
    assert listing["numberOfItems"] == len(entries) == len(manifest["tools"]) > 0
    assert len({row["item"]["@id"] for row in entries}) == len(entries)
    for position, (row, tool) in enumerate(zip(entries, manifest["tools"]), 1):
        item = row["item"]
        assert row["position"] == position
        assert row["url"] == manifest["hub_url"] + "#" + tool["id"]
        assert f'id="{tool["id"]}"' in content
        assert f'href="{tool["source_url"]}"' in content
        assert item["@type"] == "SoftwareSourceCode"
        assert item["@id"] == tool["source_url"] + "#source"
        assert item["codeRepository"] == "https://github.com/" + tool["repo"]
        assert item["name"] == tool["name"]
        assert item["description"] == tool["purpose"]
        assert item["author"]["@id"] == "https://dkharlanau.github.io/#dkharlanau"


def test_migration_guides_link_visible_sources_and_each_other():
    site = _require_site()
    root = "https://dkharlanau.github.io/skill-hub/problem-solving-operations/"
    slugs = ("data-reconciliation", "delta-cutoff-control", "cutover-hypercare-control")
    urls = {root + slug + "-working-skill/" for slug in slugs}
    for url in urls:
        route = Path(urlparse(url).path.strip("/")) / "index.html"
        content = (site / route).read_text(encoding="utf-8")
        blocks = _jsonld_blocks(content, route)
        article = next(n for n in blocks if n.get("@id") == url + "#article")
        page = next(n for n in blocks if n.get("@id") == url + "#webpage")
        assert "TechArticle" in _node_types(article)
        assert article["author"]["@id"] == "https://dkharlanau.github.io/#dkharlanau"
        assert page["lastReviewed"]
        assert set(page["relatedLink"]) == urls - {url}
        assert article["citation"]
        for citation in article["citation"]:
            assert f'href="{citation["url"]}"' in content
        for related in page["relatedLink"]:
            assert f'href="{urlparse(related).path}"' in content


def test_undated_glossary_entry_does_not_claim_the_build_time_as_publication():
    route = Path("atlas/glossary/business-partner/index.html")
    nodes = _jsonld_blocks((_require_site() / route).read_text(encoding="utf-8"), route)
    article = next(node for node in nodes if "TechArticle" in _node_types(node))
    assert article["dateModified"]
    assert "datePublished" not in article


def test_published_reading_lists_match_their_catalog_and_evidence():
    site = _require_site()
    catalog = json.loads((site / "ai/page-knowledge-index.json").read_text(encoding="utf-8"))
    root = "/skill-hub/problem-solving-operations/"
    paths = {root + slug + "-working-skill/" for slug in (
        "data-reconciliation", "delta-cutoff-control", "cutover-hypercare-control"
    )}
    paths.add("/blog/why-green-interfaces-still-produce-broken-business-processes/")
    records = {urlparse(row["url"]).path: row for row in catalog["items"]}
    for path in paths:
        row = records[path]
        route = Path(path.strip("/")) / "index.html"
        content = (site / route).read_text(encoding="utf-8")
        sidecar = json.loads((site / urlparse(row["sidecar"]).path.lstrip("/")).read_text(encoding="utf-8"))
        article = next(n for n in _jsonld_blocks(content, route) if n.get("@id") == row["url"] + "#article")
        assert row["url"] == sidecar["search"]["canonical"] == article["url"]
        assert row["sidecar"] == article["subjectOf"]["contentUrl"]
        assert sidecar["sources"]
        assert [s["url"] for s in sidecar["sources"]] == [s["url"] for s in article["citation"]]
        assert all(s["url"] in content for s in sidecar["sources"])
        assert len(sidecar["relationships"]) == 2
        assert all(rel["url"] in paths and rel["url"] != path for rel in sidecar["relationships"])


def study_courses():
    courses = yaml.safe_load((REPO_ROOT / "_data/study_courses.yml").read_text())
    video = yaml.safe_load((REPO_ROOT / "_data/ai_course.yml").read_text())
    courses["videos"]["lessons"] = [lesson["slug"] for lesson in video["lessons"]]
    return courses


@pytest.mark.parametrize("key, count", [
    ("engineering", 4), ("industrial", 4), ("videos", 22), ("electronics", 12), ("architecture-bytes", 46),
])
def test_course_parts_match_the_visible_syllabus_and_link_back(key, count):
    site = _require_site()
    syllabus = study_courses()[key]
    base = "https://dkharlanau.github.io"
    path = syllabus["path"]

    def read(route):
        page = site / route.strip("/") / "index.html"
        markup = page.read_text()
        assert CANONICAL_RE.search(markup).group(1) == base + route
        assert not any("noindex" in tag.lower() for tag in ROBOTS_RE.findall(markup))
        nodes = _jsonld_blocks(markup, page)
        article, = [node for node in nodes if node.get("@id") == base + route + "#article"]
        return markup, article, [node for node in nodes if node.get("@type") == "Course"]

    markup, overview, (course,) = read(path)
    course_id = base + path + "#course"
    assert course["@id"] == overview["mainEntity"]["@id"] == course_id
    assert course["provider"]["@id"] == overview["author"]["@id"]
    assert course["isAccessibleForFree"] is True
    assert len(course["hasPart"]) == len(set(syllabus["lessons"])) == count
    for position, part in enumerate(course["hasPart"], start=1):
        route = path + syllabus["lessons"][position - 1] + "/"
        assert f'href="{route}"' in markup
        assert part["url"] == base + route
        lesson_html, lesson, child_courses = read(route)
        assert not child_courses
        assert part["@id"] == lesson["@id"]
        assert {"@id": course_id} in lesson["isPartOf"]
        assert part["position"] == lesson["position"] == position
        assert lesson["learningResourceType"] == "Lesson"


def test_public_courses_and_credit_study_are_discoverable():
    site = _require_site()
    base = "https://dkharlanau.github.io"
    courses = study_courses()
    routes = {"/labs/solution-architecture-bytes/credit-capacity/"}
    for course in courses.values():
        routes.add(course["path"])
        routes.update(course["path"] + slug + "/" for slug in course["lessons"])
    search = (site / "search/index.html").read_text()
    entries, _ = json.JSONDecoder().raw_decode(search.split("const SEARCH_INDEX = ", 1)[1])
    internal = {entry["url"] for entry in entries}
    assert routes <= internal
    assert "/labs/ai-ready/engineering-course/progress/" not in internal
    manifest = (site / "llms.txt").read_text()
    catalog = json.loads((site / "ai/page-knowledge-index.json").read_text())
    sources = {entry["url"]: entry["sidecar"] for entry in catalog["items"]}
    pages = {loc.text for loc in ET.parse(site / "sitemap-pages.xml").iterfind(".//{*}loc")}
    for route in routes:
        url = base + route
        assert url in pages
        record = json.loads((site / urlparse(sources[url]).path.lstrip("/")).read_text())
        assert record["search"]["canonical"] == url
        assert record["publication"]["verified"] is True
    for course in courses.values():
        assert base + course["path"] in manifest


def test_removed_sap_architect_course_is_absent_from_public_discovery():
    site = _require_site()
    route = "/skill-hub/sap-architecture-course/"
    assert not (site / route.strip("/")).exists()
    assert not (site / "assets/downloads/sap-architect-workbook.txt").exists()
    for path in ("search/index.html", "sitemap-pages.xml", "llms.txt", "ai/page-knowledge-index.json"):
        assert route not in (site / path).read_text()


def test_expertise_graph_matches_cv_examples_and_credentials():
    site = _require_site()
    origin = "https://dkharlanau.github.io"
    cv_path = Path("cv/index.html")
    cv = (site / cv_path).read_text(encoding="utf-8")
    blocks = _jsonld_blocks(cv, cv_path)
    page = next(n for n in blocks if n.get("@type") == "WebPage")
    person = next(n for n in blocks if n.get("@type") == "Person")
    export = json.loads((site / "ai/entity-graph.jsonld").read_text(encoding="utf-8"))["@graph"]
    identity = json.loads((site / "ai/identity.json").read_text(encoding="utf-8"))
    section = identity["expertise"]
    assert section["@id"] == origin + "/cv/#expertise"
    assert section["about"]["@id"] == identity["entity_id"] == person["@id"]
    assert section in page["hasPart"] and section in export
    assert {"@id": section["@id"]} in person["subjectOf"]
    assert section["@id"] in (site / "llms.txt").read_text(encoding="utf-8")
    assert person["hasCredential"] == next(n for n in export if n["@id"] == person["@id"])["hasCredential"]
    topics = {t["@id"]: t["subjectOf"]["@id"] for t in person["knowsAbout"] if isinstance(t, dict)}
    links = set(re.findall(r'<a\b[^>]*\bhref="([^"]+)"', html.unescape(cv)))
    visible = _plain_text(SCRIPT_LD_RE.sub("", cv))
    covered, badges = set(), set()
    for area in section["hasPart"]:
        fragment = urlparse(area["@id"]).fragment
        assert cv.count(f'id="{fragment}"') == 1
        for field in ("name", "headline", "text"):
            assert area[field] in visible
        about = {topic["@id"] for topic in area["about"]}
        articles = set()
        for item in area["citation"]:
            assert item["author"]["@id"] == identity["entity_id"]
            assert item["url"].removeprefix(origin) in links
            if item["@type"] == "SoftwareSourceCode":
                assert item["@id"] == item["codeRepository"] + "#source"
                assert item["hasPart"]["url"] in links
            else:
                key = item["about"]["@id"]
                assert item["@id"] == topics[key] == item["url"] + "#article"
                articles.add(key)
        assert about == articles
        covered.update(articles)
        if "mentions" in area:
            badge = area["mentions"]
            assert badge in person["hasCredential"] and badge["url"] in links
            assert badge["name"] in visible
            assert f'datetime="{badge["expires"]}"' in cv
            badges.add(badge["@id"])
    assert covered == set(topics)
    assert badges == {badge["@id"] for badge in person["hasCredential"]}


def test_written_podcast_catalog_and_learning_resources_match_visible_content():
    site = _require_site()
    origin = "https://dkharlanau.github.io"
    queue = json.loads((REPO_ROOT / "_data/podcast_reading_list.json").read_text())
    entries = [item for group in queue["groups"] for item in group["items"]]
    expected = json.loads((REPO_ROOT / "_data/podcast_resource_index.json").read_text())["resources"]
    releases = yaml.safe_load((REPO_ROOT / "_data/article_releases.yml").read_text())

    def strict_object(pairs):
        result = {}
        for k, v in pairs:
            assert k not in result, f"duplicate JSON-LD field: {k}"
            result[k] = v
        return result

    def nodes(route):
        f = site / route.strip("/") / "index.html"
        markup = f.read_text(encoding="utf-8")
        blocks = [json.loads(x, object_pairs_hook=strict_object) for x in SCRIPT_LD_RE.findall(markup)]
        visible_types = _collect_types(blocks)
        assert not ({"PodcastSeries", "PodcastEpisode", "AudioObject"} & visible_types), route
        assert CANONICAL_RE.search(markup).group(1) == origin + route
        assert not any("noindex" in content.lower() for content in ROBOTS_RE.findall(markup))
        return markup, [node for block in blocks for node in _top_level_nodes(block)]

    queue_url = "/learn/podcasts/"
    queue_html, queue_nodes = nodes(queue_url)
    collection, = [n for n in queue_nodes if n.get("@id") == origin + queue_url + "#webpage"]
    item_list, = [n for n in queue_nodes if n.get("@id") == origin + queue_url + "#written-scripts"]
    assert collection["@type"] == "CollectionPage"
    assert collection["mainEntity"]["@id"] == item_list["@id"]
    assert item_list["@type"] == "ItemList"
    assert item_list["numberOfItems"] == len(entries)
    assert re.findall(r'data-podcast-key="([^"]+)"', queue_html) == [item["url"] for item in entries]
    assert len(item_list["itemListElement"]) == len(entries)
    for position, (row, item) in enumerate(zip(item_list["itemListElement"], entries, strict=True), 1):
        route = item["url"].split("#", 1)[0]
        resource = expected[route]
        assert row["position"] == position
        assert row["url"] == origin + item["url"]
        assert row["item"]["@id"] == origin + route + "#read-aloud-manuscript"
        assert _plain_text(item["teaches"]) in _plain_text(queue_html)
        markup, article_nodes = nodes(route)
        article, = [n for n in article_nodes if n.get("@id") == origin + route + "#article"]
        assert {"Article", "LearningResource"} <= _node_types(article)
        assert article["author"]["@id"] == origin + "/#dkharlanau"
        assert article["teaches"] == resource["teaches"]
        assert article["educationalLevel"] == resource["educational_level"]
        manuscript = article["hasPart"]
        assert manuscript["@id"] == row["item"]["@id"]
        assert manuscript["url"] == row["url"]
        assert manuscript["timeRequired"] == f"PT{item['minutes_high']}M"
        assert manuscript["isPartOf"]["@id"] == article["@id"]
        assert "not a recording" in manuscript["description"]
        assert str(item["words"]) + " spoken words" in manuscript["description"]
        assert f'id="read-aloud-manuscript"' in markup
        visible = _plain_text(markup[markup.find('id="read-aloud-manuscript"'):])
        assert _plain_text(item["teaches"]) in visible
        assert f'{item["words"]} spoken words' in visible
        if resource.get("image"):
            assert article["image"] == origin + resource["image"]
            assert (site / resource["image"].lstrip("/")).is_file()
        front = (REPO_ROOT / item["source"]).read_text().split("\n---\n", 1)[0]
        meta = yaml.safe_load(front.removeprefix("---\n"))
        revised = meta.get("significant_lastmod") or meta.get("content_updated_at") or meta.get("schema_updated_at") or meta.get("last_modified_at") or meta.get("updated")
        if revised:
            assert article["dateModified"].startswith(str(revised)[:10]), route
        # An undated source can still have a verified first public release.
        # The shared production template falls back to this deployment register;
        # keep rejecting inferred or build-time publication dates without evidence.
        published = meta.get("date") or meta.get("published")
        release = releases.get(route, {})
        if not published and release:
            assert release["deployment"] > 0, route
            published = release["published"]
        if published:
            assert article["datePublished"][:10] == str(published)[:10], route
        else:
            assert "datePublished" not in article, route


def test_decision_excerpts_are_visible_at_their_cited_sections():
    site = _require_site()

    def normalize(value):
        return unicodedata.normalize("NFC", " ".join(value.split())).replace("’", "'")

    index = json.loads((site / "ai/rag/decisions.json").read_text())
    inventory = {row["url"]: row for row in json.loads((site / "ai/verified-pages.json").read_text())["entries"]}
    search = (site / "search/index.html").read_text()
    entries, _ = json.JSONDecoder().raw_decode(search.split("const SEARCH_INDEX = ", 1)[1])
    searchable = {row["url"] for row in entries}
    assert index["entries"]
    for row in index["entries"]:
        url, anchor = row["url"].split("#")
        route = urlparse(url).path
        assert route in searchable
        assert f'href="{route}#{anchor}" data-open-same-tab="true">{row["question"]}</a>' in html.unescape(search)
        assert inventory[url]["title"] == row["title"]
        assert inventory[url]["verified"] is True and inventory[url]["status"] == "reviewed"
        source = (site / route.strip("/") / "index.html").read_text()
        assert "noindex" not in ROBOTS_RE.search(source).group(1)
        assert CANONICAL_RE.search(source).group(1) == url
        main = source.split('<main ', 1)[1].split('</main>', 1)[0]
        assert main.count(f' id="{anchor}"') == 1, row["url"]
        section = re.split(r'<h[12]\b', main.split(f' id="{anchor}"', 1)[1], maxsplit=1)[0]
        paragraphs = re.findall(r'<p\b[^>]*>(.*?)</p>', section, re.DOTALL)
        assert any(normalize(row["excerpt"]) in normalize(_plain_text(p)) for p in paragraphs), row["url"]


def test_home_ai_reading_links_match_citable_public_sections():
    site = _require_site()
    home = (site / "index.html").read_text(encoding="utf-8")
    section = home.split('<section class="home-ai"', 1)[1].split("</section>", 1)[0]
    prompt = section.split('id="home-ai-prompt">', 1)[1].split("</p>", 1)[0]
    entries = json.loads((site / "ai/rag/decisions.json").read_text())["entries"]
    sources = {entry["url"] for entry in entries if entry["url"] in prompt}
    assert len(sources) == 2
    for url in sources:
        assert f'href="{url}"' in section
    providers = re.findall(r'<a href="([^"]+)" target="_blank" rel="noopener noreferrer">', section)
    assert set(providers) == {"https://chatgpt.com/", "https://claude.ai/new", "https://www.perplexity.ai/"}
    for route in ("", "search", "machine"):
        page = (site / route / "index.html").read_text(encoding="utf-8")
        assert 'rel="describedby" type="application/json" href="https://dkharlanau.github.io/ai/rag/decisions.json"' in page


def test_decision_library_has_stable_exercises_and_separate_sources():
    site = _require_site()
    page = html.unescape((site / "decisions/index.html").read_text())
    canonical = "https://dkharlanau.github.io/decisions/"
    assert ROBOTS_RE.search(page).group(1) == "index,follow"
    assert CANONICAL_RE.findall(page) == [canonical]
    urls = [loc.text for loc in ET.parse(site / "sitemap-pages.xml").findall(".//{*}loc")]
    assert urls.count(canonical) == 1
    assert 'href="/decisions/"' in (site / "index.html").read_text()
    blocks = _jsonld_blocks((site / "decisions/index.html").read_text(), Path("decisions/index.html"))
    collections = [node for block in blocks for node in _top_level_nodes(block)
                   if node.get("@type") == "CollectionPage" and node.get("url") == canonical]
    assert len(collections) == 1
    listing = collections[0]["mainEntity"]
    assert listing["@type"] == "ItemList"
    entries = json.loads((site / "ai/rag/decisions.json").read_text())["entries"]
    assert len({row["exercise"]["id"] for row in entries}) == len(entries)
    assert listing["numberOfItems"] == len(listing["itemListElement"]) == len(entries)
    for position, row in enumerate(entries, 1):
        exercise = row["exercise"]
        member = listing["itemListElement"][position - 1]
        assert member["position"] == position
        assert member["item"]["@type"] == "LearningResource"
        assert member["item"]["name"] == row["question"]
        assert member["item"]["url"] == canonical + "#" + exercise["id"]
        assert member["item"]["isBasedOn"] == row["url"]
        slug = exercise["id"]
        assert page.count(f'<article id="{slug}"') == 1
        assert f'href="#{slug}"' in page
        case = page.split(f'<article id="{slug}"')[1].split('</article>')[0]
        assert f'href="{row["url"]}"' in case
        assert case.count(f'name="choice-{slug}"') == 2
        assert exercise["probe_a"] != exercise["probe_b"]
        for key in ("scenario", "option_a", "option_b", "probe_a", "probe_b", "reasoning", "tradeoff", "reconsider"):
            assert exercise[key] in case
        assert row["question"] in case and row["check"] in case


def test_reviewed_scenario_missing_from_built_site_fails(tmp_path, monkeypatch):
    monkeypatch.setitem(test_reviewed_scenario_emits_techarticle_and_product_breadcrumb.__globals__, "SITE_DIR", tmp_path)
    with pytest.raises(AssertionError, match="Reviewed scenario missing from built site"):
        test_reviewed_scenario_emits_techarticle_and_product_breadcrumb()
