import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
from zipfile import ZipFile

import pytest
import yaml

from scripts.check_agent_discovery import check
from scripts.pack_agent_workspace import pack
from scripts.pack_prototype_skill import FILES, SKILL

ROOT = Path(__file__).resolve().parents[1]


def test_skill_map_is_complete_and_corresponds_to_instructions():
    catalog = json.loads((ROOT / 'ai/skill-map.json').read_text())
    files = {p.parent.name: p for p in (ROOT / 'agent-skills/skills').glob('*/SKILL.md')}
    assert files.keys() == catalog['skills'].keys()
    for name, src in files.items():
        record = catalog['skills'][name]
        assert ROOT / record['path'] == src
        assert record['sha256'] == hashlib.sha256(src.read_bytes()).hexdigest()
    for workflow in catalog['workflows']:
        assert set(workflow['skills']) <= files.keys()
    assert set(catalog['profiles']) == {p.stem for p in (ROOT / 'agent-skills/profiles').glob('*.yml')}


def test_hidden_file_and_integrity_guards(tmp_path):
    directory = tmp_path / '.well-known/agent-skills'
    directory.mkdir(parents=True)
    (tmp_path / 'ai').mkdir()
    (tmp_path / 'ai/skill-map.json').write_text('{}')
    (directory / 'skill-map.md').write_bytes(b'test')
    record = {'url': 'https://dkharlanau.github.io/.well-known/agent-skills/skill-map.md',
              'sha256': hashlib.sha256(b'test').hexdigest()}
    (directory / 'index.json').write_text(json.dumps({'skills': [record]}))
    check(tmp_path)
    hidden = tmp_path / 'ai/.unexpected'
    hidden.write_text('example')
    with pytest.raises(ValueError, match='Unexpected hidden file'):
        check(tmp_path)
    hidden.unlink()
    (directory / 'skill-map.md').write_text('changed')
    with pytest.raises(ValueError, match='checksum'):
        check(tmp_path)


def test_public_roles_and_rendered_formats_agree():
    identity = yaml.safe_load((ROOT / '_data/identity.yml').read_text())
    resume = yaml.safe_load((ROOT / '_data/resume.yml').read_text())
    role = resume['canonical_role']
    assert role['profile'] == identity['canonical_url']
    assert role['organization'] == identity['role']['organization']
    assert role['title'] == identity['role']['title'] == resume['schema']['jobTitle']
    assert 'headline_candidates' not in resume
    site = ROOT / '_site'
    if not site.exists():
        pytest.skip('Rendered profile needs a Jekyll build')
    check(site)
    assert yaml.safe_load((site / 'ai/resume.yml').read_text()) == json.loads((site / 'ai/resume.json').read_text())
    for route in ['index.html', 'cv/index.html', 'about/index.html', 'atlas/maps/procure-to-pay-map/index.html']:
        head = (site / route).read_text().split('</head>')[0]
        for url in ['ai/site-profile.json', 'ai/ai-search-profile.json', '.well-known/agent-skills/index.json']:
            assert head.count(f'href="https://dkharlanau.github.io/{url}"') == 1


def test_workspace_uses_only_its_bundled_files(tmp_path, monkeypatch):
    if not (ROOT / '.git').exists() or not shutil.which('node'):
        pytest.skip('Workspace export needs a Git checkout and Node.js')
    monkeypatch.delenv('SAP_ATLAS_DATA_DIR', raising=False)
    monkeypatch.delenv('SAP_ASSESSMENT_DATA_DIR', raising=False)
    path = tmp_path / 'kit.zip'
    pack(path)
    with ZipFile(path) as kit:
        for link in re.findall(r'\]\(([^)]+)\)', kit.read('SKILL-MAP.md').decode()):
            assert link in kit.namelist()
        for item in json.loads(kit.read('ai/skill-map.json'))['skills'].values():
            assert hashlib.sha256(kit.read(item['path'])).hexdigest() == item['sha256']
        for name in FILES:
            assert kit.read((SKILL / name).as_posix()) == (ROOT / SKILL / name).read_bytes()
        guide = kit.read('DECISION-REVIEW.md').decode()
        for entry in json.loads(kit.read('ai/rag/decisions.json'))['entries']:
            assert '> ' + entry['excerpt'] in guide
            assert '(' + entry['url'] + ')' in guide
            assert entry['check'] in guide
            for field in ('scenario', 'probe_a', 'probe_b', 'tradeoff', 'reconsider'):
                assert entry['exercise'][field] in guide
        kit.extractall(tmp_path)
    for server in ['sap-assessment-mcp', 'sap-diagnostics-mcp']:
        subprocess.run(['node', 'test/protocol-smoke.js'], cwd=tmp_path / 'mcp' / server,
                       check=True, timeout=30)
