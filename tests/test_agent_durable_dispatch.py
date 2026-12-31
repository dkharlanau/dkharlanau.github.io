"""Exercise the public admission rehearsal, including its interrupted states."""
import re
from pathlib import Path

import pytest


ARTICLE = Path(__file__).resolve().parents[1] / "labs/ai-ready/video-lessons/agent-platform-beyond-model-harness.md"


def example():
    after = ARTICLE.read_text().split("### Recover an accepted job that was never dispatched", 1)[1]
    return re.search(r"~~~python\n(.*?)\n~~~", after, re.S).group(1)


def test_public_rehearsal(capsys):
    exec(compile(example(), "admission.py", "exec"), {})
    assert "Ten admission and dispatch checks passed" in capsys.readouterr().out


@pytest.mark.parametrize("before,after", [
    ('db.execute("INSERT INTO jobs VALUES (?, \'waiting\')", (job,))',
     'db.execute("INSERT INTO jobs VALUES (?, \'waiting\')", (job,))\n        db.commit()'),
    ('"SELECT job FROM outbox WHERE sent = 0 ORDER BY job"',
     '"SELECT job FROM outbox ORDER BY job"'),
    ('notices.append(job)  # broker accepts this notice in the rehearsal',
     'with db:\n            db.execute("UPDATE outbox SET sent = 1 WHERE job = ?", (job,))\n        notices.append(job)'),
    ('notices.append(job)  # broker accepts this notice in the rehearsal',
     'if job not in notices:\n            notices.append(job)'),
])
def test_rehearsal_rejects_known_bad_assumptions(before, after):
    src = example()
    assert src.count(before) == 1
    with pytest.raises(AssertionError):
        exec(compile(src.replace(before, after), "admission_mutant.py", "exec"), {})
