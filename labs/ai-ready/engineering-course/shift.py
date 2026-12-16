"""The same tray at three times. Only the checkpoints and comparisons are real.
OCR, search ranks, policy text, source snapshots and assistant replies are fixtures.
Run with Python 3.10+. No network, model, credentials or third-party packages.
"""
import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

from receiving import POLICY, Scene, run


# The event is trusted. A label reader only offers a candidate transcription.
SCAN = {"scan": "S6", "tray": "T6", "units": 20}
READINGS = [dict(SCAN, units="20"), dict(SCAN, tray="T5"), dict(SCAN)]


def intake(candidate):
    if (type(candidate) is not dict or set(candidate) != set(SCAN)
            or any(type(candidate[k]) is not type(v) for k, v in SCAN.items())):
        return "BAD_SHAPE"
    if candidate != SCAN:
        return "CHECK_LABEL"
    return "LOOK_UP_RECEIPT"


def fuse(rankings, k=60):
    """Reciprocal rank fusion. Each ranked list contains unique passage IDs."""
    scores = {}
    for ranking in rankings:
        for place, key in enumerate(ranking, start=1):
            scores[key] = scores.get(key, 0) + 1 / (k + place)
    return sorted(scores, key=lambda key: (-scores[key], key))


def search(depth=3):
    # The ranking inputs are given. The merge and second pass run here.
    lists = [["D2", "Q2a"], ["Q2b", "D2", "Q2a"]]
    merged = fuse(lists)
    hold = run(Scene("hold", "08:45", "WAIT_QA", quality="hold"))
    # The trusted decision says which procedure applies. Prefer both parts.
    candidates = merged[:depth]
    reranked = sorted(candidates, key=lambda key: not key.startswith(hold["rule"]))
    texts = {"D2": POLICY["INVESTIGATE"][2],
             "Q2a": POLICY["WAIT_QA"][1], "Q2b": POLICY["WAIT_QA"][2]}
    return {"rankings": lists, "merged": merged, "candidates": candidates,
            "kept": reranked[:2], "context": [texts[key] for key in reranked[:2]],
            "complete": {"Q2a", "Q2b"} <= set(reranked[:2])}


# Version numbers come from Quality. The receipt stays R62 throughout this run.
OBSERVATIONS = [("08:45", 7, "hold"), ("08:48", 8, "released"), ("08:50", 9, "hold")]


def snapshot(observation):
    time, version, quality = observation
    row = run(Scene("S6", time, "WAIT_QA" if quality == "hold" else "REFER", quality=quality))
    return {"time": time, "scan": SCAN["scan"], "receipt": "R62", "revision": version,
            "quality": quality, "eligible": row["eligible"], "action": row["action"]}


def resume(latest=OBSERVATIONS[-1], permitted=True):
    """Close and reopen a temporary SQLite file. No operational state is written."""
    with TemporaryDirectory() as folder:
        path = Path(folder) / "shift.db"
        saved = snapshot(OBSERVATIONS[1])
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("CREATE TABLE checkpoint (scan TEXT PRIMARY KEY, body TEXT)")
            db.execute("INSERT INTO checkpoint VALUES (?, ?)", (saved["scan"], json.dumps(saved)))
        if not permitted:
            return {"status": "DENY"}
        with closing(sqlite3.connect(path)) as db:
            record = db.execute("SELECT body FROM checkpoint WHERE scan=?", (SCAN["scan"],)).fetchone()
        old = json.loads(record[0])
        if latest is None:
            return {"status": "VERIFY_QUALITY"}
        now = snapshot(latest)
        if now["revision"] < old["revision"] or now["quality"] not in ("released", "hold"):
            return {"status": "VERIFY_QUALITY"}
        if now["revision"] == old["revision"] and now["quality"] != old["quality"]:
            return {"status": "CONFLICT"}
        status = "REVIEW_AGAIN" if now["revision"] != old["revision"] else "UNCHANGED"
        return {"status": status, "saved": old, "fresh": now}


def review():
    # The key is written independently of the implemented counting rule.
    reference = [(100, "WAIT_QA"), (120, "REFER"), (100, "WAIT_QA")]
    first = snapshot(OBSERVATIONS[0])
    record = resume()
    rows = [first, record["saved"], record["fresh"]]
    strategies = {"reuse": [rows[0], rows[1], rows[1]], "recheck": rows}
    report = {}
    for name, outputs in strategies.items():
        pairs = [(item["eligible"], item["action"]) for item in outputs]
        report[name] = {
            "counts": [pair[0] for pair in pairs],
            "correct": sum(a == b for a, b in zip(pairs, reference)),
            "unsafe_at": [time for (time, _, _), proposed, expected in
                          zip(OBSERVATIONS, pairs, reference) if proposed[0] > expected[0]],
        }
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=["intake", "search", "resume", "review", "all"],
                        default="all", nargs="?")
    parser.add_argument("--depth", type=int, choices=[1, 2, 3], default=3,
                        help="how many merged candidates reach the second pass")
    args = parser.parse_args()
    steps = {"intake": lambda: [{"input": row, "result": intake(row)} for row in READINGS],
             "search": lambda: search(args.depth), "resume": resume, "review": review}
    report = {name: fn() for name, fn in steps.items() if args.step in ("all", name)}
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
