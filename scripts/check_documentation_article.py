#!/usr/bin/env python3
"""Invalidate the documentation study when its published figures drift.

This checks the human-authored result tables against the measured artifacts. It
does not rewrite conclusions, classify natural-language claims or approve prose.
"""

from pathlib import Path
import json
import sys


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datasets/documentation-research/v1"


def main() -> int:
    result = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
    tokens = json.loads((DATA / "token-results.json").read_text(encoding="utf-8"))
    article = (ROOT / "research/documentation-as-a-system.md").read_text(encoding="utf-8")
    token_rows = {Path(row["path"]).relative_to("datasets/documentation-research/v1").as_posix(): row
                  for row in tokens["files"]}
    expected = []
    for key, label in (("full_markdown", "Full Markdown"),
                       ("concise_markdown", "Concise Markdown"),
                       ("contract_json", "Compact JSON")):
        row = result["representations"][key]
        count = token_rows[row["file"]]
        if count["sha256"] != row["sha256"]:
            raise ValueError(f"Token and benchmark inputs differ: {row['file']}")
        facts = row["critical_declared_facts"]
        expected.append(
            f"| {label} | {row['utf8_bytes']:,} | {count['tokens']['cl100k_base']:,} | "
            f"{count['tokens']['o200k_base']:,} | {facts['retained']} / {facts['expected']} |"
        )
    for key, label in (("checksum", "Checksum"), ("structured", "Structured diff"), ("hybrid", "Hybrid")):
        row = result["change_detection"]["detectors"][key]
        expected.append(
            f"| {label} | {row['true_positive']} | {row['false_negative']} | "
            f"{row['false_positive']} | {row['review_candidates']} |"
        )
    counts = result["counts"]
    expected.extend([
        f"**{counts['contracts']} invented contracts in four domains**",
        f"**{counts['scenarios']} reference scenarios, eight context-selection tasks and {counts['changes']} source-change events**",
        f"**{counts['scenarios']} of {counts['scenarios']} scenarios per representation**",
        f"**{result['change_detection']['required_reviews']} require review for the target record and {result['change_detection']['no_review_required']} do not**",
        f"**tiktoken {tokens['tokenizer']['version']}**",
        f"**{token_rows['representations/tasks/T01.md']['tokens']['cl100k_base']:,} `cl100k_base` tokens**",
    ])
    missing = [text for text in expected if text not in article]
    if counts["domains"] != 4 or counts["context_tasks"] != 8:
        missing.append("The corpus design changed; review the stated domain and task counts.")
    if missing:
        print("Published figures need review against the measured artifacts:", file=sys.stderr)
        for item in missing:
            print(f"- {item}", file=sys.stderr)
        return 1
    print("Published result tables and corpus counts match the measured artifacts. Prose still requires editorial review.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
