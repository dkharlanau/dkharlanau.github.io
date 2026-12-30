"""Test the exact paper-only admission screen, not an inference server."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
import re
import pytest

ARTICLE = Path(__file__).resolve().parents[1] / 'labs/ai-ready/video-lessons/llm-admission-control.md'


def fixture():
    text = ARTICLE.read_text()
    match = re.search(r'(?ms)^~~~python\n(def screen\(outstanding, candidate_tokens, request_cap=3, prefill_cap=9000\):.*?^print\("11 two-limit admission checks passed"\))\n~~~', text)
    assert match, 'exact published two-limit example missing'
    out, ns = StringIO(), {}
    with redirect_stdout(out):
        exec(compile(match.group(1), str(ARTICLE), 'exec'), ns)
    assert out.getvalue().strip() == '11 two-limit admission checks passed'
    return ns['screen']


def test_count_and_prefill_limits_independently():
    screen = fixture()
    count = 0
    for phase1, phase2, a, b, candidate, reqcap, tokcap in product(
        ('prefill','decode'), ('prefill','decode'), (1000,4000), (2000,6000),
        (1000,3000,5000), (1,2,3,4), (3000,6000,9000,15000)
    ):
        snapshot = (('A',phase1,a,a//2 if phase1=='prefill' else a),
                    ('B',phase2,b,b//2 if phase2=='prefill' else b))
        issues = screen(snapshot,candidate,reqcap,tokcap)
        remaining_slots = reqcap-2
        available_tokens = tokcap - (a if phase1=='prefill' else 0) - (b if phase2=='prefill' else 0)
        assert ('request ceiling' in issues) == (remaining_slots < 1)
        assert ('prefill ceiling' in issues) == (available_tokens < candidate)
        assert (not issues) == (remaining_slots >= 1 and available_tokens >= candidate)
        count += 1
    assert count == 768


def test_conservative_progress_and_phase_transition():
    screen = fixture()
    for progress in (0,1,1000,5000,5999,6000):
        assert screen((('a','prefill',6000,progress),),4000) == ('prefill ceiling',)
    assert screen((('a','decode',6000,6000),),4000) == ()
    assert screen((('a','decode',6000,6000),),4000,1) == ('request ceiling',)


@pytest.mark.parametrize('snapshot,candidate,reqcap,tokcap', [
    ((),0,3,9000), ((),True,3,9000), ((),1,0,9000), ((),1,3,0),
    ((('x','prefill',200,0),('x','decode',300,300)),1,3,9000),
    ((('x','unknown',200,0),),1,3,9000),
    ((('x','prefill',0,0),),1,3,9000),
    ((('x','prefill',200,-1),),1,3,9000),
    ((('x','prefill',200,201),),1,3,9000),
])
def test_invalid_accounting(snapshot,candidate,reqcap,tokcap):
    with pytest.raises(ValueError):
        fixture()(snapshot,candidate,reqcap,tokcap)
