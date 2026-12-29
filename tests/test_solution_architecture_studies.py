from datetime import date
import json
import re
import shutil
import subprocess
from unittest import skipUnless
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
STUDIES = ROOT / "labs" / "solution-architecture-bytes"
PROPOSALS = yaml.safe_load(
    (ROOT / "_data/labs/solution_architecture/proposals.yml").read_text(encoding="utf-8")
)
SOLUTIONS = [case["slug"] for case in PROPOSALS]


def read_page(path):
    _, frontmatter, body = path.read_text(encoding="utf-8").split("---", 2)
    return yaml.safe_load(frontmatter), body


def test_solution_hub_links_to_complete_studies():
    _, hub = read_page(STUDIES / "index.md")
    assert "{% include labs/solution-library.html %}" in hub
    library = (ROOT / "_includes/labs/solution-library.html").read_text(encoding="utf-8")
    assert "site.data.labs.solution_architecture.proposals" in library
    assert "page.url | append: item.slug" in library
    assert 'href="{{ url }}#estimate"' in library
    assert len(SOLUTIONS) == len(set(SOLUTIONS)) >= 32
    assert {"offline-mobile-operations", "b2b-order-portal", "supplier-collaboration",
            "transport-network"}.issubset(SOLUTIONS)
    assert set(SOLUTIONS) == {
        path.parent.name for path in STUDIES.glob("*/index.md")
        if read_page(path)[0].get("layout") == "solution-study"
    }


def test_pilot_sizes_explain_scope_and_match_the_shared_scale():
    sizes = yaml.safe_load((ROOT / "_data/labs/solution_architecture/sizes.yml").read_text())
    assert list(sizes) == ["S", "M", "L", "XL"]
    assert set(sizes) == {case["pilot_size"] for case in PROPOSALS}
    assert len({case["size_reason"] for case in PROPOSALS}) == len(PROPOSALS)
    assert all(level["label"] and level["detail"] for level in sizes.values())
    for proposal in PROPOSALS:
        assert all(proposal[key] for key in (
            "domain", "question", "platform", "scope", "exclude", "team",
            "upgrade", "alternative", "optimise", "ai", "pass", "stop", "sizing",
        ))
        assert "packages" not in proposal
        assert proposal["size_reason"].strip()
        assert set(proposal["deliverables"]) == {"discovery", "build", "integration", "testing"}
        assert all(proposal["deliverables"].values())
        meta, body = read_page(STUDIES / proposal["slug"] / "index.md")
        assert len(meta["source_links"]) >= 2
        assert 'class="atlas-process-map"' in body
        assert "study-title" == meta["study_sections"][-1]["id"]
        for entry in meta["study_sections"][:-1]:
            assert body.count("{: #" + entry["id"] + "}") == 1


def test_solution_studies_preserve_publication_and_evidence_contracts():
    for slug in SOLUTIONS:
        metadata, body = read_page(STUDIES / slug / "index.md")
        assert metadata["permalink"] == f"/labs/solution-architecture-bytes/{slug}/"
        assert metadata["career_impact"] == "mapped"
        assert metadata["career_skills"]
        assert metadata["review_method"]
        assert metadata["source_links"]
        assert all(link["url"].startswith("https://") for link in metadata["source_links"])
        assert metadata["related"]
        assert body.startswith("\n# ")


def test_platform_and_topic_filters_identify_independent_designs():
    models = yaml.safe_load((ROOT / "_data/labs/solution_architecture/architecture.yml").read_text())
    independent = {"integration": set(), "ai": set(), "application": set()}
    for case in PROPOSALS:
        slug = case["slug"]
        meta, body = read_page(STUDIES / slug / "index.md")
        assert case["track"] in independent
        if case["ecosystem"] == "sap":
            assert "SAP" in body
            continue
        assert case["ecosystem"] == "independent"
        independent[case["track"]].add(slug)
        assert meta["primary_topic"] in {"solution-architecture", "ai-architecture"}
        assert not any(tag.startswith("sap-") for tag in meta["tags"] + meta.get("entity_mentions", []))
        assert "SAP" not in case["platform"] + body
        assert all(part["owner"] != "SAP" for part in models[slug]["flow"]["nodes"])
    assert {
        "catalogue-stream", "subscription-access", "trip-recovery",
        "integration-cutover", "field-installation-orchestration",
        "processor-settlement", "order-process-mining",
    } <= independent["integration"]
    assert {
        "meeting-actions", "ticket-routing", "visual-inspection",
        "supplier-risk-evidence", "it-change-review",
    } <= independent["ai"]


def test_offline_study_navigation_preserves_deep_links():
    metadata, body = read_page(STUDIES / "offline-mobile-operations/index.md")
    entries = [section["id"] for section in metadata["study_sections"]]
    assert len(entries) == len(set(entries))
    assert "a-candidate-btp-architecture" in entries
    # The shared practice include provides the last anchor from the career mapping.
    assert entries[-1] == "study-title"
    assert all(body.count("{: #" + anchor + "}") == 1 for anchor in entries[:-1])
    assert metadata["layout"] == "solution-study"


def test_offline_system_flow_traces_both_directions():
    model = ROOT / "_data/labs/solution_architecture/offline_mobile.json"
    flow = json.loads(model.read_text(encoding="utf-8"))
    assert flow["kind"] == "system-flow"
    groups = flow["groups"]
    assert [group["order"] for group in groups] == [1, 2, 3]
    assert [group["id"] for group in groups] == ["device", "btp", "erp"]
    assert [node["group"] for node in flow["nodes"]] == ["device", "btp", "btp", "erp"]
    ids = [node["id"] for node in flow["nodes"]]
    assert ids == ["mdk", "sync", "cap", "sap"]
    assert [(view["id"], view["direction"]) for view in flow["views"]] == [
        ("upload", "right"),
        ("result", "left"),
    ]
    expected = list(zip(ids, ids[1:]))
    assert [(edge["from"], edge["to"]) for edge in flow["edges"]] == (
        expected + [(end, start) for start, end in reversed(expected)]
    )
    assert all(edge["label"] and edge["note"] for edge in flow["edges"])
    assert all(node["subtitle"] and node["description"] for node in flow["nodes"])


def test_reading_paths_cover_each_study_once_in_either_direction():
    source = ROOT / "_data/labs/solution_architecture/reading_paths.yml"
    paths = yaml.safe_load(source.read_text(encoding="utf-8"))
    listed = [pair[side] for pair in paths for side in ("first", "second")]
    assert sorted(listed) == sorted(SOLUTIONS)
    assert all(pair["first"] != pair["second"] for pair in paths)
    assert all(pair["title"] and pair["focus"] for pair in paths)


def test_each_reader_can_compare_meaningful_choices_after_the_trace():
    source = ROOT / "_data/labs/solution_architecture/reading.yml"
    readings = yaml.safe_load(source.read_text(encoding="utf-8"))
    assert set(readings) == set(SOLUTIONS)
    for slug, reading in readings.items():
        meta, body = read_page(STUDIES / slug / "index.md")
        assert len(reading["terms"]) >= 2
        assert all(reading["terms"].values())
        assert reading["prompt"].endswith("?")
        choices = reading["choices"]
        assert len({row["label"] for row in choices}) == len(choices) >= 2
        assert all(row["note"] for row in choices)
        assert body.count("{% include labs/solution-byline.html %}") == 1
        choice = "{% include labs/solution-choice.html %}"
        assert body.count(choice) == 1
        assert body.index(choice) > body.index('class="atlas-process-map"')
        sections = meta["study_sections"]
        anchors = [s["id"] for s in sections if s.get("exercise")]
        assert len(anchors) == 1
        before, after = body.split("{: #" + anchors[0] + "}")
        assert choice not in before and choice in after.split("\n## ", 1)[0]


def test_research_view_links_dated_evidence_to_distinct_design_questions():
    signals = {}
    symbols = (ROOT / "_includes/labs/solution-symbol.html").read_text(encoding="utf-8")
    for slug in SOLUTIONS:
        meta, body = read_page(STUDIES / slug / "index.md")
        assert f"when '{slug}'" in symbols
        if "market_signal" not in meta:
            continue
        signal = meta["market_signal"]
        signals[slug] = signal
        assert date.fromisoformat(signal["date"]) <= date.fromisoformat(str(meta["last_reviewed"]))
        assert signal["organisation"] and signal["kind"] and signal["finding"]
        assert signal["question"].endswith("?")
        assert "page.source_links[0].url" in body.split("\n## ", 1)[0]
        for i, source in enumerate(meta["source_links"]):
            assert source["title"] and f"page.source_links[{i}].url" in body
    assert len(signals) >= 20
    assert len({s["kind"] for s in signals.values()}) >= 3


def test_pilot_selection_and_briefs_use_the_same_size_system():
    controls = (ROOT / "assets/solution-library.js").read_text()
    assert "size.addEventListener('change', update)" in controls
    assert "card.dataset.size" in controls
    assert "## Pilot size guide" in (ROOT / "assets/solution-study.js").read_text()
    inputs = [ROOT / "_data/labs/solution_architecture/proposals.yml",
              ROOT / "assets/solution-study.js",
              ROOT / "_includes/labs/solution-proposal.html",
              *STUDIES.rglob("index.md")]
    for path in inputs:
        assert not re.search(r"person[- ](?:hours?|days?)|hourly rate|data-hours|\d\s*hours?\b",
                             path.read_text(encoding="utf-8"), re.I), path


@skipUnless(shutil.which("node"), "Node is required to run the offline example.")
def test_offline_price_check_compares_inclusive_periods_within_a_business_key():
    page = (ROOT / "assets/downloads/price-file-check.html").read_text(encoding="utf-8")
    assert "default-src 'none'" in page and "<script src=" not in page
    sample = re.search(r"<textarea[^>]*>(.*?)</textarea>", page, re.S).group(1)
    # Exercise the shipped validation code with the file's own sample and limits.
    script = page.split("<script>", 1)[1].split("function display(", 1)[0]
    tests = r"""
const assert = require('node:assert/strict');
assert.deepEqual(validate(sample), ['C01 / P17 / EUR · Lines 2 and 3 overlap on 2027-06-30.']);
assert.deepEqual(validate(sample.replace('06-30,2027-08', '07-01,2027-08')), []);
const row = '0007,P17,EUR,2028-01-01,2028-12-31,1.23';
const check = (...rows) => validate([header, ...rows].join('\r\n'));
assert.deepEqual(check(row, row.replace('0007', '7'), row.replace('EUR', 'USD'), row.replace('P17', 'P18')), []);
const nested = check(row.replace('01-01', '02-29').replace('12-31', '03-01'),
                     row, row.replace('01-01', '09-12'));
assert.equal(nested.length, 2);
assert(nested.every(message => message.includes('Lines 3 and')));
for (const invalid of ['bad,row', row.replace('01-01', '02-30'), row.replace('1.23', '0'),
                       row.replace('1.23', '1.234'), row.replace('0007', '<b>')]) {
  assert.equal(check(invalid).length, 1);
}
assert.match(check(...Array(5001).fill(row))[0], /5,000/);
"""
    setup = "const document = { getElementById: () => ({defaultValue: " + json.dumps(sample) + "}) };\n"
    subprocess.run(["node", "-e", setup + script + tests], check=True, timeout=15)


def test_architecture_components_connections_and_responsibilities_match():
    base = ROOT / "_data/labs/solution_architecture"
    models = yaml.safe_load((base / "architecture.yml").read_text(encoding="utf-8"))
    assert set(models) == set(SOLUTIONS)
    for slug, model in models.items():
        meta, body = read_page(STUDIES / slug / "index.md")
        assert body.count("{% include labs/solution-architecture.html %}") == 1
        assert body.index("solution-architecture.html") < body.index("solution-choice.html")
        if slug == "offline-mobile-operations":
            # Keep one authoritative diagram for the upload and return journey.
            assert "flow" not in model and "labs/offline-mobile-flow.html" in body
            mobile = json.loads((base / "offline_mobile.json").read_text())
            assert list(model["work"]) == [node["id"] for node in mobile["nodes"]]
            assert all(row["supplied"] and row["project"] for row in model["work"].values())
            continue
        flow = model["flow"]
        assert flow["kind"] == "system-flow" and flow["direction"] == "right"
        assert any(section["id"] in ("architecture", "skill") for section in meta["study_sections"])
        ids = [node["id"] for node in flow["nodes"]]
        assert len(ids) == len(set(ids)) >= 3
        assert list(model["work"]) == ids and all(model["work"].values())
        for node in flow["nodes"]:
            assert node["owner"] in {"SAP", "Custom", "Customer", "People", "Third party"}
            assert node["label"] and node["description"] and node["subtitle"]
            assert node["type"] in {"system", "role"}
        groups = flow["groups"]
        assert [group["order"] for group in groups] == list(range(1, len(groups) + 1))
        stages = [[node["id"] for node in flow["nodes"] if node["group"] == group["id"]]
                  for group in groups]
        assert all(stages) and [item for stage in stages for item in stage] == ids
        # The renderer joins adjacent stages. Only draw the branches in the data.
        edges = [(left, right) for a, b in zip(stages, stages[1:]) for left in a for right in b]
        assert [(edge["from"], edge["to"]) for edge in flow["edges"]] == edges
        assert all(edge["label"] and edge["type"] == "data" for edge in flow["edges"])


def test_joule_readiness_example_separates_skill_service_and_sources():
    page = STUDIES / "joule-retail-launch/index.md"
    _, body = read_page(page)
    assert "GET /launches/J7/readiness?region=North" in body
    assert "Ten of twelve stores are ready" in body
    assert "Short by 2" in body and "Unknown" in body
    models = yaml.safe_load((ROOT / "_data/labs/solution_architecture/architecture.yml").read_text())
    design = models["joule-retail-launch"]["flow"]
    assert {n["id"]: n["owner"] for n in design["nodes"]} == {
        "joule": "SAP", "skill": "Custom", "cap": "Custom", "erp": "SAP", "portal": "Customer"
    }
    assert {edge["to"] for edge in design["edges"] if edge["from"] == "cap"} == {"portal", "erp"}
    assert not any(n["owner"] == "Custom" for n in models["joule-time-off"]["flow"]["nodes"])


def test_research_signal_order_is_independent_of_page_discovery_order():
    import pytest

    if not shutil.which("bundle"):
        pytest.skip("Bundled Jekyll is unavailable")
    probe = subprocess.run(
        ["bundle", "exec", "ruby", "-r", "jekyll", "-e", "exit 0"],
        cwd=ROOT, capture_output=True, check=False,
    )
    if probe.returncode:
        pytest.skip("Bundled Jekyll is unavailable")
    script = r'''
require "jekyll"
Liquid::Template.register_filter(Jekyll::Filters)
source = File.read("_includes/labs/solution-library.html")
start = source.index("{% assign research =")
stop = source.index('<section class="study-paths study-research"', start)
abort "research ordering not found" unless start && stop
template = source[start...stop] + "{% for key in research_order %}{{ key }};{% endfor %}"
pages = [
  {"layout"=>"solution-study", "url"=>"/z/", "market_signal"=>{"date"=>"2026-12-16"}},
  {"layout"=>"solution-study", "url"=>"/a/", "market_signal"=>{"date"=>"2026-12-16"}},
  {"layout"=>"solution-study", "url"=>"/b/", "market_signal"=>{"date"=>"2026-12-17"}}
]
outputs = [pages, pages.reverse].map { |rows| Liquid::Template.parse(template).render!({"site"=>{"pages"=>rows}}).strip }
expected = "2026-12-17|/b/;2026-12-16|/z/;2026-12-16|/a/;"
abort "unexpected or unstable order: #{outputs.inspect}" unless outputs.all? { |value| value == expected }
'''
    subprocess.run(["bundle", "exec", "ruby", "-e", script], cwd=ROOT, check=True, timeout=30)
