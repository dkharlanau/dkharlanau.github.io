"""Guard the identity and evidence history of authored solution cases.

These checks inspect the canonical page frontmatter through the existing content
parser. They do not introduce a publication registry or alter review eligibility.
"""

from datetime import date
from pathlib import Path
import re
import sys

import unittest
import yaml


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lib.content_model import parse_frontmatter


def load_records():
    result = []
    for path in sorted((ROOT / "labs/solution-architecture-bytes").glob("*/index.md")):
        frontmatter, body, error = parse_frontmatter(path)
        assert error is None, f"{path}: {error}"
        if frontmatter.get("case_id"):
            result.append((path.relative_to(ROOT).as_posix(), frontmatter, body))
    assert result, "The solution library must retain its tracked case records."
    return result


class SolutionCaseHistoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = load_records()

    def test_case_ids_are_unique_and_existing_records_remain_present(self):
        records = self.records
        identifiers = [record["case_id"] for _, record, _ in records]
        assert len(identifiers) == len(set(identifiers)), "A case ID cannot identify two studies."
        assert all(re.fullmatch(r"SAB-\d{3}", value) for value in identifiers)
        published_ids = {
            "offline-goods-receipt": "SAB-001",
            "enterprise-document-management": "SAB-002",
            "selective-bp-replication": "SAB-003",
            "approval-routing-and-identity": "SAB-004",
            "transport-demand-integration": "SAB-005",
            "migration-reconciliation": "SAB-006",
            "credit-capacity": "SAB-007",
        }
        actual = {Path(path).parent.name: record["case_id"] for path, record, _ in records}
        for slug, identifier in published_ids.items():
            assert actual.get(slug) == identifier, f"{slug}: retain its established case identity"


    def test_case_revisions_and_history_cannot_diverge(self):
        records = self.records
        for path, record, _ in records:
            current = record["case_revision"]
            assert type(current) is int and current > 0, path
            history = record["case_history"]
            assert history, f"{path}: a revision needs a history record"
            revisions = [entry["revision"] for entry in history]
            assert all(type(value) is int and value > 0 for value in revisions), path
            assert revisions == sorted(set(revisions)), f"{path}: revisions must increase strictly"
            assert revisions[0] == 1 and revisions[-1] == current, path
            dates = [date.fromisoformat(str(entry["date"])) for entry in history]
            assert dates == sorted(dates), f"{path}: revision dates must not run backwards"


    def test_meaningful_history_preserves_reason_and_correction_route(self):
        records = self.records
        allowed = {"initial", "baseline", "scope", "recommendation", "evidence", "correction"}
        for path, record, _ in records:
            for index, entry in enumerate(record["case_history"]):
                assert entry["change_type"] in allowed, path
                for field in ("summary", "reason"):
                    assert isinstance(entry.get(field), str) and entry[field].strip(), (
                        f"{path}: revision {entry['revision']} needs {field}"
                    )
                if index == 0:
                    assert entry["change_type"] in {"initial", "baseline"}, path
                else:
                    assert entry["change_type"] not in {"initial", "baseline"}, path
                if entry["change_type"] == "correction":
                    correction_url = entry.get("correction_url", "")
                    assert correction_url == "/trust/corrections/" or correction_url.startswith(
                        "/trust/corrections/#"
                    ), f"{path}: material corrections must point to the existing ledger"


    def test_snapshot_refs_are_immutable_and_prior_revisions_stay_pinned(self):
        records = self.records
        for path, record, _ in records:
            history = record["case_history"]
            for index, entry in enumerate(history):
                commit = entry.get("source_commit")
                if entry["change_type"] == "baseline" or index < len(history) - 1:
                    assert commit, f"{path}: an earlier revision needs a retained source snapshot"
                if commit is not None:
                    assert isinstance(commit, str) and re.fullmatch(r"[0-9a-f]{40}", commit), (
                        f"{path}: use a full commit SHA, not a branch, tag or short hash"
                    )


    def test_scope_and_evidence_keep_their_separate_boundaries(self):
        records = self.records
        for path, record, body in records:
            for group, required in (
                ("solution_scope", ("product", "release", "boundary")),
                ("solution_evidence", ("sources", "local_check", "target_system")),
            ):
                for field in required:
                    value = record.get(group, {}).get(field)
                    assert isinstance(value, str) and value.strip(), f"{path}: missing {group}.{field}"
            assert isinstance(record.get("case_next_check"), str) and record["case_next_check"].strip(), path
            assert body.count("{% include solution-case-record.html %}") == 1, path


    def test_feedback_prefill_targets_real_form_fields(self):
        form = yaml.safe_load((ROOT / ".github/ISSUE_TEMPLATE/solution-library-feedback.yml").read_text())
        fields = {entry["id"]: entry for entry in form["body"] if "id" in entry}
        include = (ROOT / "_includes/solution-case-record.html").read_text()
        prefilled = set(re.findall(r"&amp;([a-z_]+)=", include)) - {"title"}
        assert {"case_id", "page_url", "revision"} <= prefilled
        assert prefilled <= fields.keys(), "A renamed form field would silently lose the case context."
        assert all(fields[field]["type"] in {"input", "textarea"} for field in prefilled)
        assert "labels" not in form and "assignees" not in form, (
            "Reader feedback must not require label or assignee permissions."
        )


if __name__ == "__main__":
    unittest.main()
