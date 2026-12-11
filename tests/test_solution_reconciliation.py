"""Adverse acceptance cases for the synthetic RAC orchestration example.

The tests exercise the wrapper without requiring a network checkout. The owning
lesson records the separate integrated run against the real pinned RAC revision.
"""

from __future__ import annotations

import copy
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "labs/solution-architecture-bytes/experiments/reconciliation_gate.py"
spec = importlib.util.spec_from_file_location("reconciliation_gate", MODULE)
assert spec is not None and spec.loader is not None
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)


def passing_pair(tmp_path):
    manifest = gate.build_fixture(tmp_path / "fixture")
    evidence = {
        "status": "passed", "summary": {"source_records": 4, "target_records": 4},
        "inputs": {role: {"sha256": value} for role, value in manifest["input_sha256"].items()},
        "checks": [{"id": name, "status": "passed", "severity": "error"}
                   for name in sorted(gate.REQUIRED_CHECKS)],
    }
    return manifest, evidence


def test_matching_scoped_evidence_is_not_business_signoff(tmp_path):
    manifest, evidence = passing_pair(tmp_path)
    result = gate.acceptance_gate(manifest, evidence)
    assert result["status"] == "scoped_checks_satisfied"
    assert "not independently proved" in result["limit"]
    assert "business usability" in result["limit"]


@pytest.mark.parametrize("field", ["scope", "cutoff", "mapping_version"])
def test_green_values_with_different_context_remain_blocked(tmp_path, field):
    manifest, evidence = passing_pair(tmp_path)
    manifest["target"][field] = "a-different-declaration"
    assert f"{field}_missing_or_different" in gate.acceptance_gate(manifest, evidence)["reasons"]


@pytest.mark.parametrize("side", ["source", "target"])
def test_unknown_completeness_cannot_turn_green(tmp_path, side):
    manifest, evidence = passing_pair(tmp_path)
    manifest[side].pop("complete")
    assert gate.acceptance_gate(manifest, evidence)["status"] == "blocked"


def test_equal_counts_do_not_outvote_failed_coverage(tmp_path):
    manifest, evidence = passing_pair(tmp_path)
    coverage = next(check for check in evidence["checks"] if check["id"] == "coverage")
    coverage["status"] = "failed"
    # Even an inconsistent top-level "passed" must not bypass a failed required check.
    assert "mandatory_control_failed_or_weakened" in gate.acceptance_gate(manifest, evidence)["reasons"]


def test_weakening_an_error_to_a_warning_does_not_open_the_gate(tmp_path):
    manifest, evidence = passing_pair(tmp_path)
    evidence["checks"][0]["severity"] = "warning"
    assert gate.acceptance_gate(manifest, evidence)["status"] == "blocked"


@pytest.mark.parametrize("role", ["source", "target", "specification"])
def test_old_evidence_cannot_authorize_changed_input_or_rules(tmp_path, role):
    manifest, evidence = passing_pair(tmp_path)
    manifest["input_sha256"][role] = "0" * 64
    assert f"{role}_fingerprint_mismatch" in gate.acceptance_gate(manifest, evidence)["reasons"]


def test_missing_hash_on_both_sides_is_not_a_match(tmp_path):
    manifest, evidence = passing_pair(tmp_path)
    manifest["input_sha256"].pop("source")
    evidence["inputs"].pop("source")
    assert "source_fingerprint_mismatch" in gate.acceptance_gate(manifest, evidence)["reasons"]


def test_missing_or_duplicate_required_control_blocks(tmp_path):
    manifest, evidence = passing_pair(tmp_path)
    evidence["checks"][-1] = copy.deepcopy(evidence["checks"][0])
    assert "required_checks_missing_or_duplicated" in gate.acceptance_gate(manifest, evidence)["reasons"]


def test_changed_engine_revision_requires_reassessment(tmp_path):
    manifest, evidence = passing_pair(tmp_path)
    manifest["engine_commit"] = "a-new-version"
    assert "engine_revision_not_pinned" in gate.acceptance_gate(manifest, evidence)["reasons"]


def test_manifest_row_count_must_describe_actual_evidence(tmp_path):
    manifest, evidence = passing_pair(tmp_path)
    manifest["target"]["rows"] = 3
    assert "target_row_manifest_mismatch" in gate.acceptance_gate(manifest, evidence)["reasons"]


def test_declared_empty_population_does_not_prove_customer_scope(tmp_path):
    manifest, evidence = passing_pair(tmp_path)
    for side in ("source", "target"):
        manifest[side]["rows"] = evidence["summary"][f"{side}_records"] = 0
    assert gate.acceptance_gate(manifest, evidence)["status"] == "blocked"


def test_blank_is_explicit_but_absent_or_numeric_identifiers_are_rejected(tmp_path):
    path = tmp_path / "rows.csv"
    gate.write_rows(path, ["ID", "VALUE"], [{"ID": "0001", "VALUE": ""}])
    assert "0001," in path.read_text()
    for invalid in ({"ID": "0001"}, {"ID": 1, "VALUE": ""}, {"ID": "0001", "VALUE": None}):
        with pytest.raises(ValueError, match="missing is not blank"):
            gate.write_rows(path, ["ID", "VALUE"], [invalid])
    assert "0001," in path.read_text()  # Invalid input did not overwrite valid evidence.


def test_exact_replay_has_same_inputs_and_does_not_mutate_evidence(tmp_path):
    manifest, evidence = passing_pair(tmp_path)
    replay = gate.build_fixture(tmp_path / "replay")
    before = copy.deepcopy((manifest, evidence))
    assert replay["input_sha256"] == manifest["input_sha256"]
    assert gate.acceptance_gate(manifest, evidence) == gate.acceptance_gate(manifest, evidence)
    assert (manifest, evidence) == before


def test_fixture_never_overwrites_an_existing_directory(tmp_path):
    gate.build_fixture(tmp_path / "fixture")
    with pytest.raises(FileExistsError):
        gate.build_fixture(tmp_path / "fixture")


def test_dirty_fixture_changes_target_not_source_or_control_spec(tmp_path):
    good = gate.build_fixture(tmp_path / "good")
    dirty = gate.build_fixture(tmp_path / "dirty", dirty=True)
    assert dirty["source"]["rows"] == dirty["target"]["rows"] == 4
    assert dirty["input_sha256"]["source"] == good["input_sha256"]["source"]
    assert dirty["input_sha256"]["specification"] == good["input_sha256"]["specification"]
    assert dirty["input_sha256"]["target"] != good["input_sha256"]["target"]
