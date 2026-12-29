"""Research references must remain visible, attributable and safe to follow."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('dataset_pages', ROOT / 'bin/generate_dataset_pages.py')
generator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)


def test_ce_references_match_data_and_preserve_source_boundary():
    for number in range(1, 5):
        source = ROOT / f'datasets/LLM-prompts/CE-0{number}.json'
        output = ROOT / f'datasets/view/LLM-prompts/CE-0{number}.md'
        data = json.loads(source.read_text())
        section = generator.research_references(source.read_text())
        assert section in output.read_text()
        assert data['research_basis']['source_note'] in section
        assert '<a href="https://' in section


def test_references_escape_text_deduplicate_and_reject_unsafe_urls():
    data = {'research_basis': {'source_note': '<review>', 'key_findings': [
        {'sources': ['https://example.org/a?x=1&y=2', 'https://example.org/a?x=1&y=2',
                     'javascript:alert(1)', 'https://user:password@example.org/', 'https://example.org/a\nb']}]}}
    result = generator.research_references(json.dumps(data))
    assert '&lt;review&gt;' in result
    assert result.count('<li>') == 1
    assert 'href="https://example.org/a?x=1&amp;y=2"' in result
    assert 'javascript:' not in result and 'password' not in result


def test_entry_lead_preserves_intent_and_quotes_decision_as_text():
    lead = generator.entry_lead("demo", "a", "Compare A & B", '{"intent":"Compare A & B"}')
    assert "<strong>Purpose</strong>" in lead and lead.count("Compare A &amp; B") == 1
    question = generator.entry_lead("ams", "a", "Review", '{"design_question":["What <fails>?"]}')
    assert "Review" in question and "What &lt;fails&gt;?" in question
    assert "What <fails>" not in question
    for raw in ("invalid", "null", "[]", '{"intent":"other"}', '{"design_question":["one","two"]}'):
        assert generator.entry_lead("demo", "a", "X", raw) == '<div class="neub-card dataset-entry-lead">X</div>\n\n'
    assert generator.entry_lead("demo", "a", "", "{}") == ""


def test_reader_notes_are_escaped_and_do_not_override_the_raw_record():
    fragment = generator.entry_lead("TRIZ-bytes", "t", "Use it",
                                    '{"anti_patterns":["<risk>","another"]}', "<check>")
    assert "&lt;risk&gt;" in fragment and "&lt;check&gt;" in fragment
    assert "<risk>" not in fragment and "<check>" not in fragment
    assert "Risk to check" not in generator.entry_lead("TRIZ-bytes", "t", "Text", '{"anti_patterns":[]}')


def test_regenerate_in_isolation_and_compare_every_record(tmp_path, monkeypatch):
    import html
    import re
    import shutil
    import yaml

    catalog = tmp_path / "datasets"
    shutil.copytree(ROOT / "datasets", catalog, ignore=shutil.ignore_patterns("*.md"))
    landing = catalog / "index.md"
    landing.write_text("curated page")
    monkeypatch.setattr(generator, "DATASETS_DIR", catalog)
    assert generator.main(preserve_landing=True) == 0
    assert landing.read_text() == "curated page"
    for file in catalog.rglob("*.md"):
        if file != landing:
            assert file.read_bytes() == (ROOT / file.relative_to(tmp_path)).read_bytes(), file
    for entry in generator.load_manifest()["entries"]:
        file = catalog / "view" / entry["dataset"] / (entry["id"] + ".md")
        source = file.read_text()
        front = yaml.safe_load(source.split("---", 2)[1])
        for field in ("title", "description"):
            assert html.unescape(front[field]) == front[field], (file, field)
        encoded = re.search(r'<code class="language-json">(.*?)</code>', source, re.S)
        assert html.unescape(encoded[1]) == (catalog / entry["path"]).read_text()
        assert f'href="/datasets/{entry["path"]}"' in source
        assert f'<h1 class="dataset-hero__title">{generator.esc(entry["title"])}</h1>' in source
