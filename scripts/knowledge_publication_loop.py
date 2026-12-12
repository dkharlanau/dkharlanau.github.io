#!/usr/bin/env python3
"""Canonical publication loop for reviewed knowledge pages.

This compatibility layer keeps the mature page/sidecar generator while enforcing the
publication contract that should become native over time:

1. provenance resolves from explicit route -> registry bindings as well as Liquid refs;
2. editorial review dates never mutate content modification dates;
3. curated business/architecture relations override similarity-based fallback links.
"""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "scripts" / "ai_search_trust_loop.py"
BINDINGS = ROOT / "_data" / "labs" / "source_bindings.yml"
RELATIONS = ROOT / "_data" / "labs" / "semantic_relations.yml"
SOURCES = ROOT / "_data" / "labs" / "enterprise_context" / "sources"
URL_RE = re.compile(r"https?://[^\s\]\[\)\(<>\"']+")
SOURCE_ASSIGN_RE = re.compile(
    r"site\.data\.labs\.enterprise_context\.sources\.([A-Za-z0-9_]+)"
)
ALLOWED_RELATION_TYPES = {
    "prerequisite", "used_by", "integrates_with", "determined_by", "diagnose_with",
    "compare_with", "deep_dive", "parent_context", "same_domain", "related_topic",
}
LEGACY_RELATION_TYPES = {
    "Parent context": "parent_context",
    "Deep dive": "deep_dive",
    "Integration view": "integrates_with",
    "Diagnose with": "diagnose_with",
    "Same domain": "same_domain",
    "Related topic": "related_topic",
}


def load_yaml(path: Path):
    if not path.exists():
        return None
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def load_data(path: Path):
    if not path.exists():
        return None
    if path.suffix == ".json":
        return json.loads(path.read_text(encoding="utf-8"))
    return load_yaml(path)


def load_base():
    spec = importlib.util.spec_from_file_location("legacy_ai_search_trust_loop", BASE)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {BASE}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def registry_path(name: str) -> Path | None:
    for suffix in (".yml", ".yaml", ".json"):
        candidate = SOURCES / f"{name}{suffix}"
        if candidate.exists():
            return candidate
    return None


def registry_links(names: list[str]) -> list[dict]:
    found: list[dict] = []
    seen: set[str] = set()

    def walk(node, inherited_title=None):
        if isinstance(node, dict):
            title = node.get("title") or node.get("name") or inherited_title
            url = node.get("url") or node.get("href")
            if isinstance(url, str) and url.startswith("http") and url not in seen:
                seen.add(url)
                found.append({"title": str(title or url), "url": url})
            for value in node.values():
                walk(value, title)
        elif isinstance(node, list):
            for value in node:
                walk(value, inherited_title)
        elif isinstance(node, str):
            for url in URL_RE.findall(node):
                url = url.rstrip(".,;:")
                if url not in seen:
                    seen.add(url)
                    found.append({"title": str(inherited_title or url), "url": url})

    for name in names:
        path = registry_path(name)
        if not path:
            raise RuntimeError(f"Unknown source registry: {name}")
        walk(load_data(path), name.replace("_", " ").title())
    return found[:12]


def selected_source_links(names: list[str], source_ids: list[str]) -> list[dict]:
    """Resolve an explicit ordered selection without flattening or a display limit.

    Copy complete source records so sidecars retain access and evidence boundaries.
    Existing frontmatter/JSON-LD consumers project their title and URL as before.
    """
    if not isinstance(source_ids, list) or not source_ids or any(
        not isinstance(ref, str) or not ref.strip() for ref in source_ids
    ):
        raise ValueError("source_ids must be a non-empty list of source ID strings")
    if len(set(source_ids)) != len(source_ids):
        duplicates = sorted({ref for ref in source_ids if source_ids.count(ref) > 1})
        raise ValueError(f"Duplicate IDs in source_ids: {duplicates}")

    available: dict[str, dict] = {}
    owners: dict[str, str] = {}
    for name in names:
        path = registry_path(name)
        if path is None:
            raise ValueError(f"Unknown source registry: {name}")
        document = load_data(path)
        entries = document.get("sources") if isinstance(document, dict) else None
        if not isinstance(entries, list):
            raise ValueError(f"Source registry {name} must contain a sources list")
        for entry in entries:
            ref = entry.get("id") if isinstance(entry, dict) else None
            if not isinstance(ref, str) or not ref.strip():
                raise ValueError(f"Source registry {name} has an entry without a source ID")
            if ref in available:
                raise ValueError(f"Duplicate source ID {ref} in {owners[ref]} and {name}")
            available[ref] = entry
            owners[ref] = name
    missing = set(source_ids).difference(available)
    if missing:
        raise ValueError(f"Unresolved source_ids: {sorted(missing)}")
    selected = []
    for ref in source_ids:
        entry = available[ref]
        if not isinstance(entry.get("title"), str) or not entry["title"].strip():
            raise ValueError(f"Selected source {ref} has no title")
        if not isinstance(entry.get("url"), str) or not entry["url"].startswith(("https://", "http://")):
            raise ValueError(f"Selected source {ref} has no HTTP(S) URL")
        selected.append({
            key: value.isoformat() if isinstance(value, date) else value
            for key, value in entry.items()
        })
    return selected


def source_links_for_binding(body: str, binding: dict | None = None) -> list[dict]:
    """Keep the legacy path unless a route opts into explicit source IDs."""
    names = set(SOURCE_ASSIGN_RE.findall(body))
    bound = binding if isinstance(binding, dict) else {}
    names.update(str(item) for item in (bound.get("registries") or []))
    if "source_ids" in bound:
        if bound.get("source_graph"):
            raise ValueError("A source binding cannot combine source_ids and source_graph")
        return selected_source_links(sorted(names), bound["source_ids"])
    if bound.get("source_graph"):
        return graph_source_links(bound["source_graph"], sorted(names))
    return registry_links(sorted(names))


def graph_source_links(name: str, registries: list[str]) -> list[dict]:
    """Resolve only the primary references selected in this lesson's technical graph."""
    graph = load_yaml(SOURCES.parent / "graphs" / f"{name}.yml") or {}
    references = graph.get("current_primary_source_refs")
    if not references:
        raise ValueError(f"No primary source references for graph {name}")
    available = {}
    for registry in registries:
        path = registry_path(registry)
        if path is None:
            raise ValueError(f"Unknown source registry: {registry}")
        for entry in load_data(path)["sources"]:
            available[entry["id"]] = entry
    missing = set(references).difference(available)
    if missing:
        raise ValueError(f"Unresolved sources for {name}: {sorted(missing)}")
    return [{"title": available[ref]["title"], "url": available[ref]["url"]} for ref in references]


def canonical_modified(fm: dict):
    return (
        fm.get("significant_lastmod")
        or fm.get("content_updated_at")
        or fm.get("schema_updated_at")
        or fm.get("last_modified_at")
        or fm.get("updated")
        or fm.get("date")
    )


def main() -> int:
    base = load_base()
    binding_doc = load_yaml(BINDINGS) or {}
    route_bindings = binding_doc.get("routes", {}) if isinstance(binding_doc, dict) else {}
    relation_doc = load_yaml(RELATIONS) or {}
    curated_relations = relation_doc.get("routes", {}) if isinstance(relation_doc, dict) else {}

    route_by_body: dict[str, str] = {}
    page_meta: dict[str, dict] = {}
    for _path, _text, fm, _raw, body in base.iter_sources():
        route = base.derive_route(_path, fm)
        route_by_body[body] = route
        page_meta[route] = fm

    def extract_source_links(body: str) -> list[dict]:
        route = route_by_body.get(body)
        return source_links_for_binding(body, route_bindings.get(route, {}) if route else {})

    original_links = base.build_semantic_links

    def build_semantic_links(records: list[dict]) -> dict[str, list[dict]]:
        generated = original_links(records)
        titles = {record["route"]: record["title"] for record in records}
        output: dict[str, list[dict]] = {}
        for record in records:
            route = record["route"]
            selected: list[dict] = []
            seen_targets: set[str] = set()
            explicit = curated_relations.get(route, []) or []
            for relation in explicit:
                if not isinstance(relation, dict):
                    raise RuntimeError(f"{route}: semantic relation must be a mapping")
                relation_type = str(relation.get("type") or "").strip()
                target = str(relation.get("to") or "").strip()
                if relation_type not in ALLOWED_RELATION_TYPES:
                    raise RuntimeError(f"{route}: unsupported semantic relation type {relation_type!r}")
                target_fm = page_meta.get(target, {})
                if target in titles:
                    title = titles[target]
                elif target.startswith("/atlas/") and base.is_public_reviewed(target_fm):
                    title = str(target_fm.get("title") or "").strip()
                else:
                    title = ""
                if not title:
                    raise RuntimeError(f"{route}: semantic relation target is not a public knowledge route: {target}")
                if target == route or target in seen_targets:
                    continue
                selected.append({"type": relation_type, "title": title, "url": target})
                seen_targets.add(target)
                if len(selected) >= 6:
                    break
            for relation in generated.get(route, []):
                target = relation.get("url")
                if not target or target in seen_targets:
                    continue
                relation_type = LEGACY_RELATION_TYPES.get(str(relation.get("type")), "related_topic")
                selected.append({"type": relation_type, "title": relation["title"], "url": target})
                seen_targets.add(target)
                if len(selected) >= 6:
                    break
            output[route] = selected
        return output

    original_payload = base.sidecar_payload

    def sidecar_payload(record, relations, sources, readiness, entities):
        payload = original_payload(record, relations, sources, readiness, entities)
        fm = page_meta.get(record["route"], {})
        payload["title"] = fm.get("seo_title") or payload["title"]
        publication = payload.setdefault("publication", {})
        publication["date_published"] = base.iso(fm.get("date_published") or fm.get("date") or fm.get("published"))
        publication["content_updated_at"] = base.iso(fm.get("content_updated_at") or fm.get("last_modified_at") or fm.get("updated"))
        publication["last_reviewed_at"] = base.iso(fm.get("last_reviewed_at") or fm.get("last_reviewed"))
        publication["schema_updated_at"] = base.iso(fm.get("schema_updated_at"))
        publication["significant_lastmod"] = base.iso(canonical_modified(fm))
        publication["last_reviewed"] = publication["last_reviewed_at"]
        publication["last_modified_at"] = publication["significant_lastmod"]
        return payload

    base.extract_source_links = extract_source_links
    base.build_semantic_links = build_semantic_links
    base.align_last_modified = lambda raw, fm: raw
    base.patch_sitemap = lambda text: text
    base.sidecar_payload = sidecar_payload
    return base.main()


if __name__ == "__main__":
    raise SystemExit(main())
