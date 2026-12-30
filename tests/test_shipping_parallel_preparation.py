"""Check the bounded illustrative comparison, not SAP runtime behavior."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
GRAPH = ROOT / "_data/labs/enterprise_context/graphs/shipping.yml"
SOURCES = ROOT / "_data/labs/enterprise_context/sources/shipping.yml"
PAGE = ROOT / "labs/enterprise-context/shipping/index.html"


def model():
    return yaml.safe_load(GRAPH.read_text(encoding="utf-8"))


def test_parallel_preparation_dates_are_consistent():
    example = model()["scheduling_worked_example"]
    assert example["synthetic"] is True
    assert "no closures" in example["scope"]
    dates, durations = example["shared_dates"], example["shared_durations"]
    assert dates["requested"] == dates["goods_issue"] + durations["transit"]
    assert dates["goods_issue"] == dates["loading"] + durations["loading"]
    for case in example["comparison"]:
        # Independently derive each latest preparation start by testing the days
        # on which the activity can finish before the fixed loading milestone.
        loading = dates["loading"]
        material = max(day for day in range(loading + 1)
                       if day + case["pick_pack"] <= loading)
        transport = max(day for day in range(loading + 1)
                        if day + case["planning"] <= loading)
        # The document is needed before *either* preparation begins.
        creation = max(day for day in range(loading + 1)
                       if day <= material and day <= transport)
        branch = "Material" if material < transport else "Transport" if transport < material else "Both"
        assert (material, transport, creation, branch) == (
            case["material_availability"], case["transportation_planning"],
            case["planned_creation"], case["earlier_branch"],
        )


def test_comparison_isolates_one_variable_and_rejects_wrong_paths():
    first, short, tie = model()["scheduling_worked_example"]["comparison"]
    assert {row["pick_pack"] for row in (first, short, tie)} == {2}
    assert {row["material_availability"] for row in (first, short, tie)} == {6}
    assert (first["planned_creation"], short["planned_creation"], tie["planned_creation"]) == (4, 6, 6)
    # Counterexamples reject both common incorrect calculations.
    assert 8 - first["pick_pack"] - first["planning"] != first["planned_creation"]
    assert max(first["material_availability"], first["transportation_planning"]) != first["planned_creation"]
    assert short["transportation_planning"] != short["planned_creation"]
    assert tie["earlier_branch"] == "Both"


def test_example_reuses_graph_references_and_registered_public_sources():
    graph = model()
    example = graph["scheduling_worked_example"]
    known = {row["id"] for key in ("scheduling_times", "scheduling_dates") for row in graph[key]}
    assert set(example["concept_refs"]) == known
    assert example["stage_ref"] in {row["id"] for row in graph["runtime_pipeline"]}
    assert len({row["id"] for row in example["comparison"]}) == len(example["comparison"])
    sources = {row["id"]: row for row in yaml.safe_load(SOURCES.read_text())["sources"]}
    for ref in example["source_refs"]:
        assert sources[ref]["status"] == "source_verified"
        assert sources[ref]["url"].startswith("https://learning.sap.com/")
    condition = next(row for row in graph["runtime_pipeline"] if row["id"] == "SHP-STAGE-CONDITION")
    assert any("configured partner source" in value for value in condition["inputs"])
    assert "SRC-SAP-LEARN-SHP-CONDITION-SOURCE" in condition["source_refs"]


def test_human_and_machine_views_share_the_example():
    html = PAGE.read_text(encoding="utf-8")
    assert html.count('id="parallel-preparation-dates"') == 1
    assert "assign example = graph.scheduling_worked_example" in html
    assert 'assign baseline = example.comparison | first' in html
    assert 'for comparison in example.comparison' in html
    assert 'aria-labelledby="parallel-preparation-comparison"' in html
    assert '{{ comparison.planned_creation }}' in html
    assert '{{ baseline.material_availability }}' in html
    assert '{{ baseline.transportation_planning }}' in html
    assert "not an SAP scheduling implementation" in html
    endpoint = (ROOT / "labs/enterprise-context/data/shipping-graph.json").read_text()
    assert "site.data.labs.enterprise_context.graphs.shipping | jsonify" in endpoint
