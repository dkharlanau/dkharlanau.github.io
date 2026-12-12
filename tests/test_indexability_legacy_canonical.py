import csv
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def _page(title: str, canonical: str, robots: str) -> str:
    return f'''<!doctype html>
<html><head>
<title>{title}</title>
<meta name="description" content="A complete test description for indexability audit behavior." />
<meta name="robots" content="{robots}" />
<link rel="canonical" href="{canonical}" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="A complete test description for indexability audit behavior." />
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebPage"}}</script>
</head><body><h1>{title}</h1><p>Legacy canonical regression fixture.</p></body></html>'''


def test_noindex_legacy_alias_may_share_primary_canonical(tmp_path: Path) -> None:
    site = tmp_path / "_site"
    canonical_url = "https://dkharlanau.github.io/primary/"
    primary = site / "primary"
    legacy = site / "legacy"
    primary.mkdir(parents=True)
    legacy.mkdir(parents=True)
    (primary / "index.html").write_text(
        _page("Primary page", canonical_url, "index,follow"), encoding="utf-8"
    )
    (legacy / "index.html").write_text(
        _page("Primary page", canonical_url, "noindex,follow"), encoding="utf-8"
    )

    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "audit_indexability.py"),
            "--site-dir",
            str(site),
            "--repo-dir",
            str(tmp_path),
            "--output-dir",
            str(tmp_path / "reports"),
            "--fail-on-critical",
        ],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    assert "Duplicate canonical" not in result.stdout


def test_indexability_audit_resolves_real_links_and_preserves_file_suffixes(tmp_path: Path) -> None:
    site = tmp_path / "_site"
    lab = site / "lab"
    lab.mkdir(parents=True)
    (tmp_path / "other-name.md").write_text(
        "---\npermalink: /lab/\nstatus: reviewed\nverified: true\n---\n", encoding="utf-8"
    )
    (lab / "toolkit.json").write_text("{}", encoding="utf-8")
    content = _page("Toolkit", "https://dkharlanau.github.io/lab/", "index,follow")
    links = """
    <a href="/lab/#tools">Tools</a>
    <a href="toolkit.json?v=1">Manifest</a>
    <a href="missing.json">Missing</a>
    <script>const text = '<a href="/example/">Sample</a>'</script>
    """
    (lab / "index.html").write_text(content.replace("</body>", links + "</body>"), encoding="utf-8")
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "audit_indexability.py"),
         "--site-dir", str(site), "--repo-dir", str(tmp_path), "--output-dir", str(tmp_path)],
        check=True,
    )
    with next(tmp_path.glob("indexability-audit-*.csv")).open(encoding="utf-8") as report:
        row = next(csv.DictReader(report))
    assert row["source_status"] == "reviewed"
    assert row["source_verified"] == "true"
    assert row["internal_links"] == "3"
    assert row["broken_local_links"] == "1"


def test_duplicate_indexable_titles_are_critical_even_with_other_findings(tmp_path: Path) -> None:
    site = tmp_path / "_site"
    for name in ("one", "two"):
        folder = site / name
        folder.mkdir(parents=True)
        (folder / "index.html").write_text(
            _page("Same title", f"https://dkharlanau.github.io/{name}/", "index,follow"), encoding="utf-8"
        )
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "audit_indexability.py"),
         "--site-dir", str(site), "--repo-dir", str(tmp_path), "--fail-on-critical"],
        text=True, capture_output=True,
    )
    assert result.returncode != 0
    assert "Duplicate title 'Same title'" in result.stdout
