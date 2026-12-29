#!/usr/bin/env python3
"""Find Labs evidence, check articles and inspect a local production build. No publishing."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit

if __package__:
    from . import audit_article_coverage as coverage
else:
    import audit_article_coverage as coverage

ROOT = coverage.ROOT
REPORTS = ROOT / "reports/local-review"
HUB = "/labs/enterprise-context/"
ARTICLES = ("sales-order", "pricing")


def inputs(root):
    # The cache contains an inventory only. Include content, joins and the
    # implementation reading them. Git HEAD alone misses unsaved-to-Git changes.
    for name in ("scripts/audit_article_coverage.py", "scripts/site_review.py",
                 "scripts/knowledge_publication_loop.py", "scripts/ai_search_trust_loop.py",
                 "scripts/generate_assessment_reasoning_coverage.py",
                 "scripts/article-engine/coverage-review.json", "ai/career-factory.json",
                 "_data/labs/source_bindings.yml", "labs/assessment/data/core-study-contract.json",
                 "labs/assessment/data/case-sets.json"):
        yield root / name
    for path in sorted((root / "labs").rglob("*")):
        if path.suffix in (".html", ".md", ".jsonl") and path.is_file():
            yield path
    for folder in ("sources", "graphs", "processes"):
        for path in sorted((root / "_data/labs/enterprise_context" / folder).glob("*")):
            if path.suffix in (".json", ".yaml", ".yml") and path.is_file():
                yield path


def fingerprint(root):
    key = hashlib.sha256()
    for path in inputs(root):
        key.update(path.relative_to(root).as_posix().encode() + b"\0")
        key.update(hashlib.sha256(path.read_bytes()).digest())
    return key.hexdigest()


def inventory(refresh=False):
    REPORTS.mkdir(parents=True, exist_ok=True)
    cache = REPORTS / "coverage.json"
    signature = fingerprint(ROOT)
    if not refresh and cache.is_file():
        try:
            saved = json.loads(cache.read_text(encoding="utf-8"))
            if saved["signature"] == signature and saved["data"]["schema"] == 1:
                return saved["data"]
        except (ValueError, KeyError, TypeError):
            pass
    coverage.register.cache_clear()
    data = coverage.audit()
    if signature != fingerprint(ROOT):
        raise ValueError("Audit inputs changed during collection. Run again.")
    with tempfile.NamedTemporaryFile(mode="w", dir=REPORTS, encoding="utf-8", delete=False) as f:
        json.dump({"signature": signature, "data": data}, f, default=str, ensure_ascii=False)
    os.replace(f.name, cache)
    return data


def route_for(value, report):
    route = urlsplit(value).path
    if not route.startswith("/"):
        route = HUB + route
    route = route.rstrip("/") + "/"
    if route not in report["routes"]:
        raise ValueError("Unknown Labs route. Use find with a title, ID or skill.")
    return route


def mechanisms(page):
    return [s for m in page["models"] for s in m["mechanisms"]]


def find(report, query, limit):
    terms = query.casefold().split()
    if not terms:
        raise ValueError("Supply a search term")
    for route, page in sorted(report["routes"].items()):
        text = " ".join(str(x) for x in [route, page["title"], *page["skills"],
                        *(s.get(k) for s in mechanisms(page) for k in ("id", "title"))]).casefold()
        if all(t in text for t in terms):
            yield f"{route}  {page['title']}"
            limit -= 1
            if not limit:
                return


def brief(report, route, step=None):
    page = report["routes"][route]
    steps = mechanisms(page)
    selected = [s for s in steps if s["id"] == step] if step else []
    if step and len(selected) != 1:
        raise ValueError("Expected one matching mechanism. Check the IDs in the route brief.")
    ids = set(selected[0].get("source_refs") or []) if selected else set()
    rows = [r for k in page["registers"] for r in report["registers"][k] if r["id"] in ids]
    result = {k: page[k] for k in ("file", "status", "verified", "skills", "components", "gaps", "review")}
    result.update(route=route, interview=(page["core"] or {}).get("assessment_question"),
                  cases=[c["id"] for c in page["cases"]], registers=page["registers"],
                  models=[{k: m[k] for k in ("key", "status", "examples")} for m in page["models"]])
    if step:
        result.update(mechanism=selected[0], sources=rows, missing=sorted(ids - {r["id"] for r in rows}))
    else:
        result.update(mechanism_ids=[s["id"] for s in steps], inline_link_count=len(page["inline_urls"]))
    return result


def run(commands):
    """Always execute checks. Keep terminal output small and preserve the first failure."""
    REPORTS.mkdir(parents=True, exist_ok=True)
    logs = Path(tempfile.mkdtemp(prefix="run-", dir=REPORTS))
    print("Logs", os.path.relpath(logs, ROOT), flush=True)
    for name, args in commands:
        with (logs / f"{name}.log").open("w", encoding="utf-8") as out:
            child = subprocess.run(args, cwd=ROOT, stdout=out, stderr=subprocess.STDOUT,
                                   env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        print("FAIL" if child.returncode else "PASS", name, flush=True)
        if child.returncode:
            return child.returncode
    return 0


def checks(name):
    yield "compiler", [sys.executable, "scripts/build_article.py", name, "--check"]
    yield "components", [sys.executable, "scripts/validate_ui_components.py"]
    tests = ["tests/test_pricing_article.py"]
    if name == "sales-order":
        tests.append("tests/test_sales_order_article.py")
    yield "tests", [sys.executable, "-m", "pytest", "-q", *tests]


def visuals(route):
    # Never infer that _site matches the source checkout.
    yield "production", ["bundle", "exec", "jekyll", "build", "--trace"]
    if route == HUB + "sales-order/":
        yield "order", ["node", "tests/sales_order.browser.mjs", "_site", str(REPORTS/"order"), "after"]
        return
    yield "layout", ["node", "scripts/visual_smoke_test.mjs", "--site-dir", "_site",
                     "--local-only", "--routes", route, "--output-dir", str(REPORTS/"visual")]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    modes = p.add_subparsers(dest="command", required=True)
    search = modes.add_parser("find", help="Search local route names, titles, mechanisms and skills")
    search.add_argument("terms", nargs="+")
    search.add_argument("--limit", type=int, choices=range(1, 21), default=6)
    detail = modes.add_parser("brief", help="Show a route or a single mechanism with its references")
    detail.add_argument("route")
    detail.add_argument("--step")
    check = modes.add_parser("check", help="Run targeted source checks and tests without a build")
    check.add_argument("article", choices=ARTICLES)
    visual = modes.add_parser("visual", help="Build locally and run rendered checks")
    visual.add_argument("route")
    for sub in (search, detail, visual):
        sub.add_argument("--refresh", action="store_true", help="Recompute even with matching inputs")
    args = p.parse_args(argv)
    if args.command == "check":
        return run(checks(args.article))
    data = inventory(args.refresh)
    if args.command == "find":
        matches = list(find(data, " ".join(args.terms), args.limit))
        print("\n".join(matches) or "No matching Labs route")
        return 0 if matches else 1
    route = route_for(args.route, data)
    if args.command == "brief":
        print(json.dumps(brief(data, route, args.step), ensure_ascii=False, indent=2, default=str))
        return 0
    os.environ["JEKYLL_ENV"] = "production"
    return run(visuals(route))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
