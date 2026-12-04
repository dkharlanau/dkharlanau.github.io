from html.parser import HTMLParser
from pathlib import Path
import re

import yaml

from scripts.lib.content_model import parse_frontmatter


REPO_ROOT = Path(__file__).resolve().parents[1]
CLUSTERS_PATH = REPO_ROOT / "_data" / "site_clusters.yml"
HEADER_PATH = REPO_ROOT / "_includes" / "header.html"
FOOTER_PATH = REPO_ROOT / "_includes" / "footer.html"


def load_registry():
    return yaml.safe_load(CLUSTERS_PATH.read_text(encoding="utf-8"))


def primary_urls(registry, locale="en"):
    key = "primary_navigation" if locale == "en" else "fallback_navigation"
    return [item["url"] for item in registry[key]]


def header_product_urls():
    html = HEADER_PATH.read_text(encoding="utf-8")
    class HeaderLinks(HTMLParser):
        def __init__(self):
            super().__init__()
            self.hrefs = []

        def handle_starttag(self, tag, attributes):
            fields = dict(attributes)
            classes = fields.get("class", "").split("{", 1)[0].split()
            if tag == "a" and "nav-link" in classes and "nav-link--utility" not in classes:
                self.hrefs.append(fields["href"])

    parser = HeaderLinks()
    parser.feed(html)
    result = []
    for href in parser.hrefs:
        relative = re.fullmatch(r"\{\{\s*'([^']+)'\s*\|\s*relative_url\s*\}\}", href)
        route = relative.group(1) if relative else href
        assert route.startswith("/"), f"Unresolved navigation URL: {href}"
        result.append(route)
    return result

def test_primary_navigation_matches_cluster_registry():
    assert header_product_urls() == primary_urls(load_registry(), "en")


def test_footer_links_to_site_information_on_every_page():
    html = FOOTER_PATH.read_text(encoding="utf-8")
    assert "{% include footer-usage.html %}" in html
    html += (REPO_ROOT / "_includes/footer-usage.html").read_text(encoding="utf-8")
    for route in ("/CITATION/", "/legal/privacy/", "/legal/terms-of-engagement/", "/legal/accessibility/"):
        assert f'href="{route}"' in html
    assert "unless page.home_locale" not in html


def test_header_navigation_is_english_only():
    html = HEADER_PATH.read_text(encoding="utf-8")
    assert "page_locale" not in html
    assert "portal_nav." not in html
    assert header_product_urls() == ["/learn/", "/knowledge/", "/cv/"]


def test_primary_navigation_routes_are_owned_by_product_clusters():
    registry = load_registry()
    owned_routes = set()
    for cluster in registry["clusters"].values():
        hub = cluster.get("hub")
        if hub:
            owned_routes.add(hub)
        owned_routes.update(cluster.get("members", []))

    for key in ("primary_navigation", "fallback_navigation"):
        for item in registry[key]:
            assert item["url"] in owned_routes, f"Unowned primary route: {item['url']}"


def test_machine_layer_stays_out_of_primary_navigation():
    registry = load_registry()
    machine = registry["clusters"]["machine"]

    assert machine.get("primary_navigation") is False
    for locale in ("en", "fallback"):
        assert machine["hub"] not in primary_urls(registry, locale)
        assert machine["hub"] not in header_product_urls()


def test_primary_navigation_has_unique_labels_and_routes():
    registry = load_registry()
    for key in ("primary_navigation", "fallback_navigation"):
        labels = [item["label"] for item in registry[key]]
        urls = [item["url"] for item in registry[key]]
        assert len(labels) == len(set(labels))
        assert len(urls) == len(set(urls))
    assert primary_urls(registry) == [
        "/learn/", "/knowledge/", "/cv/"
    ]


def test_secondary_product_hubs_are_reachable_from_knowledge():
    knowledge = (REPO_ROOT / "knowledge/index.md").read_text(encoding="utf-8")
    for route in ("/labs/", "/frameworks/", "/machine/"):
        assert f'href="{route}"' in knowledge


def test_task_routes_reach_real_pages_and_static_artifact_anchors():
    paths = yaml.safe_load((REPO_ROOT / "_data/knowledge_paths.yml").read_text(encoding="utf-8"))["paths"]
    for task_path in paths:
        assert task_path["output"], f"Missing reusable output: {task_path['id']}"
        assert len(task_path["steps"]) == 3, f"Expected diagnosis, method, and artifact: {task_path['id']}"
        for step in task_path["steps"]:
            route, _, fragment = step["url"].partition("#")
            source = REPO_ROOT / (route.strip("/") + ".md")
            assert source.is_file(), f"Task route must reach a concrete page: {step['url']}"
            metadata, body, error = parse_frontmatter(source)
            assert error is None
            assert metadata.get("permalink") == route
            if fragment:
                assert len(re.findall(rf'<h[2-6]\b[^>]*\bid="{re.escape(fragment)}"', body)) == 1, (
                    f"Template link needs a unique static heading anchor: {step['url']}"
                )
            if not metadata.get("verified"):
                assert "noindex" in metadata.get("robots", ""), f"Working route lost its boundary: {route}"
        assert "#" in task_path["steps"][-1]["url"], f"Route must finish at the artifact: {task_path['id']}"


def test_atlas_selected_page_metadata_can_resolve_every_card():
    registry = yaml.safe_load((REPO_ROOT / "_data/knowledge_paths.yml").read_text(encoding="utf-8"))
    for route in registry["atlas_pilots"]:
        source = REPO_ROOT / (route.strip("/") + ".md")
        metadata, _, error = parse_frontmatter(source)
        assert error is None
        assert metadata.get("permalink") == route
        assert metadata.get("title") and metadata.get("description"), f"Empty Atlas card: {route}"


def test_course_sequence_covers_every_lesson_and_module_once():
    course = yaml.safe_load((REPO_ROOT / "_data/ai_course.yml").read_text())
    modules = course["modules"]
    lessons = course["lessons"]
    slugs = [lesson["slug"] for lesson in lessons]
    module_ids = [module["id"] for module in modules]
    assert len(slugs) == len(set(slugs)) == 22
    assert len(module_ids) == len(set(module_ids))
    assert len({module["anchor"] for module in modules}) == len(modules)
    assert list(dict.fromkeys(lesson["module"] for lesson in lessons)) == module_ids
    assert [lesson["module"] for lesson in lessons] == sorted(lesson["module"] for lesson in lessons)
    lesson_dir = REPO_ROOT / "labs/ai-ready/video-lessons"
    for lesson in lessons:
        metadata, _, error = parse_frontmatter(lesson_dir / (lesson["slug"] + ".md"))
        assert error is None and metadata["layout"] == "course-lesson"
        assert metadata["permalink"] == f"/labs/ai-ready/video-lessons/{lesson['slug']}/"
        assert metadata["title"] and lesson["question"].strip()
    implemented = {path.stem for path in lesson_dir.glob("*.md")
                   if parse_frontmatter(path)[0].get("layout") == "course-lesson"}
    assert set(slugs) == implemented
