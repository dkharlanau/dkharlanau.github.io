"""Complete the search metadata of the Jekyll artifact from the rendered evidence."""

from __future__ import annotations

import argparse
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

if __package__:
    from .check_seo import CANONICAL_RE, ROBOTS_RE, pick
    from .check_structured_data import SCRIPT_RE
    from .lib.content_model import DEFAULT_BASE_URL
else:
    from check_seo import CANONICAL_RE, ROBOTS_RE, pick
    from check_structured_data import SCRIPT_RE
    from lib.content_model import DEFAULT_BASE_URL

ORIGIN = DEFAULT_BASE_URL + "/"
# Only article-body links to documentation, standards and original publications.
SOURCE_HOSTS = frozenset("""
    help.sap.com learning.sap.com cap.cloud.sap developers.sap.com
    learn.microsoft.com docs.aws.amazon.com docs.cloud.google.com docs.python.org
    docs.github.com developers.openai.com platform.claude.com modelcontextprotocol.io
    www.rfc-editor.org www.w3.org www.omg.org json-schema.org opentelemetry.io
    sre.google dora.dev www.sqlite.org airc.nist.gov csrc.nist.gov nvlpubs.nist.gov
    www.nist.gov doi.org arxiv.org oecd.ai www.oecd.org cheatsheetseries.owasp.org
    genai.owasp.org martinfowler.com
""".split())
ILLUSTRATIONS = ("/assets/img/systems/", "/assets/img/learning/",
                 "/assets/img/from-electronics-to-product/", "/assets/img/labs/interview-")
VOID = frozenset("area base br col embed hr img input link meta param source track wbr".split())
IGNORE = {"aside", "footer", "form", "script", "style", "template", "noscript",
          "dialog", "button", "pre", "code", "svg"}


class Evidence(HTMLParser):
    """Collect the first breadcrumb nav and visible article links, including nested labels."""

    def __init__(self, url):
        super().__init__()
        self.url = url
        self.stack = []
        self.trail = []
        self.current = ""
        self.heading = ""
        self.references = {}
        self.image = ""
        self.saw_nav = False

    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        scope = self.stack[-1][1] if self.stack else ""
        if scope == "skip" or tag in IGNORE or "hidden" in attrs or attrs.get("aria-hidden") == "true":
            scope = "skip"
        elif tag == "main":
            scope = "main"
        elif tag == "nav":
            label = f"{attrs.get('aria-label', '')} {attrs.get('class', '')}".lower()
            scope = "trail" if "breadcrumb" in label and not self.saw_nav else "skip"
            self.saw_nav |= scope == "trail"
        if tag not in VOID:
            self.stack.append((tag, scope, attrs, []))
        if tag == "img" and scope == "main" and not self.image:
            src = attrs.get("src") or ""
            if src.startswith(ILLUSTRATIONS) and attrs.get("alt"):
                self.image = urljoin(self.url, src)

    def handle_data(self, data):
        if self.stack and self.stack[-1][1] in {"main", "trail"}:
            for tag, _, attrs, parts in reversed(self.stack):
                if tag in {"a", "h1"} or attrs.get("aria-current") == "page":
                    parts.append(data)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                _, scope, attrs, parts = self.stack[i]
                del self.stack[i:]
                break
        else:
            return
        name = " ".join("".join(parts).split())
        if not name:
            return
        if tag == "h1" and scope == "main" and not self.heading:
            self.heading = name
        if scope == "trail" and attrs.get("aria-current") == "page":
            self.current = name
        if tag != "a" or not attrs.get("href"):
            return
        href = urljoin(self.url, attrs["href"])
        target = urlsplit(href)
        if scope == "trail" and href.startswith(ORIGIN):
            dest = urljoin(ORIGIN, target.path)
            if dest != self.url and dest not in dict(self.trail):
                self.trail.append((dest, name))
        elif (scope == "main" and target.scheme == "https" and target.netloc in SOURCE_HOSTS
              and target.path.strip("/") and not re.search(r"/(login|search|signin)(/|$)", target.path)
              and not {"sponsored", "nofollow", "ugc"}.intersection((attrs.get("rel") or "").split())):
            self.references.setdefault(href, {"@type": "WebPage", "url": href, "name": name})

    def items(self):
        return [{"@type": "ListItem", "position": pos, "name": name, "item": href}
                for pos, (href, name) in enumerate([*self.trail, (self.url, self.current)], 1)]


def encode(node):
    data = json.dumps(node, ensure_ascii=False, indent=2)
    return data.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")


def complete_page(source, url):
    path = urlsplit(url).path
    if path in {"/", "/about/"}:
        return source
    evidence = Evidence(url)
    evidence.feed(source)
    evidence.close()
    evidence.current = evidence.current or evidence.heading
    blocks = list(SCRIPT_RE.finditer(source))
    nodes = [json.loads(match[1]) for match in blocks]
    trails = [n for n in nodes if isinstance(n, dict) and n.get("@type") == "BreadcrumbList"]
    edits = []
    for node, match in zip(nodes, blocks):
        if not isinstance(node, dict):
            continue
        if node.get("@type") == "BreadcrumbList" and len(trails) == 1:
            if evidence.trail and evidence.current:
                node["itemListElement"] = evidence.items()
            node.setdefault("@id", url + "#breadcrumb")
        elif node.get("@id") == url + "#article" and "Article" in node.get("@type", []):
            if evidence.references and not node.get("citation"):
                node["citation"] = list(evidence.references.values())
            if evidence.image and not node.get("image"):
                node["image"] = evidence.image
        else:
            continue
        if node != json.loads(match[1]):
            edits.append((*match.span(1), "\n" + encode(node) + "\n"))
    if not trails and evidence.trail and evidence.current:
        trail = {"@context": "https://schema.org", "@type": "BreadcrumbList",
                 "@id": url + "#breadcrumb", "itemListElement": evidence.items()}
        end = source.index("</body>")
        edits.append((end, end, '<script type="application/ld+json">\n' + encode(trail) + '\n</script>'))
    for start, end, replacement in reversed(edits):
        source = source[:start] + replacement + source[end:]
    return source


def build(site):
    """Use the two public HTML sitemaps as input. Never add URLs or change eligibility."""
    seen = set()
    stats = Counter()
    for name in ("sitemap-pages.xml", "sitemap-atlas.xml"):
        sitemap = site / name
        xml = sitemap.read_text(encoding="utf-8")
        for entry in ET.fromstring(xml):
            url = entry.findtext("{*}loc", "")
            parts = urlsplit(url)
            path = unquote(parts.path)
            if (not url.startswith(ORIGIN) or parts.query or parts.fragment or url in seen
                    or not path.endswith(("/", ".html")) or ".." in path.split("/")):
                raise ValueError(f"{name}: invalid or duplicate HTML URL {url}")
            seen.add(url)
            page = site / path.lstrip("/")
            if path.endswith("/"):
                page /= "index.html"
            if not page.resolve().is_relative_to(site.resolve()):
                raise ValueError(f"{name}: path outside artifact {url}")
            source = page.read_bytes().decode()
            if pick(CANONICAL_RE, source) != url or "noindex" in pick(ROBOTS_RE, source).lower():
                raise ValueError(f"{name}: canonical or robots conflict for {url}")
            result = complete_page(source, url)
            if source != result:
                page.write_bytes(result.encode())
                stats["pages updated"] += 1
        # Jekyll leaves whitespace for every excluded entry. Drop empty lines only.
        compact = re.sub(r"(?m)^[ \t]*\n", "", xml)
        ET.fromstring(compact)
        if compact != xml:
            sitemap.write_text(compact, encoding="utf-8")
            stats["sitemaps updated"] += 1
    stats["pages checked"] = len(seen)
    return dict(stats)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    print(build(parser.parse_args().site))
