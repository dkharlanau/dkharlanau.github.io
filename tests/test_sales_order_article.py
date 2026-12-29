from pathlib import Path
import copy
import json
import subprocess

import pytest
import yaml

from scripts import audit_article_coverage as audit
from scripts import build_article as compiler
from scripts.sales_order_projection import project

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def graph():
    return yaml.safe_load((compiler.DATA / "graphs/sales_order.yml").read_text())


@pytest.fixture
def registry():
    sources = yaml.safe_load((compiler.DATA / "sources/sales_order_determinations.yml").read_text())["sources"]
    return {row["id"]: row for row in sources}


def test_sales_order_projection(graph, registry):
    compiler.build("sales-order", check=True)
    d = compiler.load_article("sales-order")
    assert d["case"] == dict(id="SCN-SD-ORDER-100", confirmed=60, requested=100, plant="Plant B", default="Plant A")
    assert d["status"] == graph["status"]
    assert len(d["edges"]) == 13
    assert all(e in graph["causal_edges"] for e in d["edges"])
    assert {e["predicate"] for e in d["edges"] if e["from"] == "ATTR-SD-PLANT"} == {"read_by", "constrains"}
    assert set(d["bindings"]["DET-SD-PLANT"]) >= {"SRC-SAP-SD-DELIVERING-PLANT", "SRC-SAP-SD-MASTER-DATA"}
    assert "SRC-SAP-AATP-PRODUCT-AVAILABILITY-CHECK" in d["bindings"]["DET-SD-AVAILABILITY"]
    page = (ROOT / d["url"].strip("/") / "index.html").read_text()
    fragment = page.split("<!-- article-engine:sales-order:start -->")[1].split("<!-- article-engine:sales-order:end -->")[0]
    assert "<script" not in fragment and "Re-evaluation required" in fragment
    assert len(d["sources"]) == 8
    for ref in d["sources"]:
        assert registry[ref]["url"] in fragment and ref in fragment
    for e in d["edges"]:
        assert f'<code>{e["from"]}</code> <strong>{e["predicate"]}</strong> <code>{e["to"]}</code>' in fragment


@pytest.mark.parametrize("field,bad", [
    ("status", "pending"), ("verified_at", None), ("release_scope", "other"),
    ("url", "https://example.org/"), ("url", "javascript:alert(0)"),
])
def test_unscoped_evidence(graph, registry, field, bad):
    registry["SRC-SAP-SD-DELIVERING-PLANT"][field] = bad
    with pytest.raises(ValueError, match="Review evidence"):
        project(graph, registry)


def test_no_inference_on_drift(graph, registry):
    for change in ("missing", "reversed", "extra", "wrong-predicate", "priority", "input", "qty", "other-plant", "provenance"):
        data = copy.deepcopy(graph)
        case = data["synthetic_case"]
        edges = data["causal_edges"]
        edge = next(e for e in edges if e["predicate"] == "constrains")
        plant = next(d for d in data["determinations"] if d["id"] == "DET-SD-PLANT")
        if change == "missing":
            edges.remove(edge)
        elif change == "reversed":
            edge["from"], edge["to"] = edge["to"], edge["from"]
        elif change == "wrong-predicate":
            edge["predicate"] = "writes"
        elif change == "extra":
            edges.append(dict(edge))
        elif change == "priority":
            plant["priority"].reverse()
        elif change == "input":
            plant["inputs"].remove("manual or integration-provided item value")
        elif change == "qty":
            case["facts"][-1] = case["facts"][-1].replace("60", "160")
        elif change == "other-plant":
            case["facts"][-1] = case["facts"][-1].replace("Plant B", "Plant A")
        elif change == "provenance":
            case["evidence_type"] = "project_result"
        with pytest.raises(ValueError):
            project(data, registry)


@pytest.mark.parametrize("bad", ["{{ site.title }}", "{% include file %}"])
def test_segment_rejects_liquid(bad):
    d = compiler.load_article("sales-order")
    d["diagnosis"] = bad
    run = subprocess.run(["node", str(compiler.ENGINE/"reader.js")], input=json.dumps(d), capture_output=True, text=True)
    assert run.returncode and "Liquid syntax" in run.stderr


def test_coverage_is_structural_and_preserves_uncertainty():
    f = json.loads((ROOT/"tests/fixtures/article_coverage.json").read_text())
    p = audit.observe(f["route"], f["fm"], f["body"], {})
    assert p["registers"] == ["sample"] and p["anchors"] == ["origin"]
    assert p["body_links"] == ["/labs/assessment/"] and p["related"] == ["/labs/interview-readiness/"]
    assert p["components"] == ["disclosure"]
    p.update(core=None, cases=[], incoming_practice=[], models=[audit.model_rows("test", f["model"])])
    assert p["models"][0]["examples"] == ["C1"]
    refs = list(audit.source_rows("sample", f["registry"]))
    assert refs[0]["deployment"] is None
    flags = audit.gaps(p, {"sample": refs})
    assert flags["unscoped_refs"] == ["S2"] and flags["no_direct_practice"]
    refs[0]["verified_at"] = None
    assert audit.gaps(p, {"sample": refs})["no_scoped_verified_id"]


def test_block_decisions_must_point_to_real_sections():
    report = audit.audit()
    page = report["routes"][report["pilot"]]
    assert page["core"]["id"] == "core-sales-order" and "sales-o2c" in page["skills"]
    assert any(c["id"] == "ASSESS-SALES-002" for c in page["cases"])
    assert not page["gaps"]["unscoped_refs"]
    assert len(report["next"]) == 5
    assert {r["action"] for p in report["routes"].values() for r in p["review"]} == audit.ACTIONS
    review = json.loads(audit.REVIEW.read_text())
    review["decisions"][0][1] = "missing"
    with pytest.raises(ValueError, match="block review"):
        audit.attach_review(report["routes"], review)
