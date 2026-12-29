import subprocess

from scripts.optimize_pages import PROTECTED, compact, compact_html, compact_json, unused_candidates


def test_only_safe_whitespace_removed():
    script = '<script>const s = " a   b ";\n// line\nrun()</script>'
    body = '<body><pre>   a\n  b </pre><b>Some</b> <i>words</i><textarea>  a\n</textarea></body>'
    ld = r'{ "a": "x   y", "z": "\u003c/script\u003e", "n": 1.2300 }'
    source = '<head>\n  <title> A  B </title>\n' + script + '\n<script type="application/ld+json">' + ld + '</script>\n</head>' + body
    result = compact_html(source)
    assert result.startswith('<head><title> A  B </title>' + script)
    assert result.endswith('</script></head>' + body)
    assert compact_json(ld) == r'{"a":"x   y","z":"\u003c/script\u003e","n":1.2300}'
    assert compact_json(ld) in result
    assert compact_html(result) == result


def test_protected_pages_and_non_export_files_are_unchanged(tmp_path):
    original = b'<head>\n   <title>T</title>\n</head>'
    for name in PROTECTED | {'other.html'}:
        file = tmp_path / name
        file.parent.mkdir(exist_ok=True)
        file.write_bytes(original)
    (tmp_path / 'ai').mkdir()
    for name in ('verified-pages', 'markdown-clusters'):
        (tmp_path / 'ai' / (name + '.json')).write_text('[ 1 ]')
    assert compact(tmp_path) == {'.html': 5, '.json': 2}
    assert compact(tmp_path) == {}
    assert all((tmp_path / name).read_bytes() == original for name in PROTECTED)
    assert (tmp_path / 'ai/verified-pages.json').read_text() == '[ 1 ]'


def test_report_never_deletes_assets(tmp_path):
    subprocess.run(['git', 'init', '-q', str(tmp_path)], check=True)
    site = tmp_path / '_site'
    directory = site / 'assets'
    directory.mkdir(parents=True)
    for name in ('built', 'source', 'unused'):
        (directory / (name + '.png')).write_bytes(bytes(16000))
    (site / 'index.html').write_text('built.png')
    (tmp_path / 'design.yml').write_text('source.png')
    subprocess.run(['git', 'add', 'design.yml'], cwd=tmp_path, check=True)
    assert unused_candidates(site, tmp_path) == [{'path': 'assets/unused.png', 'bytes': 16000}]
    assert len(list(directory.iterdir())) == 3


def test_structural_indent_preserves_preformatted_fragments_and_inline_spacing():
    block = "<div>\n    <section>\n      <p>Hello <b>world</b> !</p>\n    </section>\n  </div>"
    assert compact_html(block).startswith("<div>\n<section>\n<p>Hello <b>world</b> !</p>")
    for tag in ("pre", "template", "textarea", "code", "svg"):
        protected = f"<{tag}>{block}</{tag}>"
        assert compact_html(protected) == protected


def test_keep_whitespace_after_escaped_text():
    source = "<section>&lt;/section&gt;\n\n  <div>Title</div></section>"
    assert compact_html(source) == source
