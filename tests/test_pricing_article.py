"""Run the actual compiler and browser-side rule tests as part of the site's existing CI."""
from pathlib import Path
import re
import subprocess
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "labs/enterprise-context/pricing/index.html"


def test_pricing_article_is_current():
    subprocess.run([sys.executable, "scripts/build_article.py", "pricing", "--check"], cwd=ROOT, check=True)
    page = PAGE.read_text(encoding="utf-8")
    anchors = """assessment-recall fast-model lead-decisions memory procedure-determination
    reference-conditions special-patterns anatomy configuration modern-s4-controls
    copy-repricing extensibility legacy-extensions cloud-extensions faq""".split()
    for anchor in anchors:
        assert page.count(f'id="pricing-{anchor}"') == 1
    ids = re.findall(r'\sid="([^"]+)"', page)
    assert len(ids) == len(set(ids))
    assert set(re.findall(r'href="#([^"]+)"', page)) <= set(ids)
    for pattern in ("€1,080", "€1,296", "+€216", "€180 net", "€36 VAT", "pricing-sources.json"):
        assert pattern in page
    assert page.count("<h1>") == 1
    assert page.count('class="dkv"') == 4
    assert "site.data.labs.enterprise_context.sources.pricing" in page


def test_article_engine_and_pricing_rules():
    tests = sorted((ROOT / "tests/article-engine").glob("*.test.mjs"))
    subprocess.run(["node", "--test", *tests], cwd=ROOT, check=True)


def test_lookup_projection_refers_to_existing_pricing_stages():
    graph = yaml.safe_load((ROOT / "_data/labs/enterprise_context/graphs/pricing.yml").read_text(encoding="utf-8"))
    stages = {s["id"] for s in graph["pricing_pipeline"]}
    engine = (ROOT / "assets/js/article-engine.js").read_text(encoding="utf-8")
    refs, = re.findall(r'data-stage-ref="([^"]+)"', engine)
    assert set(refs.split()) == {"PRC-STAGE-ACCESS", "PRC-STAGE-RECORD"}
    assert set(refs.split()) <= stages
