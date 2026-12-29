#!/usr/bin/env python3
"""Verify mixed-Markdown tables against a local Jekyll build.

Each source table is rendered with the repository's bundled Kramdown parser.
Ordered cell types, text and links must match a table in the built page.
Visual presentation and accessibility remain separate checks.
"""
from __future__ import annotations

import argparse
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys

try:
    from .check_rendered_markdown import TABLE_DELIMITER_RE, scan_fragile_sources
except ImportError:
    from check_rendered_markdown import TABLE_DELIMITER_RE, scan_fragile_sources

ROOT = Path(__file__).resolve().parents[1]
RUBY_RENDER = (
    'require "json"; require "kramdown"; require "kramdown-parser-gfm"; '
    'puts JSON.generate(JSON.parse(STDIN.read).map { |s| '
    'Kramdown::Document.new(s, input: "GFM").to_html })'
)


class Tables(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tables = []
        self.table = None
        self.row = None
        self.cell = None

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.table = []
        elif tag == "tr" and self.table is not None:
            self.row = []
        elif tag in ("th", "td") and self.row is not None:
            self.cell = [tag, [], []]
        elif tag == "a" and self.cell is not None:
            self.cell[2].append(dict(attrs).get("href", ""))

    def handle_endtag(self, tag):
        if tag in ("th", "td") and self.cell is not None:
            self.row.append((self.cell[0], " ".join("".join(self.cell[1]).split()), tuple(self.cell[2])))
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.table.append(tuple(self.row))
            self.row = None
        elif tag == "table" and self.table is not None:
            self.tables.append(tuple(self.table))
            self.table = None

    def handle_data(self, data):
        if self.cell is not None:
            self.cell[1].append(data)


def source_tables(text):
    lines = text.splitlines()
    result = []
    for i, line in enumerate(lines):
        if i and TABLE_DELIMITER_RE.fullmatch(line):
            end = i + 1
            while end < len(lines) and lines[end].lstrip().startswith("|"):
                end += 1
            result.append("\n".join(lines[i - 1:end]) + "\n")
    return result


def target_for(path, root, site):
    text = path.read_text(encoding="utf-8")
    match = re.search(r'^permalink:\s*["\']?([^\s"\']+)', text, re.M)
    if match:
        route = match.group(1).lstrip("/")
        return site / route / "index.html" if route.endswith("/") else site / route
    relative = path.relative_to(root)
    candidates = [site / relative.with_suffix(".html"), site / relative.with_suffix("") / "index.html"]
    return next((candidate for candidate in candidates if candidate.is_file()), candidates[0])


def render_sources(sources):
    result = subprocess.run(
        ["bundle", "exec", "ruby", "-e", RUBY_RENDER],
        input=json.dumps(sources), text=True, capture_output=True, check=True, cwd=ROOT,
    )
    return json.loads(result.stdout)


def review(root, site, renderer=render_sources):
    names = scan_fragile_sources(root)
    items = []
    failures = []
    for name in names:
        path = root / name
        for source in source_tables(path.read_text(encoding="utf-8")):
            if "{{" in source or "{%" in source:
                failures.append(f"{name}: table contains Liquid and needs manual review")
            else:
                items.append((name, source))
    if not items:
        return len(names), 0, failures

    try:
        rendered = renderer([source for _, source in items])
    except (OSError, subprocess.CalledProcessError, ValueError) as exc:
        failures.append(f"Could not render source tables with bundled Kramdown: {exc}")
        return len(names), len(items), failures

    expected = {}
    for (name, _), html in zip(items, rendered, strict=True):
        parser = Tables()
        parser.feed(html)
        if len(parser.tables) != 1:
            failures.append(f"{name}: source table did not render as one table")
        else:
            expected.setdefault(name, Counter())[parser.tables[0]] += 1
    for name, wanted in expected.items():
        target = target_for(root / name, root, site)
        if not target.is_file():
            failures.append(f"{name}: missing built page {target}")
            continue
        parser = Tables()
        parser.feed(target.read_text(encoding="utf-8"))
        if wanted - Counter(parser.tables):
            failures.append(f"{name}: rendered table cells, order or links differ from source")
    return len(names), len(items), failures


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--source-dir", type=Path, default=Path("."))
    cli.add_argument("--site-dir", type=Path, default=Path("_site"))
    args = cli.parse_args()
    pages, count, failures = review(args.source_dir, args.site_dir)
    for issue in failures:
        print(f"ERROR {issue}", file=sys.stderr)
    print(f"{count} complete source tables checked on {pages} pages; {len(failures)} issues.")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
