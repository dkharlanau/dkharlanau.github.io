#!/usr/bin/env python3
"""Replay the documentation lab's follow-up without changing the published benchmark.

Install scripts/requirements-documentation-research.txt and run
python3 scripts/compare_retrieval_candidates.py --check
from the repository root. Without --check the script prints JSON to stdout.
"""
import argparse
import json
import re
from pathlib import Path

import documentation_benchmark as benchmark

OUTPUT = Path(__file__).resolve().parents[1] / "_data" / "retrieval_candidates.json"
MODE = "task_bundle"


def follow_references(ranking, records):
    """Promote known IDs mentioned in the first hit's facts, one hop only."""
    first = ranking[0]
    mentions = (
        key
        for fact in records[first]["facts"]
        for key in re.findall(r"[A-Z0-9-]+", fact["text"])
        if key in records
    )
    return list(dict.fromkeys([first, *mentions, *ranking]))


def compare():
    count, info = benchmark.make_counter("cl100k_base")
    if info["package_version"] != "0.14.0":
        raise ValueError("Use tiktoken 0.14.0 to compare with the original measurements.")
    corpus = benchmark.read_json(benchmark.DATA / "corpus.json")["records"]
    records = {r["id"]: r for r in corpus}
    tasks = benchmark.read_json(benchmark.DATA / "tasks.json")["tasks"]
    published = benchmark.read_json(benchmark.DATA / "results.json")
    baseline = {(row["task_id"], row["budget"]): row for row in published["per_task_budgets"]
                if row["mode"] == MODE}
    results = []
    changed = []
    for task in tasks:
        ranked = benchmark.rank_records(task["query"], corpus)
        linked = follow_references(ranked, records)
        if linked[:3] != ranked[:3]:
            changed.append(task["id"])
        for budget in (256, 512, 1024):
            for method, order, limit in (("Top three", ranked, 3), ("Follow references", linked, 3),
                                         ("Top four", ranked, 4)):
                blocks = benchmark.pack_records(order, records, MODE, task["kind"], count, budget, top_k=limit)
                score = benchmark.score_blocks(blocks, MODE, task["required_fact_ids"], records)
                observed = dict(score, selected_record_ids=[key for key, _ in blocks],
                                context_units=count(benchmark.wrap_blocks(blocks)))
                if method == "Top three":
                    original = baseline[task["id"], budget]
                    if any(value != original[key] for key, value in observed.items()):
                        raise ValueError(f"Original measurement changed for {task['id']} at {budget}")
                results.append(dict(observed, question=task["id"], budget=budget, method=method))
    rows = []
    for example in (r for r in results if r["question"] == "Q28"):
        group = [r for r in results if (r["budget"], r["method"]) == (example["budget"], example["method"])]
        rows.append(dict(budget=example["budget"], method=example["method"], tokens=example["context_units"],
                         facts=example["retained"], records=example["selected_record_ids"],
                         complete=sum(r["complete"] for r in group)))
    return dict(questions=len(tasks), changed=changed, rows=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = compare()
    if args.check:
        if result != benchmark.read_json(OUTPUT):
            raise SystemExit("Review the new results before updating the lab data.")
        print(f"Reproduced {len(result['rows'])} comparisons across {result['questions']} tasks.")
    else:
        print(json.dumps(result, indent=2))
