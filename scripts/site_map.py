#!/usr/bin/env python3
"""Print a small, local impact report for a URL, repository path, or Git diff."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import NamedTemporaryFile

if __package__:
    from . import content_quality as quality
    from .lib.content_model import parse_frontmatter, make_page
    from . import site_review
else:
    import content_quality as quality
    from lib.content_model import parse_frontmatter, make_page
    import site_review

ROOT = site_review.ROOT
REPORTS = site_review.REPORTS
CACHE = REPORTS / "site-map.json"
INCLUDE = re.compile(r"{%-?\s*include\s+([\w./-]+)")
DATA = re.compile(r"\bsite\.data\.([\w.-]+)")
ASSET = re.compile(r"""(?:href|src)=["'](/assets/[^"'?#\s{}]+)""")
# Ownership pointers lead back to the project's generators. None run in map mode.
GENERATORS = {
    "ai/career-factory.json": ("_data/career/roadmap.yml", "scripts/generate_career_factory.py"),
    "assets/downloads/sap-lead-assessment-master.xlsx": ("ai/career-factory.json", "scripts/generate_sap_lead_assessment_workbook.py"),
    "_data/podcast_resource_index.json": ("_data/podcast_reading_list.json", "scripts/generate_podcast_resource_index.py"),
    "labs/assessment/data/promotion-readiness.json": ("labs/assessment/data/catalog.json", "scripts/audit_assessment_promotion_readiness.py"),
    "labs/assessment/data/evidence-coverage.json": ("labs/assessment/data/promotion-readiness.json", "scripts/generate_assessment_evidence_coverage.py"),
    "ai/skill-map.json": ("agent-skills/skill-index.yml", "agent-skills/exporters/skill_map.py"),
    ".well-known/agent-skills/skill-map.md": ("agent-skills/workflows.yml", "agent-skills/exporters/skill_map.py"),
    ".well-known/agent-skills/index.json": (".well-known/agent-skills/skill-map.md", "agent-skills/exporters/skill_map.py"),
}
CONTROLS = ["/", "/cv/", "/knowledge/", "/labs/enterprise-context/atp/"]


def git_paths(*args):
    raw = subprocess.check_output(["git", *args], cwd=ROOT)
    return {x for x in raw.decode().split("\0") if x}


def changes(base=None):
    # Include tracked edits, staged changes, deleted paths and untracked files.
    ref = "HEAD"
    if base:
        commit = subprocess.check_output(["git", "rev-parse", "--verify", "--end-of-options",
                                          base + "^{commit}"], cwd=ROOT, text=True).strip()
        ref = subprocess.check_output(["git", "merge-base", commit, "HEAD"], cwd=ROOT, text=True).strip()
    return git_paths("diff", "--name-only", "-z", "--no-renames", ref, "--") | git_paths(
        "ls-files", "--others", "--exclude-standard", "-z")


def sources():
    skip = tuple(p.rstrip("/") + "/" for p in quality.load_config()["excluded_paths"])
    for rel in sorted(git_paths("ls-files", "--cached", "--others", "--exclude-standard", "-z")):
        path = ROOT / rel
        if rel.startswith((".", *skip)) or path.is_symlink() or not path.is_file():
            continue
        if path.suffix in (".html", ".md", ".markdown") or rel.startswith("_data/") or rel in (
            "_config.yml", "config/ui-components.json", "config/content-quality.yml", "scripts/site_map.py",
            "scripts/lib/content_model.py", "scripts/content_quality.py"):
            yield path


def rendered():
    # Observe real conditional CSS and JS loads. These are snapshot observations,
    # never evidence that the working source has been rendered since a change.
    site = ROOT / "_site"
    for path in sorted(site.rglob("*.html")):
        if not path.is_symlink() and path.is_file():
            yield path


def signature(files):
    h = hashlib.sha256()
    for p in files:
        h.update(p.relative_to(ROOT).as_posix().encode() + b"\0")
        if p.is_relative_to(ROOT / "_site"):
            # Generated pages are disposable. Use size and nanosecond mtime here.
            st = p.stat()
            h.update(f"{st.st_size}:{st.st_mtime_ns}\0".encode())
        else:
            h.update(hashlib.sha256(p.read_bytes()).digest())
    return h.hexdigest()


def refs(text, data):
    deps = {"_includes/" + m for m in INCLUDE.findall(text)}
    for dotted in DATA.findall(text):
        key = dotted.replace(".", "/")
        while key:
            if key in data:
                deps.add(data[key])
                break
            key = key.rpartition("/")[0]
    return deps


def closure(initial, shared):
    pending, found = list(initial), set()
    while pending:
        item = pending.pop()
        if item not in found:
            found.add(item)
            pending.extend(shared.get(item, []))
    return found


def dataset_owners(path):
    """Track the generator, its editorial input and the downloaded record."""
    # The curated /datasets/ landing page is excluded by --preserve-landing.
    match = re.fullmatch(r"datasets/view/([\w-]+)/([\w.-]+)\.md", path)
    directory = re.fullmatch(r"datasets/([\w-]+)/index\.md", path)
    collection = (directory and (ROOT / path).is_file()
                  and parse_frontmatter(ROOT / path)[0].get("data_catalog_page") is True)
    if not match and not collection and not re.fullmatch(r"datasets/(?:search|types/(?:[\w-]+/)?index)\.md", path):
        return ()
    owners = ("bin/generate_dataset_pages.py", "datasets/manifest.json", "scripts/dataset_reading.json")
    if match:
        owners += (f"datasets/{match[1]}/{match[2]}.json",)
    return owners


def collect(files, built):
    data = {p.relative_to(ROOT/"_data").with_suffix("").as_posix(): p.relative_to(ROOT).as_posix()
            for p in files if p.is_relative_to(ROOT/"_data")}
    shared, pages, errors = {}, {}, []
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        if path.suffix not in (".html", ".md", ".markdown") or rel.startswith(("_data/", "scripts/", "tests/")):
            continue
        fm, body, error = parse_frontmatter(path)
        if error:
            errors.append(rel)
            continue
        if rel.startswith(("_layouts/", "_includes/")):
            deps = refs(path.read_text(encoding="utf-8"), data)
            if fm.get("layout"):
                deps.add("_layouts/" + fm["layout"] + ".html")
            shared[rel] = deps
            continue
        if not fm:
            continue
        page = make_page(ROOT, path, fm, body)
        if not page.permalink:
            continue
        if page.permalink in pages:
            raise ValueError("Check duplicate permalink " + page.permalink)
        deps = refs(body, data)
        deps.update(dataset_owners(rel))
        links = {url for url, _ in quality.extract_links(page)}
        if "page.evidence_urls.first" in body:
            links.update(page.evidence_urls[:1])
        layout = page.frontmatter.get("layout")
        if layout:
            deps.add("_layouts/" + str(layout) + ".html")
        if page.frontmatter.get("article_engine") or page.frontmatter.get("article_segment"):
            slug = page.permalink.rstrip("/").split("/")[-1]
            deps.update({"scripts/article-engine/" + slug + ".json",
                         "scripts/article-engine/reader.js", "scripts/build_article.py"})
            if slug == "sales-order":
                deps.update({"scripts/sales_order_projection.py", "scripts/article-engine/order.js"})
        pages[page.permalink] = dict(source=rel, title=page.title, status=page.status, layout=layout,
                                     deps=deps, links=sorted({url for url in links
                                                            if url.startswith("/") and not url.startswith("//")}))
    affected, incoming, observed = defaultdict(list), defaultdict(list), defaultdict(list)
    for route, page in pages.items():
        page["deps"] = sorted(page["deps"])
        for dep in [page["source"], *page["deps"]]:
            affected[dep].append(route)
        for link in page["links"]:
            if link in pages and route != link:
                incoming[link].append(route)
    for path in built:
        key = "/" + path.relative_to(ROOT/"_site").as_posix()
        if key.endswith("/index.html"):
            key = key[:-len("index.html")]
        for asset in sorted(set(ASSET.findall(path.read_text(encoding="utf-8", errors="replace")))):
            observed[asset.lstrip("/")].append(key)
    components = defaultdict(list)
    for item in json.loads((ROOT/"config/ui-components.json").read_text())["components"]:
        for source in item.get("source_files", []):
            components[source].append(item["id"])
    # Store each shared template once. Resolve its possible consumers at query time.
    return dict(pages=pages, templates={k: sorted(v) for k, v in shared.items()}, source_users=affected, incoming=incoming, rendered_users=observed,
                built_html=len(built), components=components, parse_errors=errors)


def load_map(refresh=False):
    REPORTS.mkdir(parents=True, exist_ok=True)
    files, built = list(sources()), list(rendered())
    key = signature(files + built)
    if CACHE.exists() and not refresh:
        try:
            saved = json.loads(CACHE.read_text(encoding="utf-8"))
            if saved["signature"] == key:
                return saved["map"]
        except (ValueError, KeyError, TypeError):
            pass
    report = collect(files, built)
    if signature([*sources(), *rendered()]) != key:
        raise ValueError("Site inputs changed during scanning. Retry after the build finishes.")
    with NamedTemporaryFile("w", encoding="utf-8", dir=REPORTS, delete=False) as tmp:
        json.dump({"signature": key, "map": report}, tmp, ensure_ascii=False, sort_keys=True)
    Path(tmp.name).replace(CACHE)
    return report


def checks(paths, routes):
    # Only named local commands. No command or argument is taken from the map.
    commands = {"hygiene": [sys.executable, "scripts/check_public_repo.py"]}
    if any(p.startswith(("agent-skills/", ".well-known/agent-skills/", "ai/skill-map")) for p in paths):
        commands["skills"] = [sys.executable, "agent-skills/exporters/validate_agent_skills.py"]
        commands["catalog"] = [sys.executable, "agent-skills/exporters/skill_map.py", "--check"]
    if any(p.startswith(("_includes/", "_layouts/", "assets/", "config/ui-components")) for p in paths):
        commands["ui"] = [sys.executable, "scripts/validate_ui_components.py"]
    if any(p.startswith(("_data/labs/enterprise_context/", "labs/enterprise-context/")) for p in paths):
        commands["graph"] = [sys.executable, "scripts/validate_enterprise_context.py"]
    if any(p.startswith(("_data/career/", "ai/career-factory")) for p in paths):
        commands["career"] = [sys.executable, "scripts/generate_career_factory.py", "--check"]
    if any(p.startswith(("_data/podcast", "scripts/generate_podcast")) for p in paths):
        commands["podcasts"] = [sys.executable, "scripts/generate_podcast_resource_index.py", "--check"]
    if any(p.startswith(("scripts/site_", "scripts/audit_article_coverage", "tests/test_site_review")) for p in paths):
        commands["map-tests"] = [sys.executable, "-m", "pytest", "-q", "tests/test_site_review.py"]
    for name in site_review.ARTICLES:
        if site_review.HUB + name + "/" in routes or any(p.startswith("scripts/article-engine/") for p in paths):
            commands[name] = [sys.executable, "scripts/build_article.py", name, "--check"]
    if any(p.startswith("labs/assessment/data/") for p in paths):
        commands["readiness"] = [sys.executable, "scripts/audit_assessment_promotion_readiness.py", "--check"]
        commands["evidence"] = [sys.executable, "scripts/generate_assessment_evidence_coverage.py", "--check"]
    if any(p.startswith(("datasets/", "bin/generate_dataset_pages.py", "scripts/dataset_reading.json",
                         "scripts/site_warnings.py", "scripts/site_topics.py", "scripts/site_preserve.py")) for p in paths):
        commands["content-tests"] = [sys.executable, "-m", "pytest", "-q", "tests/test_site_warnings.py",
                                     "tests/test_dataset_research_references.py"]
    if routes:
        commands["publication"] = [sys.executable, "scripts/knowledge_publication_loop.py", "--check"]
    return commands


def impact(index, targets):
    files, rendered_routes, consumers, unknown = set(), set(), set(), []
    reverse = defaultdict(set)
    for template, deps in index["templates"].items():
        for dep in deps:
            reverse[dep].add(template)
    inherited, owners = set(), {}
    for target in sorted(targets):
        route = target.split("#")[0].split("?")[0]
        if route in index["pages"]:
            target = index["pages"][route]["source"]
        files.add(target)
        direct = index["source_users"].get(target, [])
        snapshot = index["rendered_users"].get(target, [])
        consumers.update(direct)
        rendered_routes.update(snapshot)
        indirect = closure({target}, reverse) - {target}
        inherited.update(r for t in indirect for r in index["source_users"].get(t, []))
        if target in GENERATORS:
            owners[target] = GENERATORS[target]
        elif dataset := dataset_owners(target):
            owners[target] = (dataset[-1], dataset[0])
        if not direct and not snapshot and not indirect and target not in owners:
            unknown.append(target)
    routes = consumers | rendered_routes
    inherited.difference_update(routes)
    instructions = {"AGENTS.md"}
    for path in files | {index["pages"][r]["source"] for r in routes if r in index["pages"]}:
        if Path(path).is_absolute() or ".." in Path(path).parts:
            continue
        for parent in Path(path).parents:
            f = parent / "AGENTS.md"
            if (ROOT / f).is_file():
                instructions.add(f.as_posix())
    return dict(files=sorted(files), source_routes=sorted(consumers), snapshot_routes=sorted(rendered_routes),
                affected=sorted(routes), conditional=sorted(inherited), unresolved=unknown, instructions=sorted(instructions),
                generated_by=owners,
                controls=[r for r in CONTROLS if r in routes or r in inherited],
                components=sorted({c for p in files for c in index["components"].get(p, [])}))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("targets", nargs="*", help="Repository paths or exact site routes. Defaults to the worktree diff.")
    parser.add_argument("--base", help="Include changes since the merge base of a local Git revision.")
    parser.add_argument("--refresh", action="store_true")
    parser.add_argument("--check", action="store_true", help="Run the suggested focused local checks.")
    args = parser.parse_args(argv)
    targets = set(args.targets)
    if args.base or not targets:
        targets.update(changes(args.base))
    index = load_map(args.refresh)
    print(len(index["pages"]), "source routes ·", index["built_html"], "rendered files ·", CACHE.relative_to(ROOT))
    if index["parse_errors"]:
        print("Unparsed", len(index["parse_errors"]), index["parse_errors"][:3])
    if not targets:
        print("No local changes. Pass a route or path to inspect it.")
        return 0
    plan = impact(index, targets)
    commands = checks(plan["files"], plan["affected"] + plan["conditional"])
    plan["checks"] = list(commands)
    (REPORTS/"impact.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(len(plan["files"]), "files ·", len(plan["source_routes"]), "source routes ·",
          len(plan["snapshot_routes"]), "rendered consumers in the last build")
    if plan["conditional"]:
        print(len(plan["conditional"]), "other potential consumers via shared templates. Confirm with a build.")
    generated = list(plan["generated_by"].items())
    if len(generated) > 6:
        print(len(generated), "generated files. Showing six owners.")
    for output, (source, generator) in generated[:6]:
        print("Generated", output, "←", generator, "· start with", source)
    for key in ("files", "instructions", "components", "affected", "controls", "unresolved", "checks"):
        values = plan[key]
        if values:
            print(key, *values[:6], f"(+{len(values)-6})" if len(values) > 6 else "")
    if len(plan["affected"]) == 1 and plan["affected"][0] in index["pages"]:
        route = plan["affected"][0]
        page = index["pages"][route]
        incoming = index["incoming"].get(route, [])
        print("layout", page["layout"], "·", len(incoming), "incoming source links", *incoming[:3])
        direct = [d for d in page["deps"] if d.startswith(("scripts/", "_data/", "bin/", "datasets/"))]
        if direct:
            print("direct data and authoring files", *direct[:8])
    print("Full plan in reports/local-review/impact.json. Dynamic references may be missing.")
    if not args.check:
        return 0
    code = site_review.run(commands.items())
    return code or (2 if index["parse_errors"] else 0)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
