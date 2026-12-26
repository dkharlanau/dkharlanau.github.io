import json

import pytest

from scripts.build_decision_evidence import AUTHOR, ORIGIN, build

URL = ORIGIN + "/blog/example/"
QUOTE = "The receiver's record is the first place I would look for the business outcome after a timeout."


def fixture(tmp_path, body, **overrides):
    page = tmp_path / "blog/example/index.html"
    page.parent.mkdir(parents=True)
    page.write_text(f'<link rel="canonical" href="{URL}"><main><h2 id="check">What happened?</h2>{body}</main>')
    ai = tmp_path / "ai"
    (ai / "rag").mkdir(parents=True)
    row = dict(url=URL, title="Example", status="reviewed", verified=True, author=AUTHOR, type="_blog")
    (ai / "verified-pages.json").write_text(json.dumps({"entries": [{**row, **overrides}]}))
    (ai / "rag/decisions.json").write_text(json.dumps({"entries": [{"url": URL + "#check", "excerpt": QUOTE}]}))


def test_paragraph_lists_and_nested_heading_keep_visible_typography(tmp_path):
    exact = QUOTE.replace("'", "’")
    fixture(tmp_path, f'<h3 id="nested">First check</h3><p>{exact}</p><aside><p>{exact}</p></aside>'
                      '<p>Before retrying check:</p><ul><li>the request at the receiver</li>'
                      '<li>the key, its lifetime and the recovery procedure</li></ul>')
    data = build(tmp_path)
    assert data["decisions"][0]["excerpt"] == exact
    section, = data["pages"][0]["sections"]
    assert section["anchor"] == "nested"
    assert len(section["paragraphs"]) == 2
    assert section["paragraphs"][1].startswith("Before retrying check: the request")


@pytest.mark.parametrize("change", [{"verified": False}, {"status": "draft"}, {"author": ""}, {"type": "datasets"}])
def test_changed_eligibility_stops_build(tmp_path, change):
    fixture(tmp_path, f"<p>{QUOTE}</p>", **change)
    with pytest.raises(ValueError):
        build(tmp_path)


@pytest.mark.parametrize("body", [
    f'<meta name="robots" content="noindex"><p>{QUOTE}</p>',
    f'<link rel="canonical" href="{ORIGIN}/"><p>{QUOTE}</p>',
    f'<p hidden>{QUOTE}</p>', f'<aside><p>{QUOTE}</p></aside>', f'<p>{QUOTE}</p>' * 2,
    f'<p id="check">{QUOTE}</p>', f'<h2 id="other">Other</h2><p>{QUOTE}</p>', '<p>Changed.</p>',
])
def test_missing_duplicate_hidden_or_changed_evidence_stops_build(tmp_path, body):
    fixture(tmp_path, body)
    with pytest.raises(ValueError):
        build(tmp_path)
