"""Exact paper-only voltage measurement example, cross-checked by Kirchhoff balance."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from pathlib import Path
import re
import pytest

ARTICLE = Path(__file__).resolve().parents[1] / 'labs/from-electronics-to-product/what-the-circuit-is-doing.md'


def fixture():
    article = ARTICLE.read_text()
    match = re.search(r'(?ms)^~~~python\n(from fractions import Fraction as F\n\ndef parallel\(a, b\):.*?^print\("15 paper-only meter checks passed"\))\n~~~', article)
    assert match, 'exact published meter loading code missing'
    out, ns = StringIO(), {}
    with redirect_stdout(out):
        exec(compile(match.group(1), str(ARTICLE), 'exec'), ns)
    assert out.getvalue().splitlines()[-1] == '15 paper-only meter checks passed'
    return ns['compare']


def test_kirchhoff_current_balance_independent_of_parallel_reduction():
    compare = fixture()
    checked = 0
    for volts, top, bottom, meter in product((1, 3, 5), (1000, 10000, 1000000), (1000, 10000, 1000000), (1000, 1000000, 10000000)):
        open_v, loaded, source_r, error = compare(volts, top, bottom, meter)
        # Current from the top resistor equals both currents leaving the node.
        assert (volts-loaded)/top == loaded/bottom + loaded/meter
        assert (volts-open_v)/top == open_v/bottom
        assert F(0) < loaded < open_v < volts
        assert loaded == open_v*F(meter)/(source_r+F(meter))
        assert error == (open_v-loaded)/open_v
        checked += 1
    assert checked == 81


def test_exact_one_percent_boundary():
    compare = fixture()
    # 1 MΩ each => effective source resistance 500 kΩ.
    for ratio in (98, 99, 100):
        _, _, _, error = compare(5, 1_000_000, 1_000_000, ratio*500_000)
        assert (error <= F(1, 100)) == (ratio >= 99)
    assert compare(5, 1_000_000, 1_000_000, 99*500_000)[3] == F(1, 100)


@pytest.mark.parametrize('args', [(0,1,1,1),(5,0,1,1),(5,1,0,1),(5,1,1,0),(5,1,-1,1)])
def test_invalid_ideal_inputs(args):
    with pytest.raises(ValueError):
        fixture()(*args)
