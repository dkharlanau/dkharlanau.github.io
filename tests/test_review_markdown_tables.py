"""Mixed-Markdown comparison tests run without a Ruby installation."""
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

from scripts.review_markdown_tables import review

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "review_markdown_tables.py"
EXPECTED = "<table><tr><th>Name</th><th>Value</th></tr><tr><td>one</td><td>two</td></tr></table>"
EXPECTED_LINK = '<table><tr><th>Name</th><th>Value</th></tr><tr><td><a href="https://example.com/a">one</a></td><td>two</td></tr></table>'


def fixture(tmp_path, output, *, link=False):
    source = tmp_path / "source"
    site = tmp_path / "site"
    source.mkdir()
    (site / "example").mkdir(parents=True)
    name = "[one](https://example.com/a)" if link else "one"
    (source / "example.md").write_text(
        '---\npermalink: /example/\n---\n<div markdown="1">\n\n'
        f'| Name | Value |\n|---|---|\n| {name} | two |\n\n</div>\n'
    )
    (site / "example" / "index.html").write_text(output)
    return source, site


def test_rendered_table_is_found(tmp_path):
    source, site = fixture(tmp_path, EXPECTED)
    pages, count, failures = review(source, site, renderer=lambda _: [EXPECTED])
    assert (pages, count, failures) == (1, 1, [])


@pytest.mark.parametrize("output", [
    "<p>| Name | Value |</p>",
    "<table><tr><th>Value</th><th>Name</th></tr><tr><td>one</td><td>two</td></tr></table>",
    "<table><tr><th>Name</th><th>Value</th></tr><tr><td>one</td><td>wrong</td></tr></table>",
])
def test_missing_reordered_or_changed_table_is_an_error(tmp_path, output):
    source, site = fixture(tmp_path, output)
    _, _, failures = review(source, site, renderer=lambda _: [EXPECTED])
    assert any("rendered table cells, order or links differ" in error for error in failures)


def test_changed_cell_link_is_an_error(tmp_path):
    output = EXPECTED_LINK.replace("https://example.com/a", "https://example.com/other")
    source, site = fixture(tmp_path, output, link=True)
    _, _, failures = review(source, site, renderer=lambda _: [EXPECTED_LINK])
    assert any("rendered table cells, order or links differ" in error for error in failures)


def test_missing_renderer_is_an_error(tmp_path):
    source, site = fixture(tmp_path, EXPECTED)
    def unavailable(_):
        raise FileNotFoundError("bundle")
    _, _, failures = review(source, site, renderer=unavailable)
    assert any("Could not render source tables" in error for error in failures)


def bundled_kramdown_available():
    if shutil.which("bundle") is None:
        return False
    result = subprocess.run(
        ["bundle", "exec", "ruby", "-e", 'require "kramdown"; require "kramdown-parser-gfm"'],
        cwd=SCRIPT.parent.parent, capture_output=True, check=False,
    )
    return result.returncode == 0


@pytest.mark.skipif(not bundled_kramdown_available(), reason="Bundled Kramdown is unavailable")
def test_cli_uses_bundled_kramdown(tmp_path):
    source, site = fixture(tmp_path, EXPECTED)
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--source-dir", str(source), "--site-dir", str(site)],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "1 complete source tables checked" in result.stdout
