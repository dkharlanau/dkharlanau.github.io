"""Local navigation must not make a claim stronger than the underlying site evidence."""
import json
import sys

import pytest
from scripts import site_map, site_review


def test_dependency_cycles_and_direct_vs_inherited_use():
    deps = site_map.refs("{% include nested.html %} {{ site.data.order.steps.first }}", {"order": "_data/order.yml"})
    assert deps == {"_includes/nested.html", "_data/order.yml"}
    index = {
        "templates": {"_layouts/a.html": ["_includes/x.html"],
                      "_includes/x.html": ["_layouts/a.html", "_data/order.yml"]},
        "source_users": {"_layouts/a.html": ["/", "/order/"], "_data/order.yml": ["/order/"]},
        "rendered_users": {"assets/x.css": ["/order/"]},
        "components": {"assets/x.css": ["x"]}, "pages": {},
    }
    result = site_map.impact(index, {"assets/x.css", "_data/order.yml", "removed.md"})
    assert result["affected"] == ["/order/"]
    assert result["conditional"] == ["/"] and result["controls"] == ["/"]
    assert result["components"] == ["x"] and result["unresolved"] == ["removed.md"]


def test_plan_uses_fixed_commands():
    fake = "assets/a.css; echo failure"
    checks = site_map.checks([fake, "agent-skills/profiles/site-maintenance.yml"], [site_review.HUB + "pricing/"])
    assert set(checks) >= {"hygiene", "ui", "pricing", "skills", "catalog", "publication"}
    assert all(fake not in command and command[0] == sys.executable for command in checks.values())
    assert all((site_map.ROOT / path).is_file() for pair in site_map.GENERATORS.values() for path in pair)


def test_select_one_mechanism():
    route = "/labs/enterprise-context/example/"
    row = dict(id="step", title="Plant selection", source_refs=["S", "missing"])
    page = dict(file="index.html", status="reviewed", verified=True, skills=[], components=[], gaps={}, review=[],
                registers=["owner"], core=None, cases=[], title="Example", inline_urls=[],
                models=[dict(key="order", status="researching", examples=["C"], mechanisms=[row])])
    report = {"routes": {route: page}, "registers": {"owner": [{"id": "S"}, {"id": "other"}]}}
    assert list(site_review.find(report, "PLANT", 1)) == [route + "  Example"]
    assert not list(site_review.find(report, "absent", 1))
    assert site_review.route_for("example#section", report) == route
    result = site_review.brief(report, route, "step")
    assert result["sources"] == [{"id": "S"}] and result["missing"] == ["missing"]
    with pytest.raises(ValueError):
        site_review.brief(report, route, "unknown")
    with pytest.raises(ValueError):
        site_review.route_for("../private", report)


def test_cached_inventory_invalidates_without_a_commit(tmp_path, monkeypatch):
    path = tmp_path / "owner.yml"
    path.write_text("A")
    monkeypatch.setattr(site_review, "REPORTS", tmp_path)
    monkeypatch.setattr(site_review, "inputs", lambda root: [path])
    monkeypatch.setattr(site_review, "ROOT", tmp_path)
    calls = []

    def audit():
        calls.append(path.read_text())
        return {"schema": 1, "value": calls[-1]}
    monkeypatch.setattr(site_review.coverage, "audit", audit)
    assert site_review.inventory() == site_review.inventory()
    assert calls == ["A"]
    path.write_text("B")
    assert site_review.inventory()["value"] == "B"
    (tmp_path/"coverage.json").write_text("{")
    assert site_review.inventory()["value"] == "B"
    assert calls == ["A", "B", "B"]


def test_local_check_preserves_failure_and_stops(tmp_path, monkeypatch):
    monkeypatch.setattr(site_review, "REPORTS", tmp_path)
    result = site_review.run([("first", [sys.executable, "-c", "print('problem'); exit(7)"]),
                              ("second", [sys.executable, "-c", "exit(0)"])])
    assert result == 7
    assert next(tmp_path.rglob("first.log")).read_text().strip() == "problem"
    assert not list(tmp_path.rglob("second.log"))


def test_local_profile_matches_portable_map():
    catalog = json.loads((site_map.ROOT/"ai/skill-map.json").read_text())
    chain = ["article-evidence-review", "visual-study-authoring", "site-layout-regression"]
    assert catalog["profiles"]["site-maintenance"] == chain
    workflow, = [item for item in catalog["workflows"] if item["id"] == "article"]
    assert workflow["skills"] == chain
    for skill in catalog["profiles"]["site-maintenance"]:
        owner = site_map.ROOT / catalog["skills"][skill]["path"]
        assert owner.is_file()
        for doc in (owner.parent/"references").glob("*.md"):
            assert doc.read_text().startswith("# ")
