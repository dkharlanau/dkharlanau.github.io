"""Check the lesson's normalized token categories independently of API calls."""
import itertools
import re
from pathlib import Path

import pytest

ARTICLE = Path(__file__).resolve().parents[1] / "labs/ai-ready/video-lessons/agent-caching-task-economics.md"


def load():
    text = ARTICLE.read_text().split("### Normalize a model usage report before calculating cost", 1)[1]
    code = re.search(r"~~~python\n(.*?)\n~~~", text, re.S).group(1)
    ns = {}
    exec(compile(code, "token_accounting.py", "exec"), ns)
    return ns


def test_published_checks(capsys):
    load()
    assert "11 accounting checks passed; no provider call." in capsys.readouterr().out


def test_equivalent_usage_contracts():
    ns = load()
    normalize, charge = ns["normalize"], ns["charge_micro"]
    for ordinary, read, write, output in itertools.product(range(6), repeat=4):
        a = normalize("inclusive", ordinary + read + write, read, write, output)
        b = normalize("separate", ordinary, read, write, output)
        assert a == b
        assert charge(a) == sum([ordinary * 10, read, write * 15, output * 40])


@pytest.mark.parametrize("value", [-1, None, True, 1.5, "12"])
@pytest.mark.parametrize("position", range(4))
def test_invalid_counts(value, position):
    normalize = load()["normalize"]
    args = [10, 2, 3, 4]
    args[position] = value
    with pytest.raises(ValueError):
        normalize("inclusive", *args)


def test_double_count_and_write_vs_read():
    ns = load()
    normalize, charge = ns["normalize"], ns["charge_micro"]
    ordinary = charge(normalize("inclusive", 12000, 0, 0, 500))
    write = charge(normalize("inclusive", 12000, 0, 8000, 500))
    hit = charge(normalize("inclusive", 12000, 8000, 0, 500))
    assert write > ordinary > hit
    assert write + hit == 248000 < 2 * ordinary
    assert charge(normalize("separate", 12000, 6000, 2000, 500)) - charge(
        normalize("inclusive", 12000, 6000, 2000, 500)) == 80000
