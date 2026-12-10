import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from generate_incident_lab_artifacts import build


def test_incident_lab_builds_from_synthetic_cases():
    artifact = build()
    assert artifact["schema"] == "dkharlanau.incident_lab"
    assert artifact["count"] >= 4
    assert all(case["id"] for case in artifact["cases"])
    assert all(url.startswith("/atlas/") for case in artifact["cases"] for url in case["expected_atlas_urls"])


def test_incident_lab_committed_artifact_is_current():
    expected = build()
    committed = json.loads((REPO_ROOT / "ai/incident-lab.json").read_text(encoding="utf-8"))
    assert committed == expected


def test_incident_lab_rejects_missing_and_noindex_reference(tmp_path, monkeypatch):
    import pytest
    import generate_incident_lab_artifacts as generator

    original = json.loads(generator.SOURCE.read_text(encoding='utf-8'))
    original['cases'] = original['cases'][:1]
    original['cases'][0]['expected_atlas_urls'] = ['/atlas/diagnostics/example/']
    source = tmp_path / 'cases.json'
    source.write_text(json.dumps(original), encoding='utf-8')
    monkeypatch.setattr(generator, 'ROOT', tmp_path)
    monkeypatch.setattr(generator, 'SOURCE', source)
    with pytest.raises(ValueError, match='missing Atlas source'):
        generator.build()
    page = tmp_path / 'atlas/diagnostics/example.md'
    page.parent.mkdir(parents=True)
    page.write_text('---\nrobots: noindex,follow\n---\nDraft', encoding='utf-8')
    with pytest.raises(ValueError, match='excluded or redirects'):
        generator.build()
