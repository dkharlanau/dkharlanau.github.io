#!/usr/bin/env python3
"""Read-only editorial change-impact analysis over the existing Markdown inventory."""

import argparse
from collections import defaultdict, deque
import json
from pathlib import Path
from urllib.parse import urlsplit

SCHEMA = "dkharlanau.markdown_clusters"
ORIGIN = "dkharlanau.github.io"
NOTE = "Related links indicate navigation, not factual support or proven dependencies."


def route(value):
    """Normalize same-site page routes; ignore query and fragment."""
    if not isinstance(value, str) or not value or value != value.strip():
        return None
    try:
        parts = urlsplit(value)
    except ValueError:
        return None
    if parts.scheme or parts.netloc:
        if parts.scheme != "https" or parts.netloc != ORIGIN:
            return None
    if not parts.path.startswith("/") or parts.path.startswith("//"):
        return None
    return parts.path.rstrip("/") or "/"


class KnowledgeGraph:
    """Projection only: inventory and existing review policy remain authoritative."""

    def __init__(self, inventory):
        if inventory.get("schema") != SCHEMA or not isinstance(inventory.get("entries"), list):
            raise ValueError("Expected the existing Markdown cluster inventory")
        candidates = defaultdict(list)
        self.deferred = 0
        for entry in inventory["entries"]:
            key = route(entry.get("canonical_url"))
            if key is None:
                self.deferred += 1
                continue
            candidates[key].append(entry)
        self.duplicates = {
            key: sorted(e["source_file"] for e in entries)
            for key, entries in sorted(candidates.items()) if len(entries) > 1
        }
        self.nodes = {key: entries[0] for key, entries in candidates.items()
                      if len(entries) == 1}
        self.paths = defaultdict(list)
        for key, entry in self.nodes.items():
            self.paths[entry["source_file"]].append(key)
        self.incoming = defaultdict(set)
        self.outgoing = defaultdict(set)
        self.unresolved = []
        self.out_of_scope = 0
        self.malformed = []
        for key, entry in sorted(self.nodes.items()):
            links = entry.get("related_urls") or []
            if not isinstance(links, list):
                self.malformed.append(key)
                continue
            for link in links:
                target = route(link)
                if target is None:
                    # External or unsupported target forms are not graph edges.
                    self.out_of_scope += 1
                    continue
                if target not in self.nodes:
                    self.unresolved.append((key, target))
                    continue
                self.outgoing[key].add(target)
                self.incoming[target].add(key)
        self.unresolved = sorted(set(self.unresolved))

    def describe(self, key):
        entry = self.nodes[key]
        return {
            "route": key,
            "source_file": entry["source_file"],
            "status": entry.get("status", ""),
            "reviewed_retrieval_eligible": (
                entry.get("readiness", {}).get("reviewed_retrieval_eligible") is True
            ),
        }

    def resolve(self, value):
        key = route(value)
        if key in self.duplicates:
            raise ValueError("Ambiguous canonical route: " + key)
        if key in self.nodes:
            return key
        matches = self.paths.get(value, [])
        if len(matches) == 1:
            return matches[0]
        raise ValueError("Source or route not uniquely present in the Markdown inventory")

    def impact(self, value, depth=2, limit=30):
        if not 1 <= depth <= 5 or not 1 <= limit <= 200:
            raise ValueError("Depth must be 1–5; limit must be 1–200")
        root = self.resolve(value)
        visited = {root}
        queue = deque([(root, [root])])
        results = []
        while queue:
            key, chain = queue.popleft()
            if len(chain) - 1 >= depth:
                continue
            for source in sorted(self.incoming[key]):
                if source in visited:
                    continue
                visited.add(source)
                next_chain = [source] + chain
                results.append({**self.describe(source), "distance": len(chain),
                                "link_chain": next_chain})
                queue.append((source, next_chain))
        return {
            "operation": "impact", "meaning": NOTE,
            "target": self.describe(root), "depth": depth,
            "candidate_count": len(results),
            "truncated": len(results) > limit,
            "candidates": results[:limit],
            "direct_outgoing": sorted(self.outgoing[root])[:limit],
            "direct_outgoing_count": len(self.outgoing[root]),
        }

    def check(self, limit=30):
        if not 1 <= limit <= 200:
            raise ValueError("Limit must be 1–200")
        isolated = sorted(key for key in self.nodes
                          if not (self.incoming[key] or self.outgoing[key]))
        review_boundary = sorted((source, target)
            for source, targets in self.outgoing.items() for target in targets
            if self.describe(source)["reviewed_retrieval_eligible"]
            and not self.describe(target)["reviewed_retrieval_eligible"])
        return {
            "operation": "check", "meaning": NOTE,
            "advisory_only": True,
            "coverage": {
                "unique_routes": len(self.nodes),
                "deferred_entries": self.deferred,
                "resolved_edges": sum(map(len, self.outgoing.values())),
                "duplicate_routes": len(self.duplicates),
                "unresolved_edges": len(self.unresolved),
                "unsupported_target_forms": self.out_of_scope,
                "malformed_related_fields": len(self.malformed),
                "isolated_routes": len(isolated),
                "review_boundary_edges": len(review_boundary),
            },
            "samples": {
                "duplicates": dict(list(self.duplicates.items())[:limit]),
                "unresolved": self.unresolved[:limit],
                "malformed": self.malformed[:limit],
                "isolated": isolated[:limit],
                "review_boundary": review_boundary[:limit],
            },
            "caveat": "Unresolved targets may be valid HTML or non-Markdown routes. "
                      "Isolation and review-boundary links are not publication failures.",
        }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path,
                        help="Read a local inventory snapshot instead of projecting current sources")
    commands = parser.add_subparsers(dest="command", required=True)
    impact = commands.add_parser("impact", help="Find inbound navigation paths")
    impact.add_argument("target")
    impact.add_argument("--depth", type=int, default=2)
    impact.add_argument("--limit", type=int, default=30)
    check = commands.add_parser("check", help="Inspect advisory graph coverage")
    check.add_argument("--limit", type=int, default=30)
    args = parser.parse_args(argv)
    try:
        if args.snapshot:
            inventory = json.loads(args.snapshot.read_text(encoding="utf-8"))
            provenance = {"mode": "snapshot", "generated_at": inventory.get("generated_at"),
                          "warning": "Snapshot may not match current source files."}
        else:
            # Reuse discovery, route construction and review policy. check_mode
            # produces the same inventory in memory without touching exports.
            try:
                from scripts.generate_atlas_artifacts import generate_markdown_clusters
            except ModuleNotFoundError as exc:
                if exc.name != "scripts":
                    raise
                from generate_atlas_artifacts import generate_markdown_clusters
            inventory = generate_markdown_clusters({}, check_mode=True)
            provenance = {"mode": "current_source_projection",
                          "generator": inventory.get("source")}
        graph = KnowledgeGraph(inventory)
        result = (graph.impact(args.target, args.depth, args.limit)
                  if args.command == "impact" else graph.check(args.limit))
        print(json.dumps({"provenance": provenance, **result}, indent=2, ensure_ascii=False))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
