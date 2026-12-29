#!/usr/bin/env python3
import argparse
import json
import os
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.anchors = set()
        self.sections = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if value and (name == "id" or (tag == "a" and name == "name")):
                self.anchors.add(value)
            if tag == "a" and name == "href" and value and "#" in value:
                self.sections.append(value)
            if name in {"href", "src"}:
                self.links.append(value)
            if name == "srcset":
                for candidate in value.split(","):
                    url = candidate.strip().split(" ")[0]
                    if url:
                        self.links.append(url)


def is_external(url):
    parsed = urlparse(url)
    return parsed.scheme in {"http", "https", "mailto", "tel", "data", "javascript"}


def normalize_path(base_dir, url):
    local_path = urlparse(url).path
    if local_path.startswith("/"):
        return local_path.lstrip("/")
    return os.path.normpath(os.path.join(base_dir, local_path))


def routed_sections(root, page):
    """These two readers select records from the hash instead of scrolling to an ID."""
    if page == "agent-tools/incident-lab/index.html":
        data = json.loads((Path(root) / "ai/incident-lab.json").read_text())
        return {case["id"] for case in data["cases"]}
    if page == "labs/interview-readiness/roadmap/index.html":
        data = json.loads((Path(root) / "ai/career-roadmap.json").read_text())
        return set(data["tracks"])
    return set()


def missing_sections(anchors, links):
    for page, url in links:
        parsed = urlparse(url)
        fragment = unquote(parsed.fragment.split(":~:", 1)[0])
        if not fragment or fragment.lower() == "top" or parsed.netloc or parsed.scheme:
            continue
        target = normalize_path(os.path.dirname(page), url) if parsed.path else page
        target = os.path.normpath(target or ".")
        if target not in anchors:
            target = os.path.normpath(os.path.join(target, "index.html"))
        # Missing files are reported separately. Only HTML has document anchors.
        if target in anchors and fragment not in anchors[target]:
            yield page, url


def main():
    parser = argparse.ArgumentParser(description="Check local links in a built Jekyll site.")
    parser.add_argument(
        "root",
        nargs="?",
        default="_site",
        help="Root directory of built site (default: _site)",
    )
    args = parser.parse_args()
    root = args.root

    if not os.path.isdir(root):
        print(f"Missing directory: {root}. Build the site before running.")
        return 1

    broken = []
    anchors = {}
    sections = []
    for dirpath, _, filenames in os.walk(root):
        for filename in filenames:
            if not filename.endswith(".html"):
                continue
            path = os.path.join(dirpath, filename)
            rel_dir = os.path.relpath(dirpath, root)
            rel_dir = "" if rel_dir == "." else rel_dir
            with open(path, "r", encoding="utf-8") as handle:
                contents = handle.read()
            parser = LinkParser()
            parser.feed(contents)
            page = os.path.relpath(path, root)
            anchors[page] = parser.anchors | routed_sections(root, page)
            sections.extend((page, url) for url in parser.sections)
            for url in parser.links:
                if not url or url.startswith("#") or is_external(url):
                    continue
                candidate = normalize_path(rel_dir, url)
                target = os.path.join(root, candidate)
                if os.path.isdir(target):
                    target = os.path.join(target, "index.html")
                if not os.path.exists(target):
                    broken.append((page, url))

    broken.extend(missing_sections(anchors, sections))
    if broken:
        print("Broken local links:")
        for page, url in broken:
            print(f"- {page}: {url}")
        return 2

    print("No broken local links detected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
