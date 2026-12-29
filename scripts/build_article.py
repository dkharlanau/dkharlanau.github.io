#!/usr/bin/env python3
"""Render a reviewed Enterprise Context article into its existing Jekyll page.

The source registry owns URLs and release scopes. The graph owns stage identity.
Only the marked block is replaced. Front matter remains with the publication loop.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess

import yaml

if __package__:
    from .sales_order_projection import project
else:
    from sales_order_projection import project

ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "scripts/article-engine"
DATA = ROOT / "_data/labs/enterprise_context"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_article(name):
    require(re.fullmatch(r"[a-z][a-z0-9-]*", name), "Use an article ID")
    page = json.loads((ENGINE / f"{name}.json").read_text(encoding="utf-8"))
    require(page["id"] == name, "Article ID and filename differ")
    require(page["url"] == f"/labs/enterprise-context/{name}/", "Unexpected route")
    register = "sales_order_determinations" if name == "sales-order" else name
    records = yaml.safe_load((DATA / f"sources/{register}.yml").read_text(encoding="utf-8"))["sources"]
    registry = {record["id"]: record for record in records}
    require(len(registry) == len(records), "Duplicate source in the register")
    if name == "sales-order":
        require(page.get("segment") == "sales-order", "Unknown segment")
        graph = yaml.safe_load((DATA / "graphs/sales_order.yml").read_text(encoding="utf-8"))
        return {**page, **project(graph, registry)}
    for key, source_id in page["sources"].items():
        require(key.isdigit() and int(key) > 0, "Use positive source numbers")
        require(source_id in registry, f"Unknown reference {source_id}")
        record = registry[source_id]
        require(record.get("status") == "source_verified", f"Review source {source_id}")
        page["sources"][key] = {k: record[k] for k in ("id", "title", "url", "release_scope")}
    if name == "pricing":
        graph = yaml.safe_load((DATA / "graphs/pricing.yml").read_text(encoding="utf-8"))
        page["stages"] = [{key: s[key] for key in ("id", "order")} for s in graph["pricing_pipeline"]]
        rows = graph["copy_and_repricing_model"]["pricing_types"]
        require([r["code"] for r in rows] == list("ABCDEFGH"), "Check the billing type register")
        for section in page["sections"]:
            for block in section["blocks"]:
                if block[0] == "detail" and block[1] == "pricing-types":
                    pos = block[3].index(["billing-types"])
                    block[3][pos] = [
                        "table", "Standard billing pricing types",
                        ["Type", "Treatment of pricing elements"],
                        [[row["code"], row["behavior"]] for row in rows],
                    ]
    return page


def build(name, check=False):
    page = load_article(name)
    path = ROOT / page["url"].strip("/") / "index.html"
    before = path.read_text(encoding="utf-8")
    fm = yaml.safe_load(before.split("---\n", 2)[1])
    if page.get("segment"):
        require(fm.get("article_segment") is True and not fm.get("article_engine"), "Enable only article_segment")
    else:
        require(fm.get("article_engine") is True, "Enable article_engine on this page")
    for key in ("title", "description", "permalink"):
        require(fm[key] == page["url" if key == "permalink" else key], f"Check {key} in front matter")
    start, end = [f"<!-- article-engine:{name}:{x} -->" for x in ("start", "end")]
    require(before.count(start) == before.count(end) == 1 and before.index(start) < before.index(end),
            "Expected one ordered pair of article markers")
    html = subprocess.run(
        ["node", str(ENGINE / "reader.js")], input=json.dumps(page), text=True,
        stdout=subprocess.PIPE, check=True, encoding="utf-8",
    ).stdout
    after = before.split(start)[0] + start + "\n" + html.strip() + "\n" + end + before.split(end)[1]
    if check:
        require(after == before, f"Stale article. Run python3 scripts/build_article.py {name}")
    elif before != after:
        path.write_text(after, encoding="utf-8")
    print(f"{name} · {len(page.get('sections', [page]))} section(s) · {len(page['sources'])} references")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("article", nargs="?", default="pricing")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    build(args.article, args.check)
