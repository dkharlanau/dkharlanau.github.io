"""Regression contracts for source fixes found by the real production build."""
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
DESIGN_INPUTS = (
    "docs/design/kimi-code-prompt-martenweave-style.md",
    "docs/design/martenweave-style-adoption-brief.md",
)
SIGNAL = "_radar/2026-10-06-harness-engineering-software-factory-dru-knox.md"
TARGET = "/radar/harness-engineering-maintainability-human-judgment/"


def test_design_working_inputs_are_retained_but_excluded():
    config = yaml.safe_load((ROOT / "_config.yml").read_text())
    for path in DESIGN_INPUTS:
        assert (ROOT / path).is_file()
        assert path in config["exclude"]


def test_related_signal_uses_collection_slug_route():
    config = yaml.safe_load((ROOT / "_config.yml").read_text())
    assert config["collections"]["radar"]["permalink"] == "/radar/:slug/"
    assert (ROOT / "_radar/2026-09-17-harness-engineering-maintainability-human-judgment.md").is_file()
    source = (ROOT / SIGNAL).read_text()
    assert f"]({TARGET})" in source
    assert "/radar/2026-09-17-harness-engineering-maintainability-human-judgment/" not in source


def test_rendered_publication_boundary():
    site = ROOT / "_site"
    if not site.is_dir():
        pytest.skip("requires real Jekyll build")
    for path in DESIGN_INPUTS:
        assert not (site / path).exists()
        assert not (site / path.removesuffix(".md")).exists()
    target = site / TARGET.strip("/") / "index.html"
    assert target.is_file()
    signal = site / "radar/harness-engineering-software-factory-dru-knox/index.html"
    assert f'href="{TARGET}"' in signal.read_text()


def test_operator_files_stay_available_to_tools_but_out_of_pages():
    excluded = yaml.safe_load((ROOT / "_config.yml").read_text())["exclude"]
    for path in ("Gemfile", "Gemfile.lock", "bin", "config", "data/content-maintenance", "data/seo"):
        assert (ROOT / path).exists()
        assert path in excluded
        assert not (ROOT / "_site" / path).exists()
    # The local IndexNow dry run creates an ignored report beside the source.
    assert "indexnow-report.json" in excluded
    assert not (ROOT / "_site/indexnow-report.json").exists()


def test_rendered_dataset_reader_loads_only_on_detail_and_protected_pages():
    site = ROOT / "_site"
    if not (site / "index.html").is_file():
        pytest.skip("requires real Jekyll build")
    for page in site.rglob("*.html"):
        route = page.relative_to(site).as_posix()
        html = page.read_text()
        if route in {"index.html", "about/index.html", "cv/index.html"}:
            continue
        loaded = html.count('src="/assets/dataset-render.js')
        assert loaded == int(route.startswith("datasets/view/")), route
