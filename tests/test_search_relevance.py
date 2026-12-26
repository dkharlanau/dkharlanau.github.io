"""Run the site search scorer on small, stable relevance fixtures."""
from pathlib import Path
import shutil
import subprocess

import pytest


def test_search_short_codes_and_compound_queries():
    node = shutil.which("node")
    if not node:
        pytest.skip("The site search runs on JavaScript")
    source = (Path(__file__).parents[1] / "search/index.md").read_text(encoding="utf-8")
    start = source.index("function tokenize(")
    end = source.index("function sectionFor(", start)
    checks = """
const assert = require('node:assert/strict');
assert.deepEqual(tokenize('Who should approve a refund?'), ['approve', 'refund']);
assert.deepEqual(tokenize('Can I retry an order after a timeout?'), ['retry', 'order', 'after', 'timeout']);
assert.deepEqual(tokenize('IDoc status 03'), ['idoc', 'status', '03']);
assert.deepEqual(tokenize('IT'), ['it']);
assert.equal(score({ title: 'Who should remove old SAP access?' }, tokenize('Who should approve a refund?')), 0);
const course = { title: 'From Sensor to Enterprise', description: 'Industrial AI with ESP32' };
const rank = (page, query) => score(page, tokenize(query));
assert.ok(rank(course, 'Industrial AI') > rank({ title: 'AI Engineering' }, 'industrial ai'));
assert.equal(rank({ title: 'Failed handover', description: 'training' }, 'AI'), 0);
assert.equal(rank({ title: 'Common issues', intent: 'summary' }, 'MM'), 0);
assert.equal(rank({ title: 'IDoc 103' }, '03'), 0);
assert.ok(rank({ title: 'IDoc status 03' }, '03') > 0);
assert.ok(rank({ title: 'IDoc status codes 02, 03' }, 'idoc status 03') >
          rank({ title: 'Outbound IDoc stuck in status 30 or missing after 03?' }, 'idoc status 03'));
assert.ok(rank({ title: 'S/4HANA orders' }, 'S/4') > 0);
assert.ok(rank({ title: 'SAP Architect' }, 'architect') >
          rank({ title: 'Solution Architecture' }, 'architect'));
assert.ok(rank({ title: 'Support', expertise: ['ai'] }, 'AI') > 0);
"""
    subprocess.run([node, "-e", source[start:end] + checks], check=True)
