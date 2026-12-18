"""Compare a direct join with typed traversal on a delivery evidence snapshot."""

import sqlite3

DIRECT = """
SELECT e.target AS parcel FROM edge e
WHERE e.source = 'order' AND e.kind = 'contains'
"""

WALK = """
WITH RECURSIVE reachable(parcel) AS (
  SELECT target FROM edge WHERE source = 'order' AND kind = 'contains'
  UNION
  SELECT e.target FROM edge e JOIN reachable r ON r.parcel = e.source
  WHERE e.kind = 'reissued_as'
)
SELECT parcel FROM reachable
"""


def check(db, route):
    # The dispatch manifest, not the set of reachable nodes, defines coverage.
    return tuple(row[0] for row in db.execute(f"""
      SELECT m.parcel FROM manifest m
      WHERE NOT EXISTS (
        SELECT 1 FROM ({route}) route
        JOIN carrier_event c ON c.parcel = route.parcel
        WHERE route.parcel = m.parcel AND c.kind = 'handover'
          AND c.source = 'carrier'
      )
      ORDER BY m.parcel
    """))


def run(manifest, edges, events):
    with sqlite3.connect(":memory:") as db:
        db.executescript("""
          CREATE TABLE manifest (parcel TEXT PRIMARY KEY);
          CREATE TABLE edge (source TEXT, target TEXT, kind TEXT);
          CREATE TABLE carrier_event (parcel TEXT, kind TEXT, source TEXT);
        """)
        db.executemany("INSERT INTO manifest VALUES (?)", [(p,) for p in manifest])
        db.executemany("INSERT INTO edge VALUES (?, ?, ?)", edges)
        db.executemany("INSERT INTO carrier_event VALUES (?, ?, ?)", events)
        return check(db, DIRECT), check(db, WALK)


split = [("order", "P1", "contains"), ("order", "P2", "contains")]
replacement = [("P2", "P3", "reissued_as")]
handover = [(p, "handover", "carrier") for p in ("P1", "P2", "P3")]


def main():
    # Expected gaps are written separately from the queries.
    cases = [
        ("one parcel", ["P1"], split[:1], handover[:1], ((), ())),
        ("split, no reissue", ["P1", "P2"], split, handover[:2], ((), ())),
        ("reissued parcel", ["P1", "P3"], split + replacement, handover, (("P3",), ())),
        ("missing reissue link", ["P1", "P3"], split, handover, (("P3",), ("P3",))),
        ("unrelated link", ["P1", "P3"], split + [("P2", "P3", "near")],
         handover, (("P3",), ("P3",))),
        ("loading is not handover", ["P1", "P3"], split + replacement,
         handover[:2] + [("P3", "loading", "carrier")], (("P3",), ("P3",))),
        ("wrong source", ["P1", "P3"], split + replacement,
         handover[:2] + [("P3", "handover", "warehouse")], (("P3",), ("P3",))),
    ]
    for name, parcels, edges, events, expected in cases:
        actual = run(parcels, edges, events)
        if actual != expected:
            raise AssertionError(f"{name}: expected {expected!r}, got {actual!r}")
        direct, walked = actual
        print(f"{name}: direct gaps={list(direct)}, walk gaps={list(walked)}")
    print(f"{len(cases)}/{len(cases)} cases passed")


if __name__ == "__main__":
    main()
