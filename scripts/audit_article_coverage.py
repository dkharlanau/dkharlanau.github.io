#!/usr/bin/env python3
"""Read-only Labs inventory. See article-engine/ARCHITECTURE.md for scope and schema."""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import argparse
import json
import re

if __package__:
    from . import knowledge_publication_loop as publication
    from .generate_assessment_reasoning_coverage import all_cases
else:
    import knowledge_publication_loop as publication
    from generate_assessment_reasoning_coverage import all_cases

ROOT = publication.ROOT
EC = ROOT / "_data/labs/enterprise_context"
REVIEW = ROOT / "scripts/article-engine/coverage-review.json"
ACTIONS = {"KEEP", "COMPRESS", "VISUALIZE", "CONNECT", "INTERACT", "REFERENCE", "VERIFY"}
BINDING = re.compile(r"site\.data\.labs\.enterprise_context\.(graphs|processes)\.([\w-]+)")
LINK = re.compile(r'''(?:\bhref=["']|\]\()(/labs/[\w./-]+)''')
ANCHOR = re.compile(r'''\sid=["']([a-zA-Z][\w-]*)["']''')
COMPONENTS = {
    "disclosure": r"<details\b", "form": r"<form\b", "control": r"<(?:input|button|select)\b",
    "study_table": r"<table\b", "diagram": r"<svg\b", "rail": r"\becg-rail\b",
    "lane_flow": r"include labs/semantic-lane-flow", "solution_choice": r"include labs/solution-choice",
    "solution_architecture": r"include labs/solution-architecture", "process_map": r"\batlas-process-map\b",
    "article_figure": r'class="dkv\b', "order_trace": r'class="dk-order"', "pricing_trace": r'class="dk-trace\b',
    "question": r'class="ir-question\b',
}


def objects(data):
    if isinstance(data, dict):
        yield data
        for v in data.values():
            yield from objects(v)
    elif isinstance(data, list):
        for v in data:
            yield from objects(v)


def source_rows(name, data):
    """Keep register declarations separate from web namespace and editorial status."""
    for r in objects(data):
        url = r.get("url") or r.get("href")
        if not isinstance(url, str) or not url.startswith(("http://", "https://")):
            continue
        ns = re.match(r"https://help\.sap\.com/docs/([^/]+)/", url)
        yield dict(registry=name, id=r.get("id"), url=url, status=r.get("status"),
                   verified_at=r.get("verified_at"), release=r.get("release_scope"),
                   deployment=r.get("deployment_scope") or r.get("deployment_model"),
                   help_namespace=ns[1] if ns else None)


@lru_cache(None)
def register(name):
    path = publication.registry_path(name)
    return list(source_rows(name, publication.load_data(path))) if path else []


def model_rows(name, model):
    """Project structured mechanisms without guessing that every numbered object is a step."""
    steps = []
    for family in ("determinations", "runtime_pipeline", "pricing_pipeline", "rules",
                   "diagnostic_cases", "configuration_sequence", "precedence_examples", "control_layers"):
        for item in model.get(family) or []:
            if isinstance(item, dict) and item.get("id"):
                steps.append({"family": family, **{k: item.get(k) for k in (
                    "id", "title", "order", "mechanism", "inputs", "output", "priority", "source_refs",
                    "mechanism_refs", "failure_signal", "assessment_hook")}})
    cases = list(model.get("synthetic_cases") or [])
    if model.get("synthetic_case"):
        cases.append(model["synthetic_case"])
    return dict(key=name, id=model.get("id"), status=model.get("status"), verified_at=model.get("verified_at"),
                mechanisms=steps, edges=model.get("causal_edges", []),
                examples=[x.get("id") for x in cases if isinstance(x, dict)],
                drill_ids=[x.get("id") for x in model.get("assessment_drills", []) if isinstance(x, dict)])


def observe(route, fm, body, binding):
    names = set(publication.SOURCE_ASSIGN_RE.findall(body)) | set(binding.get("registries", []))
    keys = set(BINDING.findall(body))
    if binding.get("source_graph"):
        keys.add(("graphs", binding["source_graph"]))
    models, unresolved = [], []
    for folder, key in sorted(keys):
        path = next((p for ext in (".yml", ".yaml", ".json") if (p := EC / folder / (key + ext)).is_file()), None)
        data = publication.load_data(path) if path else None
        if isinstance(data, dict):
            models.append(model_rows(folder + "/" + key, data))
        else:
            unresolved.append(folder + "/" + key)
    return dict(route=route, title=fm.get("title"), status=fm.get("status"), verified=fm.get("verified"),
                layout=fm.get("layout"), registers=sorted(names), models=models, unresolved_models=unresolved,
                cited_urls=sorted({x["url"] for x in fm.get("source_links") or [] if isinstance(x, dict) and x.get("url")}),
                inline_urls=sorted(set(re.findall(r"""(?:\bhref=["']|\]\()(https?://[^"'<>\s)]+)""", body))),
                anchors=sorted(set(ANCHOR.findall(body))), body_links=sorted(set(LINK.findall(body))),
                related=sorted({x["url"] for x in fm.get("semantic_links") or [] if isinstance(x, dict) and x.get("url")}),
                components=[k for k, pattern in COMPONENTS.items() if re.search(pattern, body)])


def gaps(page, refs):
    raw = [s for name in page["registers"] for s in refs[name]]
    verified = {s["id"] for s in raw if s["id"] and s["status"] == "source_verified" and s["verified_at"] and s["release"]}
    steps = [s for model in page["models"] for s in model["mechanisms"]]
    unresolved = sorted({ref for s in steps for ref in (s["source_refs"] or []) if isinstance(ref, str)} - verified)
    return dict(no_scoped_verified_id=not verified, no_parsed_mechanism=not steps,
                unscoped_refs=unresolved, steps_without_refs=[s["id"] for s in steps if not s["source_refs"]],
                no_recognized_figure=not set(page["components"]).intersection(
                    {"diagram", "rail", "lane_flow", "process_map", "article_figure", "solution_architecture", "order_trace"}),
                no_direct_practice=not (page["core"] or page["cases"] or page["incoming_practice"]))


def attach_review(pages, review):
    targets = [review["pilot"], *review["next"]]
    if len(set(targets)) != len(targets) or any(r not in pages for r in targets):
        raise ValueError("Invalid review target")
    for slug, anchor, action, why in review["decisions"]:
        route = f"/labs/enterprise-context/{slug}/"
        if route not in targets or anchor not in pages[route]["anchors"] or action not in ACTIONS or not why.strip():
            raise ValueError(f"Invalid block review {route}#{anchor} {action}")
        pages[route]["review"].append(dict(anchor=anchor, action=action, reason=why))
    if any(not pages[r]["review"] for r in targets):
        raise ValueError("Missing block review")


def audit():
    base = publication.load_base()
    bindings = publication.load_yaml(publication.BINDINGS)["routes"]
    career = {i["source_file"]: i["skills"] for i in publication.load_data(ROOT/"ai/career-factory.json")["lab_inventory"]}
    core = {i["route"]: i for i in publication.load_data(ROOT/"labs/assessment/data/core-study-contract.json")["routes"]}
    cases = all_cases()
    pages, incoming, refs = {}, defaultdict(set), {}
    for path in sorted((ROOT/"labs").rglob("*")):
        if path.suffix not in (".md", ".html") or not path.is_file():
            continue
        fm, _, body = base.split_frontmatter(path.read_text(encoding="utf-8"))
        if not fm or not fm.get("title") or fm.get("redirect_to"):
            continue
        route = base.derive_route(path, fm)
        if route in pages:
            raise ValueError(f"Duplicate route {route}")
        rel = path.relative_to(ROOT).as_posix()
        p = observe(route, fm, body, bindings.get(route, {}))
        for name in p["registers"]:
            refs[name] = register(name)
        if route.startswith(("/labs/interview-readiness/", "/labs/assessment/")):
            for target in p["body_links"]:
                incoming[target].add(route)
        linked = [dict(id=c["id"], level=c["level"]) for c in cases if route in c["human_refs"]]
        p.update(file=rel, skills=career.get(rel, []), core=core.get(route), cases=linked, review=[])
        pages[route] = p
    interviews = {r: set(p["skills"]) for r, p in pages.items() if r.startswith("/labs/interview-readiness/")}
    for route, p in pages.items():
        p["shared_skill_interviews"] = sorted(r for r, skills in interviews.items()
                                               if r != route and skills.intersection(p["skills"]))
        p["incoming_practice"] = sorted(incoming[route] - {route})
        p["gaps"] = gaps(p, refs)
    review = publication.load_data(REVIEW)
    attach_review(pages, review)
    counts = Counter(p["file"].split("/")[1] if p["file"].count("/") > 1 else "labs-index" for p in pages.values())
    return dict(schema=1, families=counts, registers=refs, routes=pages, pilot=review["pilot"], next=review["next"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    report = audit()
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False, default=str)+"\n", encoding="utf-8")
    print(len(report["routes"]), "routes,", len(report["registers"]), "referenced registers")
