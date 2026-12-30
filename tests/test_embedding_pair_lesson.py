"""Exercise the exact code from the retrieval lesson, not a second implementation."""
import json
import re
import sys
import types
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "labs/ai-ready/video-lessons/retrieval-before-model-upgrade.md"


def load_exercise():
    section = SOURCE.read_text().split("### Keep an embedding migration coherent", 1)[1]
    source = re.search(r"~~~python\n(.*?)\n~~~", section, re.S).group(1)
    module = types.ModuleType("_embedding_pair_lesson")
    sys.modules[module.__name__] = module
    try:
        exec(compile(source, str(SOURCE), "exec"), module.__dict__)
    finally:
        sys.modules.pop(module.__name__, None)
    return module


def test_documented_exercise(capsys):
    load_exercise()
    assert "Nine checks passed" in capsys.readouterr().out


def test_release_requires_exact_membership_revision_and_quality():
    m = load_exercise()
    for notice, invoice, extra, verdict in product(
        (None, "v1", "v2", "v9"), (None, "v2", "v3"),
        (False, True), (False, True, None, 1)
    ):
        rows = {}
        if notice is not None:
            rows["notice"] = (notice, (0, 1))
        if invoice is not None:
            rows["invoice"] = (invoice, (-1, 0))
        if extra:
            rows["withdrawn"] = ("v4", (1, 0))
        expected = notice == "v2" and invoice == "v3" and not extra and verdict is True
        assert m.ready(m.Index("space-2", rows), m.approved, verdict) == expected


def test_query_profile_guard_precedes_ranking():
    m = load_exercise()
    for query_profile, index in product(("space-1", "space-2", "unknown"), (m.old, m.new)):
        query = (1, 0) if query_profile == "space-1" else (0, 1)
        expected = "notice" if index.profile == query_profile else "incompatible"
        assert m.best(query_profile, query, index) == expected
        assert m.best("unknown", (1, 0), m.Index("space-2", {})) == "incompatible"


def test_reading_queue_matches_manuscript():
    data = json.loads((ROOT / "_data/podcast_reading_list.json").read_text())
    rows = [item for g in data["groups"] for item in g["items"]
            if item["url"].endswith("/retrieval-before-model-upgrade/")]
    assert len(rows) == 1 and rows[0]["number"] == 9
    sys.path.insert(0, str(ROOT / "scripts"))
    from audit_podcast_manuscripts import findings, spoken_candidate
    body = SOURCE.read_text().split("\n---\n", 1)[1]
    assert rows[0]["words"] == findings(spoken_candidate(body, rows[0]))["candidate_words_approx"]
