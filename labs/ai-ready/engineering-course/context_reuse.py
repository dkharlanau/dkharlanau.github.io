"""Optional Module 04 lab: reauthorize saved evidence before reading it."""
import argparse
import json
import unittest
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Ref:
    document: str
    version: int


@dataclass(frozen=True)
class Metadata:
    version: int
    readers: frozenset


class Snapshot:
    """Single immutable-by-contract fixture, not a concurrent policy service."""

    def __init__(self, metadata, bodies):
        self.metadata = dict(metadata)
        self._bodies = dict(bodies)
        self.reads = []

    def read(self, ref):
        self.reads.append(ref.document)
        return self._bodies[ref]


def reuse(refs, principal, snapshot):
    # Principal and snapshot are supplied by the trusted application, never the model.
    # All required references must pass before any body is read.
    for ref in refs:
        meta = snapshot.metadata.get(ref.document)
        if meta is None or principal not in meta.readers or meta.version != ref.version:
            return {"status": "REFRESH_REQUIRED", "context": []}
    return {"status": "READY", "context": [snapshot.read(ref) for ref in refs]}


REFS = (Ref("MISSING", 2), Ref("COMPARE", 1))


def fixture(change="unchanged"):
    metadata = {ref.document: Metadata(ref.version, frozenset({"analyst"})) for ref in REFS}
    bodies = {REFS[0]: "Missing evidence requires abstention.",
              REFS[1]: "Compare complete values exactly."}
    if change == "revoked":
        metadata["COMPARE"] = replace(metadata["COMPARE"], readers=frozenset())
    elif change == "revised":
        metadata["COMPARE"] = replace(metadata["COMPARE"], version=2)
        bodies[Ref("COMPARE", 2)] = "A revised comparison policy."
    elif change == "deleted":
        del metadata["COMPARE"]
    elif change != "unchanged":
        raise ValueError("Unknown fixture")
    return Snapshot(metadata, bodies)


class Tests(unittest.TestCase):
    def test_ready(self):
        snapshot = fixture()
        self.assertEqual(reuse(REFS, "analyst", snapshot)["status"], "READY")
        self.assertEqual(snapshot.reads, ["MISSING", "COMPARE"])

    def test_changed_evidence(self):
        for change in ("revoked", "revised", "deleted"):
            with self.subTest(change=change):
                snapshot = fixture(change)
                self.assertEqual(reuse(REFS, "analyst", snapshot),
                                 {"status": "REFRESH_REQUIRED", "context": []})
                self.assertEqual(snapshot.reads, [])

    def test_different_principal(self):
        snapshot = fixture()
        self.assertEqual(reuse(REFS, "visitor", snapshot)["status"], "REFRESH_REQUIRED")
        self.assertEqual(snapshot.reads, [])

    def test_same_version_does_not_grant_access(self):
        snapshot = fixture("revoked")
        self.assertEqual(snapshot.metadata["COMPARE"].version, REFS[1].version)
        self.assertEqual(reuse(REFS, "analyst", snapshot)["context"], [])
        self.assertEqual(snapshot.reads, [])

    def test_revision_not_silently_substituted(self):
        snapshot = fixture("revised")
        self.assertEqual(reuse(REFS, "analyst", snapshot)["status"], "REFRESH_REQUIRED")
        self.assertEqual(snapshot.reads, [])
        current = (REFS[0], Ref("COMPARE", 2))
        self.assertEqual(reuse(current, "analyst", snapshot)["context"][-1],
                         "A revised comparison policy.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=["context_reuse.py"], verbosity=2)
    else:
        for change in ("unchanged", "revoked", "revised", "deleted"):
            snapshot = fixture(change)
            result = reuse(REFS, "analyst", snapshot)
            print(json.dumps({"case": change, "status": result["status"],
                              "body_reads": len(snapshot.reads)}))
