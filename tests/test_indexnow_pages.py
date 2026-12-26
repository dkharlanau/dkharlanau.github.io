"""Regression tests for overlapping native and custom Pages deployments."""

import pytest

from scripts import indexnow_pages, indexnow_submit


def stub_deployments(monkeypatch, histories):
    # Deployment creation order can differ from the order that builds finish.
    data = {"repos/owner/site/deployments?environment=github-pages&ref=main&per_page=12": [
        {"id": number, "sha": "release"} for number in histories
    ]}
    for number, states in histories.items():
        data[f"repos/owner/site/deployments/{number}/statuses"] = [
            {"state": state, "created_at": f"2026-01-01T12:00:{second:02d}Z"}
            for state, second in states
        ]
    monkeypatch.setattr(indexnow_pages, "api", data.__getitem__)


def test_active_release_can_be_created_before_an_inactive_one(monkeypatch, tmp_path):
    stub_deployments(monkeypatch, {
        4: [("inactive", 36), ("success", 30)],
        3: [("success", 35)],
        2: [("inactive", 31), ("success", 20)],
    })
    active, prior = indexnow_pages.deployed("owner/site")
    assert active[0]["id"] == 3
    assert prior[0]["id"] == 4
    assert prior[1]["state"] == "success"
    stale = indexnow_pages.prepare("owner/site", {"deployment": {"id": 4}}, tmp_path / "release")
    assert stale == {"state": "superseded", "deployment": 4}

    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/site")
    indexnow_submit.verify_active_pages({"deployment": 3}, {"commit": "release"})
    with pytest.raises(ValueError, match="production changed"):
        indexnow_submit.verify_active_pages({"deployment": 4}, {"commit": "release"})
    with pytest.raises(ValueError, match="production changed"):
        indexnow_submit.verify_active_pages({"deployment": 3}, {"commit": "other"})


def test_previous_release_follows_completion_time(monkeypatch):
    stub_deployments(monkeypatch, {
        5: [],
        4: [("in_progress", 38)],
        3: [("success", 35)],
        2: [("inactive", 21), ("success", 10)],
        1: [("inactive", 36), ("success", 20)],
    })
    assert [row[0]["id"] for row in indexnow_pages.deployed("owner/site")] == [3, 1]


def test_no_current_success_cannot_fall_back_to_inactive_history(monkeypatch):
    stub_deployments(monkeypatch, {
        2: [("failure", 36)],
        1: [("inactive", 35), ("success", 20)],
    })
    with pytest.raises(ValueError, match="No active successful"):
        indexnow_pages.deployed("owner/site")
