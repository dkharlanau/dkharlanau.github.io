#!/usr/bin/env python3
"""Group the native publication audit locally. Never edit a page or its baseline."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

if __package__:
    from . import content_quality as quality
else:
    import content_quality as quality


ROOT = quality.REPO_ROOT
REPORT = quality.REPORT_DIR / "content-quality.json"
OUTPUT = quality.REPORT_DIR / "local-review" / "warnings.json"
PROTECTED = ("permalink", "canonical_url", "status", "verified", "indexable", "retrieval_eligible")


def snapshot(report, baseline):
    # Use the same fingerprints as check. Filters must never change pass/fail.
    rows = report["findings"]
    warnings = [r for r in rows if r["severity"] == "warning"]
    current = [r for r in warnings if r["fingerprint"] not in baseline]
    errors = [r for r in rows if r["severity"] == "error"]
    pages = {p["source_path"]: p for p in report["pages"]}
    if (report["summary"]["changed_paths"] or
            len(current) != report["summary"]["new_regressions"] or
            len(warnings) != report["summary"]["warnings"] or
            len(errors) != report["summary"]["hard_blockers"] or
            len(pages) != report["provenance"]["source_pages"]):
        raise ValueError("Expected a complete, unfiltered audit with the same warning baseline.")
    if not report["provenance"]["built_html_sha256"]:
        raise ValueError("Build the production site and run a rendered audit first.")
    return pages, current, warnings, errors


def group(report, baseline, before=None, historical=False):
    pages, current, warnings, errors = snapshot(report, baseline)
    selected = [r for r in warnings if r["fingerprint"] in baseline] if historical else current
    groups = {}
    for row in selected:
        path = row["source_path"]
        page = pages.get(path, {})
        group_key = (row["rule_id"], page.get("content_model", "artifact"), path.split("/")[0])
        groups.setdefault(group_key, []).append(path)
    summary = {
        "generated_at": report["generated_at"], "provenance": report["provenance"],
        "historical": len(warnings) - len(current), "outstanding": len(current), "errors": errors,
        "selected": "historical" if historical else "outstanding",
        "affected_files": len({r["source_path"] for r in selected}),
        "groups": [
            dict(rule=key[0], model=key[1], area=key[2], count=len(paths), paths=sorted(set(paths)))
            for key, paths in sorted(groups.items(), key=lambda item: (-len(item[1]), item[0]))
        ],
    }
    if before is not None:
        old, previous, previous_all, _ = snapshot(before, baseline)
        previous_history = [r for r in previous_all if r["fingerprint"] in baseline]
        current_history = [r for r in warnings if r["fingerprint"] in baseline]
        if report["provenance"]["config_sha256"] != before["provenance"]["config_sha256"]:
            raise ValueError("Audit configuration changed. Compare runs under one policy.")
        changed = {}
        for path in sorted(old.keys() & pages.keys()):
            fields = [key for key in PROTECTED if old[path][key] != pages[path][key]]
            if fields:
                changed[path] = fields
        def difference(left, right):
            # Fingerprints need not be unique. Count repeated occurrences separately.
            remaining = Counter(r["fingerprint"] for r in right)
            result = []
            for r in left:
                if remaining[r["fingerprint"]]:
                    remaining[r["fingerprint"]] -= 1
                else:
                    result.append(r)
            return result
        summary["comparison"] = {
            "previous": before["provenance"],
            "historical_resolved": difference(previous_history, current_history),
            "historical_returned": difference(current_history, previous_history),
            "resolved": difference(previous, current), "introduced": difference(current, previous),
            "removed_pages": sorted(old.keys() - pages.keys()), "changed_publication": changed,
            "added_pages": sorted(pages.keys() - old.keys()),
            "changed_models": {p: [old[p]["content_model"], pages[p]["content_model"]]
                               for p in sorted(old.keys() & pages.keys())
                               if old[p]["content_model"] != pages[p]["content_model"]},
        }
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Run the native audit on an existing production build")
    parser.add_argument("--before", type=Path, help="Compare with a saved content-quality.json")
    parser.add_argument("--historical", action="store_true", help="List baseline groups without changing the gate")
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--strict", action="store_true", help="Fail on any historical warning, even if baselined")
    args = parser.parse_args(argv)
    if args.limit < 1:
        parser.error("--limit must be positive")
    try:
        baseline = set(json.loads((ROOT / "config/content-quality-baseline.json").read_text())["items"])
        before = json.loads(args.before.read_text()) if args.before else None
        if args.refresh:
            if not (ROOT / "_site/index.html").is_file():
                raise ValueError("Missing production build at _site/index.html")
            report = quality.run_audit(ROOT / "_site")
            if args.before and args.before.resolve() == REPORT.resolve():
                raise ValueError("Copy the earlier audit outside reports/content-quality.json before refreshing.")
            quality.write_reports(report)
        else:
            report = json.loads(REPORT.read_text())
        result = group(report, baseline, before, args.historical)
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    except (KeyError, TypeError, OSError, ValueError) as exc:
        parser.error(f"Cannot compare audits ({exc}). Run scripts/site warnings --refresh after building.")
    print(f"Audit {result['generated_at']} · {len(result['errors'])} blockers · "
          f"{result['outstanding']} outstanding · {result['historical']} historical")
    failed = bool(result["errors"] or result["outstanding"] or (args.strict and result["historical"]))
    if "comparison" in result:
        diff = result["comparison"]
        print(" · ".join(f"{len(diff[k])} {k.replace('_', ' ')}" for k in
                        ("resolved", "introduced", "historical_resolved", "historical_returned",
                         "removed_pages", "changed_publication", "added_pages", "changed_models")))
        failed |= bool(diff["removed_pages"] or diff["changed_publication"])
    print(f"{result['selected']} · {result['affected_files']} files · {len(result['groups'])} groups")
    for row in result["groups"][:args.limit]:
        print(f"{row['count']:4} {row['rule']} {row['model']} · {row['paths'][0]}")
    print("Details in reports/local-review/warnings.json")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
