"""Check the exact published plan-review example without executing any package."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
import pytest

ARTICLE = Path(__file__).resolve().parents[1] / 'labs/ai-ready/video-lessons/agent-skills-supply-chain.md'


def fixture():
    text = ARTICLE.read_text()
    match = re.search(r'(?ms)^```python\n(def review\(plan\):.*?^    print\(f"\{label\}: \{review\(plan\)\}"\))\n```', text)
    assert match, 'published scope decision fixture missing'
    ns = {}
    out = StringIO()
    with redirect_stdout(out):
        exec(compile(match.group(1), str(ARTICLE), 'exec'), ns)
    assert out.getvalue().splitlines() == [
        'reviewed plan: eligible for a restricted test',
        'helper changed: hold: unreviewed version or missing dependency',
        'writes elsewhere: hold: unexpected writes',
        'network requested: hold: unexpected network',
        'network not stated: hold: unknown network',
    ]
    return ns['review'], ns['candidate']


@pytest.mark.parametrize('field', ['versions', 'reads', 'writes', 'network'])
def test_unknown_declaration_is_not_an_empty_allowance(field):
    review, candidate = fixture()
    assert review({k: v for k, v in candidate.items() if k != field}) == f'hold: unknown {field}'


@pytest.mark.parametrize('field,extra', [('reads', 'third.csv'), ('writes', 'archive.csv'), ('network', 'outside.example.test')])
def test_additional_declared_capability_holds_plan(field, extra):
    review, candidate = fixture()
    assert review(dict(candidate, **{field: candidate[field] | {extra}})) == f'hold: unexpected {field}'


def test_missing_or_extra_dependency_holds_even_for_same_read_scope():
    review, candidate = fixture()
    reason = 'hold: unreviewed version or missing dependency'
    assert review(dict(candidate, versions={'compare@1.2'})) == reason
    assert review(dict(candidate, versions=candidate['versions'] | {'extra@1'})) == reason
    assert review(candidate) == 'eligible for a restricted test'
