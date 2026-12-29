"""Compact the Pages artifact after packaging. Never rewrite source files."""
import argparse
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile

PROTECTED = {"index.html", "about/index.html", "cv/index.html"}
# Only generated data consumed as JSON. Keep checksummed and portable inputs byte-exact.
EXPORTS = {
    "ai/markdown-clusters.json", "ai/expert-promotion-inventory.json",
    "ai/atlas-compact-index.json", "ai/expert-evidence.json",
    "labs/enterprise-context/data/catalog.json", "labs/enterprise-context/data/topics.json",
}
JSON_TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|[ \t\r\n]+')


def compact_json(text):
    # Preserve escapes, key order, numeric precision and HTML-safe string encoding.
    result = JSON_TOKEN.sub(lambda m: m[0] if m[0].startswith('"') else '', text)
    if json.loads(text) != json.loads(result):
        raise ValueError("JSON changed during compaction")
    return result


class CompactHTML(HTMLParser):
    """Edit source spans only. Keep visible whitespace, code and executable scripts intact."""
    blocks = {"body", "main", "article", "header", "footer", "nav", "section",
              "aside", "div", "ol", "ul", "li", "table", "tr", "thead", "tbody"}
    preserve = {"pre", "textarea", "code", "svg", "math", "template", "noscript",
                "script", "style", "title", "samp", "kbd", "xmp"}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.head = self.ld = False
        self.edits = []
        self.last = ""
        self.protected = []

    def handle_starttag(self, tag, attrs):
        if tag in self.preserve:
            self.protected.append(tag)
        if tag == "head":
            self.head = True
        if tag == "script":
            self.ld = dict(attrs).get("type") == "application/ld+json"
        self.last = tag

    def handle_endtag(self, tag):
        if self.protected and tag == self.protected[-1]:
            self.protected.pop()
        if tag == "head":
            self.head = False
        if tag == "script":
            self.ld = False
        self.last = "/" + tag

    def handle_data(self, data):
        if self.ld and self.protected == ["script"]:
            replacement = compact_json(data)
        elif self.protected:
            return
        elif (self.head and self.last in {"head", "meta", "link", "base", "/script",
                                         "/style", "/title", "/noscript"}
              and not data.strip(" \r\n\t")):
            replacement = ""
        elif (self.last.lstrip("/") in self.blocks and "\n" in data
              and not data.strip(" \r\n\t")):
            # Retain a whitespace node and line boundary between structural tags.
            replacement = "\n"
        else:
            return
        if data != replacement:
            self.edits.append((self.getpos(), data, replacement))


def compact_html(text):
    parser = CompactHTML()
    parser.feed(text)
    parser.close()
    starts = [0] + [m.end() for m in re.finditer("\n", text)]
    output = []
    pos = 0
    for (line, col), old, new in parser.edits:
        offset = starts[line - 1] + col
        if offset < pos or not text.startswith(old, offset):
            raise ValueError("HTML source position mismatch")
        if not text.startswith(">", offset - 1) or not text.startswith("<", offset + len(old)):
            continue
        output.extend((text[pos:offset], new))
        pos = offset + len(old)
    return "".join(output) + text[pos:]


def compact(site):
    savings = Counter()
    for file in site.rglob("*"):
        name = file.relative_to(site).as_posix()
        if name in PROTECTED or (file.suffix != ".html" and name not in EXPORTS):
            continue
        if not file.is_file() or not file.resolve().is_relative_to(site.resolve()):
            raise ValueError(f"Invalid output path {name}")
        data = file.read_bytes()
        transform = compact_html if file.suffix == ".html" else compact_json
        result = transform(data.decode()).encode()
        if len(result) < len(data):
            file.write_bytes(result)
            savings[file.suffix] += len(data) - len(result)
    return dict(savings)


def unused_candidates(site, root):
    # Reference scan is conservative. Dynamic paths and outside links need human review.
    assets = {p.name: p for p in (site / "assets").rglob("*")
              if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".js", ".mjs", ".css"}
              and p.is_file() and p.stat().st_size >= 15000}
    if not assets:
        return []
    lookup = {name.encode(): file for name, file in assets.items()}
    pattern = re.compile(b"|".join(map(re.escape, lookup)))
    for file in site.rglob("*"):
        if file.suffix == ".zip":
            with ZipFile(file) as archive:
                for key in archive.namelist():
                    for name in pattern.findall(key.encode() + b"\n" + archive.read(key)):
                        lookup.pop(name, None)
        elif file.is_file() and file.suffix.lower() in {
                ".html", ".css", ".js", ".mjs", ".json", ".jsonl", ".jsonld", ".md", ".txt",
                ".xml", ".yml", ".yaml", ".svg", ".py", ".csv"}:
            for name in pattern.findall(file.read_bytes()):
                lookup.pop(name, None)
    candidates = []
    for file in lookup.values():
        result = subprocess.run(["git", "grep", "-IqF", "-e", file.stem], cwd=root)
        if result.returncode == 1:
            candidates.append({"path": file.relative_to(site).as_posix(), "bytes": file.stat().st_size})
        elif result.returncode:
            raise RuntimeError("Could not check source references")
    return sorted(candidates, key=lambda entry: -entry["bytes"])


def report(site, root, savings):
    sizes = Counter()
    for file in site.rglob("*"):
        if file.is_file():
            sizes[file.suffix or "(no suffix)"] += file.stat().st_size
    return {"bytes": sum(sizes.values()), "bytes_by_extension": dict(sizes.most_common()),
            "bytes_removed_by_compaction": savings, "review_only": unused_candidates(site, root)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    site = root / "_site"
    if site.is_symlink() or not (site / "index.html").is_file() or args.report.resolve().is_relative_to(site):
        parser.error("Build _site first and store the report outside it")
    stats = report(site, root, compact(site))
    args.report.parent.mkdir(exist_ok=True, parents=True)
    args.report.write_text(json.dumps(stats, indent=2) + "\n")
    print(json.dumps(stats, indent=2))
