"""Cheap contract checks. The frozen full-corpus experiment runs on demand."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from library_evidence import (Library, REGISTER, Source, accepted, open_work,
                              passages, reader_eligible, register_matches, verify_claim)
from lib.content_model import make_page


def source(path, eligible, text):
    return Source(path, '/demo/', 'reviewed' if eligible else 'draft', eligible,
                  'Markdown', text, list(passages(text)))


class EvidenceContract(unittest.TestCase):
    def test_review_boundary_before_ranking_and_unrelated_question(self):
        draft = source('draft.md', False, 'Documentation experiment collected 141 labels.')
        reviewed = source('reviewed.md', True, 'Inbound queue failure in SMQ2.')
        lib = Library([draft, reviewed])
        self.assertEqual(lib.search('documentation experiment', 'reader'), [])
        self.assertIs(lib.search('documentation experiment', 'editor')[0][2], draft)
        self.assertTrue(accepted(lib.search('inbound queue SMQ2', 'reader')[0]))
        self.assertFalse(accepted(lib.search('bicycle torque queue repair', 'reader')[0]))

    def test_demotion_overrides_stale_inventory(self):
        path = ROOT / 'atlas/diagnostics/example.md'
        fm = dict(permalink='/atlas/diagnostics/example/', status='reviewed', verified=True, sitemap=True)
        page = make_page(ROOT, path, fm, '')
        url = page.canonical_url
        entry = {'canonical_url': url, 'readiness': {'reviewed_retrieval_eligible': True}}
        self.assertTrue(reader_eligible(page, entry, {url}))
        self.assertFalse(reader_eligible(page, entry, set()))
        self.assertFalse(reader_eligible(page, {}, {url}))
        for change in ({'verified': False}, {'status': 'draft'}, {'robots': 'noindex,follow'}, {'sitemap': False}):
            stale = make_page(ROOT, path, fm | change, '')
            self.assertFalse(reader_eligible(stale, entry, {url}))

    def test_line_locations_survive_hidden_code(self):
        p, = passages('<script>secret\nworker()</script>\n<p>Inspect the inbound queue.</p>', 4)
        self.assertEqual((p.location, p.text), ('7', 'Inspect the inbound queue.'))

    def test_claim_is_recomputed_and_detects_drift(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            article = root / 'research/executable-knowledge-architecture/index.md'
            article.parent.mkdir(parents=True)
            article.write_text('The scorer checks 2 required evidence instances across those questions.')
            tasks = root / 'datasets/documentation-contracts/tasks.json'
            tasks.parent.mkdir(parents=True)
            tasks.write_text(json.dumps({'tasks': [{'required_fact_ids': ['a']}, {'required_fact_ids': ['a']}]}))
            self.assertEqual(verify_claim(root)[0], 'SUPPORTED')
            tasks.write_text('{"tasks": []}')
            self.assertEqual(verify_claim(root)[0], 'DIVERGED')
            article.write_text('Claim removed.')
            self.assertEqual(verify_claim(root)[0], 'UNKNOWN')

    def test_repeated_signal_resumes_the_same_register_row(self):
        question = 'Which course candidate should I use?'
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            register = root / REGISTER
            register.parent.mkdir(parents=True)
            original = '| LIB-EXAMPLE | Which course candidate should I use? | merged | PR #999 | inspect |'
            register.write_text(original)
            first = register_matches(root, question)
            self.assertEqual(first[0]['key'], 'LIB-EXAMPLE')
            self.assertEqual(register_matches(root, question), first)
            self.assertEqual(register_matches(root, 'LIB-EXAMPLE'), first)
            self.assertEqual(register.read_text(), original)
            with patch('library_evidence.urlopen') as request:
                request.return_value.__enter__.return_value.read.return_value = json.dumps([
                    {'number': 999, 'title': 'Historical pointer', 'html_url': 'example'}
                ]).encode()
                self.assertEqual(open_work(question, first)[0]['title'], 'Historical pointer')


if __name__ == '__main__':
    unittest.main()
