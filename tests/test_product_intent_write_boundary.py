"""Check a local conditional write, not a production ERP or authorization policy."""
import itertools
import re
import sqlite3
from contextlib import closing
from pathlib import Path

import pytest

ARTICLE = Path(__file__).resolve().parents[1] / "labs/ai-ready/video-lessons/product-intent-for-coding-agents.md"


def example():
    section = ARTICLE.read_text().split("### Enforce current intent at the write boundary", 1)[1]
    return re.search(r"~~~python\n(.*?)\n~~~", section, re.S).group(1)


def load(src=None):
    ns = {}
    exec(compile(src or example(), "confirm_current_version.py", "exec"), ns)
    return ns


def test_public_example(capsys):
    load()
    assert "Eleven conditional-update checks passed." in capsys.readouterr().out


def test_all_state_combinations():
    confirm = load()["confirm"]
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE orders(ref TEXT PRIMARY KEY, version INT, reviewed_version INT, status TEXT)")
        for version, reviewed, status, expected in itertools.product(
            (1, 2, 3), (None, 1, 2, 3), ("open", "confirmed"), (1, 2, 3)
        ):
            db.execute("DELETE FROM orders")
            db.execute("INSERT INTO orders VALUES ('x', ?, ?, ?)", (version, reviewed, status))
            eligible = status == "open" and version == reviewed == expected
            assert confirm(db, "x", expected) == int(eligible)
            assert db.execute("SELECT version, reviewed_version, status FROM orders").fetchone() == (
                version, reviewed, "confirmed" if eligible else status
            )
        assert confirm(db, "missing", 1) == 0


@pytest.mark.parametrize("before,after", [
    ("AND status = 'open'", ""),
    ("AND reviewed_version = version", ""),
    ("AND version = ?", "AND ? IS NOT NULL"),
])
def test_missing_predicate_is_rejected(before, after):
    src = example()
    assert src.count(before) == 1
    with pytest.raises(AssertionError):
        load(src.replace(before, after))
