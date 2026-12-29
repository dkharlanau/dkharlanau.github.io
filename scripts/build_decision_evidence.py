"""Extract attributable paragraphs only from the reviewed, rendered public site."""
import argparse
import json
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ORIGIN = "https://dkharlanau.github.io"
AUTHOR = "Dzmitryi Kharlanau"
COLLECTIONS = {"_blog", "atlas", "labs", "scenarios", "skill-hub"}
IGNORED = {"aside", "nav", "footer", "form", "script", "template", "style", "noscript",
           "figure", "button", "pre", "blockquote", "dialog", "details", "svg", "table"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
SKIP = re.compile(r"^(?:sources?|references?|further reading|related|see also|next (?:steps|lesson)|"
                  r"disclaimer|review (?:status|notes)|share|about the author|navigation)\b", re.I)


def clean(s):
    return " ".join(s.split())


class Article(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonicals, self.ids, self.sections = [], Counter(), []
        self.blocked = False
        self.stack = []
        self.node = self.section = None
        self.parent = ""
        self.root_section = None
        self.list_intro = self.active_list = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "link" and "canonical" in a.get("rel", "").split():
            self.canonicals.append(a.get("href"))
        if tag == "meta" and a.get("name", "").lower() in {"robots", "googlebot"}:
            self.blocked |= bool(re.search(r"\b(noindex|none|nosnippet)\b", a.get("content", ""), re.I))
        if a.get("id"):
            self.ids[a["id"]] += 1
        if tag in VOID:
            if tag == "br":
                self.handle_data(" ")
            return
        parent = self.stack[-1][1] if self.stack else None
        hidden = (tag in IGNORED or "hidden" in a or "data-nosnippet" in a or
                  a.get("aria-hidden") == "true" or re.search(r"display:\s*none", a.get("style", "")) or
                  re.search(r"\b(site-share|global-cta|page-feedback|visually-hidden|sr-only)\b", a.get("class", "")))
        visible = (tag == "main" or parent) and not hidden
        self.stack.append((tag, visible))
        if self.list_intro:
            if visible and tag in {"ul", "ol"}:
                self.active_list = (len(self.stack), [self.list_intro])
            self.list_intro = None
        if self.active_list and tag in {"ul", "ol", "p"} and len(self.stack) > self.active_list[0]:
            self.active_list = None
        if visible and (tag in HEADINGS or tag == "p" or (self.active_list and tag == "li")):
            self.node = (tag, a.get("id", ""), [])

    def handle_data(self, data):
        if self.node and self.stack and self.stack[-1][1]:
            self.node[2].append(data)

    def handle_endtag(self, tag):
        if self.active_list and tag in {"ul", "ol"} and len(self.stack) == self.active_list[0]:
            parts = self.active_list[1]
            if len(parts) >= 3 and self.section:
                self.section["paragraphs"].append(" ".join(parts))
            self.active_list = None
        if self.node and self.node[0] == tag:
            _, anchor, parts = self.node
            self.node = None
            text = clean("".join(parts))
            if tag in HEADINGS:
                self.section = None
                if tag in {"h1", "h2"}:
                    self.parent = anchor
                if text and not SKIP.match(text) and re.fullmatch(r"[\w-]+", anchor):
                    self.section = {"anchor": anchor, "parent": self.parent, "heading": text, "paragraphs": []}
                    self.sections.append(self.section)
                if tag in {"h1", "h2"}:
                    self.root_section = self.section
                elif not anchor and not SKIP.match(text):
                    self.section = self.root_section
            elif tag == "li":
                if self.active_list and text:
                    self.active_list[1].append(text)
            elif self.section and text:
                self.list_intro = text if text.endswith(":") else None
                self.section["paragraphs"].append(text)
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def eligible(self, url):
        return self.canonicals == [url] and not self.blocked


def build(site):
    decisions = json.loads((site / "ai/rag/decisions.json").read_text())["entries"]
    inventory = json.loads((site / "ai/verified-pages.json").read_text())["entries"]
    selected = {row["url"]: row for row in decisions}
    pages, confirmed = [], set()
    for item in inventory:
        url = item["url"]
        path = urlsplit(url).path
        if (item["type"] not in COLLECTIONS or item["status"] != "reviewed" or
                item["verified"] is not True or item["author"] != AUTHOR or
                url != ORIGIN + path or not path.endswith("/") or ".." in path):
            continue
        src = (site / path.lstrip("/") / "index.html").resolve()
        if not src.is_relative_to(site.resolve()) or not src.is_file():
            continue
        parsed = Article()
        parsed.feed(src.read_text(encoding="utf-8"))
        if not parsed.eligible(url):
            continue
        sections = []
        for section in parsed.sections:
            anchor = section["anchor"]
            if "study_anchor" in item and anchor != item["study_anchor"]:
                continue
            if parsed.ids[anchor] != 1:
                continue
            parent = section.pop("parent")
            ref = url + "#" + parent
            paragraphs = section["paragraphs"]
            if ref in selected and parsed.ids[parent] == 1:
                quote = selected[ref]["excerpt"]
                for paragraph in paragraphs:
                    start = paragraph.replace("’", "'").find(quote.replace("’", "'"))
                    if start >= 0:
                        if ref in confirmed or paragraph.replace("’", "'").count(quote.replace("’", "'")) > 1:
                            raise ValueError(f"Ambiguous excerpt in {ref}")
                        selected[ref]["excerpt"] = paragraph[start:start + len(quote)]
                        confirmed.add(ref)
            texts = [p for p in paragraphs if 80 <= len(p) <= 850 and not p.endswith(":") and not re.search(
                r"https?://|@|\{\{|^\s*(?:listen to|download|read also|last reviewed|copyright|share this)", p, re.I)]
            if texts:
                sections.append({**section, "paragraphs": texts})
        if "study_anchor" in item and not sections:
            raise ValueError(f"Missing or ambiguous worked example in {url}")
        if sections:
            pages.append({"title": item["title"], "url": url, "sections": sections})
    if set(selected) != confirmed:
        raise ValueError(f"Missing or changed Decision Library evidence: {sorted(set(selected) - confirmed)}")
    if not pages or not decisions:
        raise ValueError("Empty decision corpus")
    return {"version": 1, "decisions": decisions, "pages": pages}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path, nargs="?", default=Path("_site"))
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    output = args.out or args.site / "assets/decision-evidence.json"
    corpus = build(args.site)
    output.write_text(json.dumps(corpus, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(len(corpus["pages"]), "pages,", sum(len(s["paragraphs"]) for p in corpus["pages"]
          for s in p["sections"]), "paragraphs,", len(corpus["decisions"]), "verified decision excerpts")
