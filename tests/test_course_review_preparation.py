from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import ai_search_trust_loop as trust


def test_reviewed_course_has_indexable_metadata_and_sidecars():
    paths = ['', 'foundations/', 'connected-systems/', 'reliable-systems/', 'production/']
    intents = trust.load_intents()
    relations = yaml.safe_load((ROOT / '_data/labs/semantic_relations.yml').read_text())['routes']
    proposed = []
    for suffix in paths:
        route = '/labs/ai-ready/engineering-course/' + suffix
        path = ROOT / route.lstrip('/') / 'index.md'
        front = yaml.safe_load(path.read_text().split('---', 2)[1])
        assert front['verified'] is True and front['status'] == 'reviewed'
        assert front['robots'] == 'index,follow' and front['sitemap'] is True
        assert trust.ROUTE_ENTITY[route] == 'ai-architecture'
        assert len(relations[route]) >= 2
        assert all(item['to'] in ['/labs/ai-ready/', '/atlas/ai-operations/ai-agent-for-sap-support/', '/atlas/ai-operations/authorization-aware-ai-for-sap/'] for item in relations[route])
        proposed.append(intents[route])
        assert (ROOT / trust.sidecar_path(route).lstrip('/')).exists()
    assert len(set(proposed)) == len(paths)


def test_promotion_generator_does_not_count_code_comments_as_headings():
    assert trust.source_h1_count('# Page\n~~~python\n# Code comment\n~~~\n') == 1
    assert trust.source_h1_count('# Page\n~~~python\n# Code comment\n~~~\n# Second page heading\n') == 2
