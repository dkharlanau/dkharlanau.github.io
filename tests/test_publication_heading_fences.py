import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from check_knowledge_publication_contract import count_page_headings


def test_comments_in_fenced_code_are_not_page_headings():
    text = '# A real heading\n\n~~~python\n# A code comment\n~~~\n\n```python\n# Another comment\n```\n'
    assert count_page_headings(text) == 1


def test_real_second_heading_is_detected():
    assert count_page_headings('# First\n```\n# example\n```\n# Second\n') == 2


def test_unreviewed_noindex_page_is_not_a_strict_publication():
    from check_knowledge_publication_contract import strict_page
    front = {'verified': False, 'status': 'needs_verification',
             'robots': 'noindex,follow', 'sitemap': False}
    assert not strict_page(front)


def test_content_quality_ignores_fenced_heading_examples():
    from content_quality import without_fenced_code
    body = '# Page\n## Section\n~~~python\n# Python comment\n~~~\n### Subsection\n'
    assert without_fenced_code(body) == '# Page\n## Section\n### Subsection'
