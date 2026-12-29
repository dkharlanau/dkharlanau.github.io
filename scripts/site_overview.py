"""Summarize an entire site build from inventories, without exporting article text."""
from __future__ import annotations

import argparse
import csv
import json
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

ORIGIN = "https://dkharlanau.github.io"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def locations(path):
    return [item.findtext("{*}loc") for item in ET.parse(path).getroot().findall("{*}url")]


def read_graph(site, graph):
    html = {file.relative_to(site).as_posix(): file.stat().st_mtime for file in site.rglob("*.html")}
    with graph.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if (not html or not rows or "indexable_inbound_count" not in rows[0]
            or len(rows) != len(html) or {row["page"] for row in rows} != html.keys()
            or max(html.values()) > graph.stat().st_mtime):
        raise ValueError("Stale link graph. Run scripts/audit_internal_links.py on this build.")
    return rows


def page_url(output):
    return ORIGIN + "/" + (output.removesuffix("index.html")
                            if Path(output).name == "index.html" else output)


def section(url):
    parts = urlsplit(url).path.strip("/").split("/")
    return "/" + parts[0] + "/" if len(parts) > 1 or (parts[0] and url.endswith("/")) else "/"


def search_summary(report, indexable):
    if report["site_url"].rstrip("/") != ORIGIN:
        raise ValueError("Search Console property does not match this site")
    pages = [item for item in report["urls"] if item["kind"] == "page"]
    statuses = {item["url"]: item["status"] for item in pages}
    if len(statuses) != len(pages):
        raise ValueError("Duplicate page in inspection report")
    window = report.get("search_analytics", {}).get("windows", {}).get("28d")
    fields = ("start_date", "end_date", "clicks", "impressions", "ctr", "position")
    return {
        "reported_at": report["generated_at"],
        "last_inspection_at": report.get("last_inspection_at"),
        "new_inspections_in_report": report["summary"]["inspected_pages"],
        "current_html_status": Counter(statuses.get(url, "untracked") for url in indexable),
        "outside_current_html": len(statuses.keys() - indexable),
        "sitemap_states": Counter(s["state"] for s in report.get("sitemap_processing", {}).get("sources", [])),
        "property_28d": {key: window[key] for key in fields if key in window} if window else None,
    }


def overview(site, graph, google=None):
    rows = read_graph(site, graph)
    indexable = {page_url(row["page"]) for row in rows if row["noindex"] == "no"}
    listed = locations(site / "sitemap-pages.xml") + locations(site / "sitemap-atlas.xml")
    verification = read_json(site / "ai/verified-pages.json")["entries"]
    reviewed = {item["url"] for item in verification if item["status"] == "reviewed" and item["verified"] is True}
    evidence = read_json(site / "assets/decision-evidence.json")
    quoted = {page["url"] for page in evidence["pages"]}
    skills = read_json(site / "ai/skill-map.json")
    in_profiles = {key for group in skills["profiles"].values() for key in group}
    in_workflows = {key for flow in skills["workflows"] for key in flow["skills"]}
    available = set(skills["skills"])
    sections = defaultdict(Counter)
    for row in rows:
        url = page_url(row["page"])
        counts = sections[section(url)]
        counts["html"] += 1
        counts["indexable"] += int(url in indexable)
        counts["reviewed_inventory"] += int(url in reviewed)
        counts["with_passages"] += int(url in quoted)
        counts["broken_links"] += int(row["broken_count"])
        in_scope = url in indexable and row["page"] != "index.html"
        counts["no_inbound"] += int(in_scope and int(row["inbound_count"]) == 0)
        counts["single_inbound"] += int(in_scope and int(row["inbound_count"]) == 1)
        counts["only_noindex_inbound"] += int(in_scope and int(row["inbound_count"]) > 0
                                             and int(row["indexable_inbound_count"]) == 0)
    totals = Counter()
    for counts in sections.values():
        totals.update(counts)
    return {
        "site": ORIGIN,
        "graph_built_at": datetime.fromtimestamp(graph.stat().st_mtime, timezone.utc).isoformat(),
        "totals": totals,
        "sections": dict(sorted(sections.items())),
        "data_urls": len(locations(site / "sitemap-data.xml")),
        "agent_resources": {
            "skills": len(available),
            "profiles": len(skills["profiles"]),
            "workflows": len(skills["workflows"]),
            "guided_decisions": len(evidence["decisions"]),
            "skills_in_profiles": len(in_profiles & available),
            "skills_in_workflows": len(in_workflows & available),
            "standalone_skills": sorted(available - in_profiles - in_workflows),
        },
        "exceptions": {
            "indexable_missing_from_html_sitemaps": len(indexable - set(listed)),
            "listed_outside_indexable": len(set(listed) - indexable),
            "duplicate_html_listings": len(listed) - len(set(listed)),
            "duplicate_or_ineligible_inventory_entries": len(verification) - len(reviewed),
            "reviewed_outside_indexable": len(reviewed - indexable),
            "passage_pages_outside_inventory": len(quoted - reviewed),
            "unknown_skill_references": len((in_profiles | in_workflows) - available),
        },
        "search_console": search_summary(google, indexable) if google is not None else None,
    }


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Use a production build and a fresh audit_internal_links.py CSV. "
               "Redirect the JSON to reports/local-review/ for comparison. "
               "Search Console observations may predate the build.",
    )
    parser.add_argument("--site-dir", type=Path, default=Path("_site"))
    parser.add_argument("--graph", type=Path, help="CSV from audit_internal_links.py, default latest local report")
    parser.add_argument("--google-report", type=Path, help="Optional local google-indexing.json")
    args = parser.parse_args()
    graph = args.graph or max(Path("reports/seo").glob("internal-link-graph-*.csv"), default=None)
    if graph is None:
        parser.error("Run python3 scripts/audit_internal_links.py --site-dir _site first")
    try:
        data = overview(args.site_dir, graph, read_json(args.google_report) if args.google_report else None)
    except (OSError, ValueError, ET.ParseError, KeyError) as exc:
        parser.error(str(exc))
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
