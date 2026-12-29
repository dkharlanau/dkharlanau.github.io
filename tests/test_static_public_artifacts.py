"""Keep source-published downloads in step with the generated site."""
import json
from pathlib import Path
from zipfile import ZipFile

from scripts.check_static_public_artifacts import compare


def write_snapshot(root: Path, revision: str, *, corpus=b"evidence", extra=b"tool"):
    (root / "assets/downloads").mkdir(parents=True)
    (root / "assets/decision-evidence.json").write_bytes(corpus)
    (root / "assets/downloads/prototype-review.zip").write_bytes(b"prototype")
    with ZipFile(root / "assets/downloads/decision-library.zip", "w") as archive:
        archive.writestr("SNAPSHOT.json", json.dumps({"revision": revision, "decisions": 10}))
        archive.writestr("desk.mjs", extra)


def test_matching_artifacts_allow_source_revision_to_precede_commit(tmp_path):
    source, site = tmp_path / "source", tmp_path / "site"
    write_snapshot(source, "a" * 40)
    write_snapshot(site, "b" * 40)
    assert compare(source, site) == []


def test_changed_corpus_is_reported(tmp_path):
    source, site = tmp_path / "source", tmp_path / "site"
    write_snapshot(source, "a" * 40)
    write_snapshot(site, "b" * 40, corpus=b"changed")
    assert any("decision-evidence.json" in error for error in compare(source, site))


def test_changed_desk_code_is_reported(tmp_path):
    source, site = tmp_path / "source", tmp_path / "site"
    write_snapshot(source, "a" * 40)
    write_snapshot(site, "b" * 40, extra=b"different")
    assert any("desk.mjs" in error for error in compare(source, site))


def test_invalid_source_revision_is_reported(tmp_path):
    source, site = tmp_path / "source", tmp_path / "site"
    write_snapshot(source, "unknown")
    write_snapshot(site, "b" * 40)
    assert any("revision" in error for error in compare(source, site))
