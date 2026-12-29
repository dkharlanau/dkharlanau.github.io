"""Regression cases for the local mixed-Markdown table review."""
from pathlib import Path
import subprocess
import sys


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "review_markdown_tables.py"


def run_review(tmp_path, output):
    source = tmp_path / "source"
    site = tmp_path / "site"
    source.mkdir()
    (site / "example").mkdir(parents=True)
    (source / "example.md").write_text(
        '---\npermalink: /example/\n---\n<div markdown="1">\n\n'
        '| Name | Value |\n|---|---|\n| one | two |\n\n</div>\n'
    )
    (site / "example" / "index.html").write_text(output)
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--source-dir", str(source), "--site-dir", str(site)],
        capture_output=True, text=True, check=False,
    )


def test_rendered_table_header_is_found(tmp_path):
    result = run_review(tmp_path, "<table><tr><th>Name</th><th>Value</th></tr><tr><td>one</td><td>two</td></tr></table>")
    assert result.returncode == 0
    assert "1 complete source tables checked" in result.stdout


def test_missing_rendered_table_is_an_error(tmp_path):
    result = run_review(tmp_path, "<p>| Name | Value |</p>")
    assert result.returncode == 1
    assert "rendered table cells, order or links differ" in result.stderr


def test_columns_in_wrong_order_are_an_error(tmp_path):
    result = run_review(tmp_path, "<table><tr><th>Value</th><th>Name</th></tr><tr><td>one</td><td>two</td></tr></table>")
    assert result.returncode == 1


def test_changed_cell_is_an_error(tmp_path):
    result = run_review(tmp_path, "<table><tr><th>Name</th><th>Value</th></tr><tr><td>one</td><td>wrong</td></tr></table>")
    assert result.returncode == 1
    assert "rendered table cells, order or links differ" in result.stderr


def test_changed_cell_link_is_an_error(tmp_path):
    source = tmp_path / "source"
    site = tmp_path / "site"
    source.mkdir()
    (site / "example").mkdir(parents=True)
    (source / "example.md").write_text(
        '---\npermalink: /example/\n---\n<div markdown="1">\n\n'
        '| Name | Value |\n|---|---|\n| [one](https://example.com/a) | two |\n\n</div>\n'
    )
    (site / "example" / "index.html").write_text(
        '<table><tr><th>Name</th><th>Value</th></tr>'
        '<tr><td><a href="https://example.com/other">one</a></td><td>two</td></tr></table>'
    )
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--source-dir", str(source), "--site-dir", str(site)],
        capture_output=True, text=True, check=False,
    )
    assert result.returncode == 1
