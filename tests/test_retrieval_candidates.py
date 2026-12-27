"""Contracts for the follow-up. Exact token counts are replayed with the pinned tokenizer."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from compare_retrieval_candidates import follow_references, OUTPUT
from documentation_benchmark import DATA, rank_records


def test_promote_exact_known_references_once_in_order_without_following_chains():
    records = {key: {"facts": [{"text": text}]} for key, text in {
        "A": "See B-2, then B-2 or C. Ignore UNKNOWN and A.",
        "B": "", "C": "", "B-2": "See D.", "D": "",
    }.items()}
    ranked = ["A", "B", "C", "D", "B-2"]
    assert follow_references(ranked, records) == ["A", "B-2", "C", "B", "D"]
    assert ranked[1] == "B"


def test_worked_case_uses_the_actual_candidate_order_and_published_control():
    tasks = json.loads((DATA / "tasks.json").read_text())["tasks"]
    records = json.loads((DATA / "corpus.json").read_text())["records"]
    by_id = {r["id"]: r for r in records}
    rankings = {task["id"]: rank_records(task["query"], records) for task in tasks}
    rows = json.loads(OUTPUT.read_text())
    assert len(tasks) == rows["questions"] == 42
    assert rows["changed"] == [k for k, v in rankings.items() if follow_references(v, by_id)[:3] != v[:3]]
    assert rankings["Q28"][:4] == ["SUP-COMM", "DAT-BACK", "DAT-QUAL", "SUP-P1"]
    assert follow_references(rankings["Q28"], by_id)[:2] == ["SUP-COMM", "SUP-P1"]
    original = json.loads((DATA / "results.json").read_text())
    keyed = {(row["method"], row["budget"]): row for row in rows["rows"]}
    assert len(keyed) == len(rows["rows"]) == 9
    for budget in (256, 512, 1024):
        control = keyed["Top three", budget]
        assert control["complete"] == original["budget_results"][str(budget)]["task_bundle"]["complete_tasks"]
        assert control["facts"] == 2
        assert keyed["Follow references", budget]["facts"] == 3
        assert keyed["Top four", budget]["facts"] == (2 if budget == 256 else 3)
    assert keyed["Follow references", 256]["tokens"] == 255
    assert keyed["Top three", 512]["tokens"] == keyed["Top three", 1024]["tokens"] == 372
