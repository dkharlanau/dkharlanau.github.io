import json
from pathlib import Path

import pytest

from scripts import site_study as study, generate_atlas_artifacts as atlas

ROOT = Path(__file__).resolve().parents[1]
URL = study.desk.ORIGIN + "/labs/enterprise-context/atp/"
SOURCE = "https://example.org/check"
TEXT = "In this example the earlier requirement consumes most of the available stock."
EXAMPLE = dict(anchor="scope", name="Which supply counts?", description=TEXT)


def example_html():
    article = {"@type": "Article", "@id": URL + "#article", "url": URL}
    part = {"@type": "LearningResource", "@id": URL + "#scope", "url": URL + "#scope",
            "isPartOf": {"@id": article["@id"]}, "citation": SOURCE, **EXAMPLE}
    return (f'<link rel="canonical" href="{URL}"><meta name="description" content="Stock and demand">'
            f'<script type="application/ld+json">{json.dumps(article)}</script>'
            f'<script type="application/ld+json">{json.dumps(part)}</script>'
            f'<main><section id="case"><h2 id="scope">{EXAMPLE["name"]}</h2><p>{TEXT}</p>'
            f'<table></table><a href="{SOURCE}">Check</a></section></main>')


def test_study_matches_choice_labels_and_findings_even_when_yaml_parsers_disagree():
    cases = [dict(label="09:02", finding="Twelve units."), dict(label="09:07", finding="Eight units.")]
    html = example_html().replace("<table></table>", "".join(
        f'<details data-case="{c["label"]}" data-finding="{c["finding"]}"></details>' for c in cases))

    def inspect(text):
        return study.inspect(text, URL, {"scope": [TEXT]}, dict(EXAMPLE, cases=cases), SOURCE)

    inspect(html)
    for broken in (html.replace("09:02", "542.0"), html.replace("Eight units.", "Twelve units.")):
        with pytest.raises(ValueError, match="rendered choices"):
            inspect(broken)


def test_study_example_requires_same_visible_passage_source_and_schema():
    def check(html, paragraphs=None):
        return study.inspect(html, URL, {"scope": [TEXT]} if paragraphs is None else paragraphs, EXAMPLE, SOURCE)
    html = example_html()
    assert check(html)[0]["desk_passage"]
    for old, new in [
        ("<p>", "<p hidden>"), ("<table>", '<table id="scope">'),
        (f'href="{SOURCE}"', 'href="/elsewhere/"'), ('"LearningResource"', '"WebPage"'),
        ('<main>', '<meta name="robots" content="noindex"><main>'),
        ('<main>', '<link rel="canonical" href="/other/"><main>'),
        (f'"description": "{TEXT}"', '"description": "Different"'),
    ]:
        with pytest.raises(ValueError):
            check(html.replace(old, new))
    with pytest.raises(ValueError):
        check(html, {"scope": ["Stale passage"]})


def test_comparison_answers_can_stay_open_together():
    answer = '<details class="study-answer" name="pair"><summary>Why?</summary></details>'
    html = example_html().replace("<table>", answer * 2 + "<table>")
    with pytest.raises(ValueError, match="independently open"):
        study.inspect(html, URL, {"scope": [TEXT]}, EXAMPLE, SOURCE)
    assert study.inspect(html, URL, {})[0]["suggestion"] == "VERIFY"
    independent = html.replace(' name="pair"', '')
    assert study.inspect(independent, URL, {"scope": [TEXT]}, EXAMPLE, SOURCE)[0]["desk_passage"]
    unrelated = html.replace('class="study-answer"', 'class="faq"')
    assert study.inspect(unrelated, URL, {"scope": [TEXT]}, EXAMPLE, SOURCE)[0]["desk_passage"]


def test_skip_navigation_and_keep_nested_lists_in_their_section():
    html = example_html().replace("</main>", """
        <nav><h2 id="menu">Links</h2><ol></ol></nav>
        <section id="flow"><h2>Start here</h2><h3>Inputs</h3><ol></ol></section>
        <h2 id="trace">Evidence</h2><details><summary>Reveal</summary><table></table></details>
        </main>""")
    rows = study.inspect(html, URL, {})
    assert [(r["anchor"], r["suggestion"]) for r in rows] == [
        ("scope", "VERIFY"), ("flow", "VISUALIZE"), ("trace", "KEEP")]


def test_only_explicit_reviewed_html_can_join_the_inventory(tmp_path, monkeypatch):
    monkeypatch.setattr(atlas, "REPO_DIR", tmp_path)
    path = tmp_path / "labs/enterprise-context/atp/index.html"
    path.parent.mkdir(parents=True)
    meta = dict(permalink="/labs/enterprise-context/atp/", status="reviewed", verified=True, study_example=EXAMPLE)
    for change in ({}, {"study_example": None}, {"verified": False}, {"status": "draft"},
                   {"sitemap": False}, {"robots": "noindex,follow"}):
        path.write_text("---\n" + json.dumps({**meta, **change}) + "\n---\n")
        assert bool(list(atlas.study_pages())) == (not change)


def test_published_example_uses_only_the_reviewed_anchor():
    site = ROOT / "_site"
    if not (site / "index.html").is_file():
        pytest.skip("Requires a production build")
    body = (site / "labs/enterprise-context/atp/index.html").read_text()
    content = json.loads((site / "assets/decision-evidence.json").read_text())
    page, = [p for p in content["pages"] if p["url"] == URL]
    section, = page["sections"]
    source = ROOT / "labs/enterprise-context/atp/index.html"
    fm, _, _ = study.parse_frontmatter(source)
    example = fm["study_example"]
    records = study.site_review.coverage.register(example["registry"])
    ref, = [s for s in records if s["id"] == example["source"] and s["status"] == "source_verified"]
    rows = study.inspect(body, URL, {section["anchor"]: section["paragraphs"]}, example, ref["url"])
    block, = [r for r in rows if r["anchor"] == example["anchor"]]
    assert block["signals"] == ["details", "table"]


def test_reviewed_atlas_comparisons_reach_plain_text_readers():
    text = (ROOT / "llms-full.txt").read_text()
    indexed = set(atlas.discover_atlas_articles())
    assert "atlas/concepts/retry-and-error-handling.md" in indexed
    for item in json.loads((ROOT / "tests/fixtures/study_examples.json").read_text()):
        if item["file"] not in indexed:
            continue
        fm, body = atlas.parse_frontmatter(ROOT / item["file"])
        if "{% include study-comparison.html %}" not in body:
            continue
        example = fm["study_example"]
        url = atlas.canonical_url(fm["permalink"]) + "#" + item["anchor"]
        section = text.split(url + "\n\n", 1)[1].split("\n## ", 1)[0]
        assert example["description"] in section and example["citation"] in section
        assert all(answer in section for answer in item["answers"])


def test_every_shared_comparison_has_independent_visual_expectations():
    fixtures = json.loads((ROOT / "tests/fixtures/study_examples.json").read_text())
    registered = {row["file"]: row for row in fixtures if "plots" in row}
    sources = {p.relative_to(ROOT).as_posix()
               for area in ("_blog", "atlas") for p in (ROOT / area).rglob("*.md")
               if "{% include study-comparison.html %}" in p.read_text()}
    assert sources == set(registered)
    assert len({row["anchor"] for row in fixtures}) == len(fixtures)
    for file, row in registered.items():
        fm, _, _ = study.parse_frontmatter(ROOT / file)
        example = fm["study_example"]
        choices = example["cases"]
        assert len(choices) == len(row["plots"]) == len(row["answers"]), file
        assert len(set(row["plots"])) > 1, file
        assert len({c["label"] for c in choices}) == len(choices), file
        assert ("reference" in row) == ("benchmark" in example), file
        if "benchmark" in example:
            assert example["mode"] == "measure" and not example.get("remainder"), file
            assert 0 < example["benchmark"] <= example["maximum"], file
            assert row["reference"]["label"] == f'{example["benchmark_label"]} {example["benchmark"]}', file


def test_worked_examples_match_ask_and_visible_sources():
    site = ROOT / "_site"
    if not (site / "index.html").is_file():
        pytest.skip("Requires a production build")
    examples = json.loads((ROOT / "tests/fixtures/study_examples.json").read_text())
    coverage = study.site_review.inventory()
    pages = {}
    for case in examples:
        fm, _, _ = study.parse_frontmatter(ROOT / case["file"])
        path = fm["permalink"]
        assert fm["study_example"]["anchor"] == case["anchor"]
        pages[path] = {"source": case["file"]}
    result = study.scan(ROOT, {"pages": pages}, coverage)
    assert len(result["articles"]) == len(examples)
    for page in result["articles"]:
        case, = [c for c in examples if c["file"] == page["file"]]
        block, = [b for b in page["blocks"] if b["anchor"] == case["anchor"]]
        assert "details" in block["signals"] and block["desk_passage"]
        assert page["in_inventory"] and page["in_desk"]
        parsed = study.StudyPage()
        parsed.feed((site / page["route"].strip("/") / "index.html").read_text())
        assert parsed.ids[case.get("original", case["anchor"])] == 1
        if case["file"].endswith(".md"):
            # A new example must not narrow an existing article to a single Ask passage.
            inventory = json.loads((site / "ai/verified-pages.json").read_text())
            row, = [r for r in inventory["entries"] if r["url"] == study.desk.ORIGIN + page["route"]]
            assert "study_anchor" not in row
