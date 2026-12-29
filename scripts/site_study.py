"""Review rendered study material against the public inventory and Decision Desk."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

if __package__:
    from . import build_decision_evidence as desk, site_review, site_map
    from .check_structured_data import SCRIPT_RE
    from .lib.content_model import parse_frontmatter
else:
    import build_decision_evidence as desk, site_review, site_map
    from check_structured_data import SCRIPT_RE
    from lib.content_model import parse_frontmatter


class StudyPage(desk.Article):
    """Keep the Desk's visibility rules. Record structural signals before it skips a widget."""

    def __init__(self):
        super().__init__()
        self.blocks = []
        self.current = None
        self.parents = []
        self.description = []
        self.answer_groups = Counter()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        parent = self.stack and self.stack[-1][1]
        if tag == "meta" and a.get("name") == "description":
            self.description.append(a.get("content", "").strip())
        if tag == "section":
            self.parents.append((len(self.stack), self.current, a.get("id", "")))
            self.current = None
        if (parent and self.current and "hidden" not in a and a.get("aria-hidden") != "true"
                and "data-nosnippet" not in a):
            signals = self.current["signals"]
            if tag == "details" and "data-case" in a:
                self.current["choices"].append((a["data-case"], a.get("data-finding")))
            if tag == "details" and "study-answer" in a.get("class", "").split() and a.get("name"):
                self.answer_groups[a["name"]] += 1
                self.current["answer_names"].add(a["name"])
            if tag in {"table", "figure", "ol", "details", "form", "select", "input", "svg"}:
                signals.add(tag)
            signals.update(set(a.get("class", "").split()) & {
                "ecg-rail", "ecg-compact-sequence", "dk-order", "dk-trace", "atlas-process-map", "dkv"})
            if tag == "a":
                self.current["links"].add(a.get("href"))
        super().handle_starttag(tag, attrs)
        if tag in {"h2", "h3"} and self.stack[-1][1]:
            container = self.parents[-1][2] if self.parents else ""
            if tag == "h3" and not a.get("id") and self.current:
                return
            self.current = dict(anchor=a.get("id") or container, container=container,
                                heading="", signals=set(), links=set(), answer_names=set(), choices=[])
            self.blocks.append(self.current)

    def handle_endtag(self, tag):
        if tag in {"h2", "h3"} and self.node and self.node[0] == tag and self.current and not self.current["heading"]:
            self.current["heading"] = desk.clean("".join(self.node[2]))
        super().handle_endtag(tag)
        while self.parents and self.parents[-1][0] >= len(self.stack):
            _, self.current, _ = self.parents.pop()


def suggest(signals, cited):
    if signals & {"form", "select", "input", "details", "dk-order", "dk-trace"}:
        return "KEEP", "Try the existing interaction with the keyboard and check the answer without scripts."
    if signals & {"figure", "svg", "ecg-rail", "dkv", "atlas-process-map", "ecg-compact-sequence"}:
        return ("KEEP", "Trace the existing visual against its text.") if cited else (
            "VERIFY", "Check for a visible explanation of the relationship and its limits.")
    if "table" in signals:
        return ("INTERACT", "Can one input change while the others stay fixed? Compare only documented rows.") if cited else (
            "VERIFY", "Can a reader explain the difference without the grid? Check for a scoped summary.")
    if "ol" in signals:
        return "VISUALIZE", "Verify order first. Use a sequence for steps, a priority path for fallback, or keep a list."


def inspect(html, url, paragraphs, example=None, source=None, reviews=()):
    page = StudyPage()
    page.feed(html)
    page.close()
    if not page.eligible(url) or len(page.description) != 1 or not page.description[0]:
        raise ValueError(f"Check canonical, robots and description for {url}")
    nodes = [json.loads(s) for s in SCRIPT_RE.findall(html)]
    articles = [n for n in nodes if isinstance(n, dict) and n.get("url") == url
                and "Article" in ([n.get("@type")] if isinstance(n.get("@type"), str) else n.get("@type") or [])]
    if not articles and not example:
        return None
    if len(articles) != 1:
        raise ValueError(f"Expected one Article for {url}")
    rows = []
    for block in page.blocks:
        anchor = block["anchor"]
        if not anchor or page.ids[anchor] != 1 or not block["heading"] or desk.SKIP.match(block["heading"]):
            continue
        cited = any(s["anchor"] == anchor and set(s["paragraphs"]).intersection(paragraphs.get(anchor, []))
                    for s in page.sections)
        action = suggest(block["signals"], cited)
        if any(page.answer_groups[name] > 1 for name in block["answer_names"]):
            action = ("VERIFY", "Switch directly between answers at 320 × 640. A shared name can hide the focused question.")
            if example and example["anchor"] == anchor:
                raise ValueError(f"Keep worked example answers independently open at {url}#{anchor}")
        editorial = [r for r in reviews if r["anchor"] in (anchor, block["container"])]
        if (action or editorial) and (anchor != block["container"] or
                                     not any(r["anchor"] == anchor for r in rows)):
            rows.append(dict(anchor=anchor, heading=block["heading"], desk_passage=cited,
                             signals=sorted(block["signals"]), review=editorial,
                             suggestion=action[0] if action else None, check=action[1] if action else None))
    if example:
        anchor = example["anchor"]
        target = url + "#" + anchor
        parts = [n for n in nodes if isinstance(n, dict) and n.get("@id") == target]
        block = next((b for b in page.blocks if b["anchor"] == anchor), None)
        if block and example.get("cases"):
            # Jekyll and PyYAML can coerce clock labels differently. Compare
            # the actual button inputs with the author's text, in case order.
            expected = [(c["label"], c["finding"]) for c in example["cases"]]
            if block["choices"] != expected or any(not isinstance(label, str) for label, _ in expected):
                raise ValueError(f"Check rendered choices and findings at {target}. Quote times and numeric labels.")
        text = example["description"]
        visible = [s for s in page.sections if s["anchor"] == anchor and text in s["paragraphs"]]
        if (not source or not source.startswith("https://") or not block or page.ids[anchor] != 1
                or len(parts) != 1 or parts[0].get("@type") != "LearningResource"
                or parts[0].get("url") != target or parts[0].get("citation") != source
                or source not in block["links"] or parts[0].get("description") != text
                or block["heading"] != example["name"] or parts[0].get("name") != example["name"]
                or parts[0].get("isPartOf") != {"@id": url + "#article"}
                or articles[0].get("@id") != url + "#article"
                or len(visible) != 1 or text not in paragraphs.get(anchor, [])):
            raise ValueError(f"Check heading, summary, source, schema and Decision Desk at {target}")
    return rows


def scan(root, mapping, coverage, route=None):
    site = root / "_site"
    inventory = Path("ai/verified-pages.json")
    if (root / inventory).read_bytes() != (site / inventory).read_bytes():
        raise ValueError("Rebuild the site after updating the verified inventory.")
    public = json.loads((root / inventory).read_text())["entries"]
    verified = {urlsplit(i["url"]).path: i for i in public
                if i["status"] == "reviewed" and i["verified"] is True}
    corpus = json.loads((site / "assets/decision-evidence.json").read_text())
    evidence = {p["url"]: {s["anchor"]: s["paragraphs"] for s in p["sections"]} for p in corpus["pages"]}
    priorities = coverage["next"]
    candidates = set(verified) | {r for r, p in coverage["routes"].items()
                                  if p["verified"] is True and p["status"] == "reviewed"}
    pages = []
    skipped = Counter()
    for path in sorted(candidates, key=lambda r: (priorities.index(r) if r in priorities else len(priorities), r)):
        if route and path != route:
            continue
        if path not in mapping["pages"]:
            skipped["unmapped"] += 1
            continue
        owner = mapping["pages"][path]["source"]
        fm, _, error = parse_frontmatter(root / owner)
        if error:
            raise ValueError(f"Invalid front matter in {owner}")
        if fm.get("sitemap") is False or "noindex" in str(fm.get("robots", "")).lower():
            skipped["excluded"] += 1
            continue
        url = desk.ORIGIN + path
        src = (site / path.strip("/") / "index.html").resolve()
        if not src.is_relative_to(site.resolve()) or not src.is_file():
            raise ValueError(f"Check built file for {path}")
        lab = coverage["routes"].get(path, {})
        example = fm.get("study_example")
        source = None
        if example:
            if owner.endswith(".html") and verified.get(path, {}).get("study_anchor") != example["anchor"]:
                raise ValueError(f"Check study source and verified inventory for {path}")
            source = example.get("citation")
            if example.get("registry"):
                matches = [s["url"] for s in coverage["registers"].get(example["registry"], [])
                           if s["id"] == example["source"] and s["status"] == "source_verified"
                           and s["release"] and s["verified_at"]]
                if len(matches) != 1 or source:
                    raise ValueError(f"Expected one scoped source for {path}")
                source = matches[0]
        rows = inspect(src.read_text(), url, evidence.get(url, {}), example, source, lab.get("review", []))
        if rows is None:
            skipped["other_schema"] += 1
            continue
        pages.append(dict(route=path, file=owner, in_inventory=path in verified, in_desk=url in evidence,
                          question=(lab.get("core") or {}).get("assessment_question"),
                          mechanisms=[m["id"] for m in site_review.mechanisms(lab)] if lab else [],
                          blocks=rows))
    if not pages:
        raise ValueError("No matching reviewed article. Check the route, build, review status and schema.")
    return dict(schema=1, skipped=dict(skipped), articles=pages)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("route", nargs="?", help="Exact article path or Enterprise Context slug")
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--outside-inventory", action="store_true", help="Only print articles missing from the verified inventory")
    parser.add_argument("--action", choices=sorted(site_review.coverage.ACTIONS), help="Filter the terminal shortlist")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("Use a positive limit.")
    route = urlsplit(args.route).path.rstrip("/") + "/" if args.route else None
    if route and not route.startswith("/"):
        route = site_review.HUB + route
    result = scan(site_review.ROOT, site_map.load_map(), site_review.inventory(), route)
    dest = site_review.REPORTS / ("study-route.json" if route else "study.json")
    dest.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    pages = result["articles"]
    print(len(pages), "article" if len(pages) == 1 else "articles", "·", sum(p["in_desk"] for p in pages), "with Ask passages ·",
          sum(not p["in_inventory"] for p in pages), "outside the verified inventory")
    print(dest.relative_to(site_review.ROOT))
    shown = 0
    for page in pages:
        if args.outside_inventory and page["in_inventory"]:
            continue
        if route:
            print(page["file"], page["question"] or "")
        if args.outside_inventory and not args.action:
            print(page["route"], page["file"])
            shown += 1
            if shown == args.limit:
                return
            continue
        for row in sorted(page["blocks"], key=lambda b: not b["review"]):
            actions = {r["action"] for r in row["review"]} or {row["suggestion"]}
            if args.action and args.action not in actions:
                continue
            if not args.action and not route and actions == {"KEEP"}:
                continue
            print(page["route"] + "#" + row["anchor"], row["heading"])
            if row["review"]:
                for review in row["review"]:
                    print(" ", review["action"], review["reason"])
            else:
                print(" ", row["suggestion"], row["check"])
            shown += 1
            if shown == args.limit:
                return
            if not route:
                break


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
