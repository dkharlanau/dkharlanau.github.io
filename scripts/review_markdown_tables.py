#!/usr/bin/env python3
"""Match headers of flagged Markdown tables against a local Jekyll build.

This verifies that each source table has a rendered table with the same
ordered column headings. It does not verify cell content, accessibility or
the safety of future edits. Keep the general rendered Markdown gate enabled.
"""
from __future__ import annotations

import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

from check_rendered_markdown import TABLE_DELIMITER_RE, scan_fragile_sources


class Headers(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_table = False
        self.in_row = False
        self.in_th = False
        self.text = []
        self.row = []
        self.headers = []

    def handle_starttag(self, tag, attrs):
        if tag == 'table':
            self.in_table = True
        elif self.in_table and tag == 'tr':
            self.in_row = True
            self.row = []
        elif self.in_row and tag == 'th':
            self.in_th = True
            self.text = []

    def handle_endtag(self, tag):
        if tag == 'th' and self.in_th:
            self.row.append(normalize(''.join(self.text)))
            self.in_th = False
        elif tag == 'tr' and self.in_row:
            if self.row:
                self.headers.append(tuple(self.row))
            self.in_row = False
        elif tag == 'table':
            self.in_table = False

    def handle_data(self, data):
        if self.in_th:
            self.text.append(data)


def normalize(value):
    value = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', value)
    return ''.join(ch for ch in value.casefold() if ch.isalnum())


def source_headers(text):
    lines = text.splitlines()
    result = []
    for i, line in enumerate(lines):
        if i and TABLE_DELIMITER_RE.fullmatch(line):
            header = lines[i - 1].strip().strip('|')
            result.append(tuple(normalize(cell) for cell in header.split('|')))
    return result


def target_for(path, root, site):
    text = path.read_text(encoding='utf-8')
    match = re.search(r'^permalink:\s*["\']?([^\s"\']+)', text, re.M)
    if match:
        route = match.group(1).lstrip('/')
        return site / route / 'index.html' if route.endswith('/') else site / route
    relative = path.relative_to(root)
    candidates = [site / relative.with_suffix('.html'),
                  site / relative.with_suffix('') / 'index.html']
    return next((candidate for candidate in candidates if candidate.is_file()), candidates[0])


def review(root, site):
    failures = []
    count = 0
    for name in scan_fragile_sources(root):
        path = root / name
        wanted = Counter(source_headers(path.read_text(encoding='utf-8')))
        target = target_for(path, root, site)
        if not target.is_file():
            failures.append(f'{name}: missing built page {target}')
            continue
        parser = Headers()
        parser.feed(target.read_text(encoding='utf-8'))
        missing = wanted - Counter(parser.headers)
        if missing:
            failures.append(f'{name}: missing table headers {dict(missing)}')
        count += sum(wanted.values())
    return count, failures


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--source-dir', type=Path, default=Path('.'))
    cli.add_argument('--site-dir', type=Path, default=Path('_site'))
    args = cli.parse_args()
    count, failures = review(args.source_dir, args.site_dir)
    for issue in failures:
        print(f'ERROR {issue}', file=sys.stderr)
    print(f'{count} source table headers checked; {len(failures)} pages need review.')
    return int(bool(failures))


if __name__ == '__main__':
    raise SystemExit(main())
