"""Find a citable source passage or an editorial lead in the local checkout."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from html import unescape
import json
import math
from pathlib import Path
import re
import subprocess
from urllib.error import URLError
from urllib.request import Request, urlopen

from lib.content_model import make_page, parse_frontmatter
from search_discoverability_inventory import derive_route

import yaml

ROOT = Path(__file__).resolve().parents[1]
REGISTER = 'labs/ai-ready/engineering-course/COURSE_PROGRESS.md'
API = 'https://api.github.com/repos/dkharlanau/dkharlanau.github.io'
STOP = set('a an and are as at be by can do does for from how i in into is it me of on or our that the this to was what when where which with'.split())


def terms(text):
    return frozenset(re.findall(r'[a-z0-9]+', text.lower())) - STOP


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


@dataclass
class Passage:
    location: str
    text: str
    words: frozenset


@dataclass
class Source:
    path: str
    route: str
    status: str
    eligible: bool
    kind: str
    metadata: str
    passages: list[Passage]


def passages(body, offset=0):
    # Keep original line addresses when suppressing executable or hidden blocks.
    body = re.sub(r'<(script|style)\b[^>]*>.*?</\1>|<!--.*?-->', lambda m: '\n' * m[0].count('\n'),
                  body, flags=re.I | re.S)
    for number, line in enumerate(body.splitlines(), offset + 1):
        line = re.sub(r'<[^>]+>|\{%.*?%\}|\{\{.*?\}\}', ' ', line)
        line = re.sub(r'!?\[([^]]*)\]\([^)]*\)', r'\1', line)
        line = ' '.join(unescape(line).split())
        if len(line) >= 18 and len(line) <= 2000:
            yield Passage(str(number), line, terms(line))


def reader_eligible(page, entry, verified_urls):
    return (page.retrieval_eligible
            and page.canonical_url == entry.get('canonical_url')
            and page.canonical_url in verified_urls
            and entry.get('readiness', {}).get('reviewed_retrieval_eligible') is True)


def load_sources(root):
    clusters = read_json(root / 'ai/markdown-clusters.json')['entries']
    verified = {row['url'] for row in read_json(root / 'ai/verified-pages.json')['entries']}
    config = yaml.safe_load((root / '_config.yml').read_text())
    sources = []
    tracked = set(subprocess.check_output(['git', '-C', root, 'ls-files', '-z']).decode().split('\0'))
    html_roots = {'cv', 'lab', 'labs', 'datasets', 'ddd', 'products', 'faq', 'reusable-data-procedures', 'skill-hub'}
    html = sorted(p for p in tracked if p.endswith('.html') and p.split('/')[0] in html_roots)
    for path, entry in [(r['source_file'], r) for r in clusters] + [(p, {}) for p in html]:
        file = root / path
        if path not in tracked or not file.is_file():
            continue
        fm, body, error = parse_frontmatter(file)
        if error:
            continue
        page = make_page(root, file, fm, body)
        route = page.permalink or (derive_route(path, fm, config) if path.endswith('.html') else '')
        eligible = reader_eligible(page, entry, verified)
        offset = file.read_text().count('\n') - body.count('\n')
        metadata = ' '.join([page.title, page.description, *page.tags]) or path
        sources.append(Source(path, route, page.status or 'undeclared', eligible,
                              'HTML' if path.endswith('.html') else 'Markdown', metadata, list(passages(body, offset))))
    for entry in read_json(root / 'datasets/manifest.json')['entries']:
        path = 'datasets/' + entry['path']
        if path in tracked and (root / path).is_file():
            text = (root / path).read_text()
            sources.append(Source(path, '/' + path, 'catalog artifact', False, 'dataset',
                                  entry['title'] + ' ' + ' '.join(entry.get('tags', [])), list(passages(text))))
    for path in sorted(p for p in tracked if re.fullmatch(r'agent-skills/skills/[^/]+/SKILL.md', p)):
        fm, body, error = parse_frontmatter(root / path)
        if not error:
            offset = (root / path).read_text().count('\n') - body.count('\n')
            sources.append(Source(path, '', 'skill source', False, 'skill', f"{fm['name']} {fm['description']}",
                                  list(passages(body, offset))))
    for tool in yaml.safe_load((root / '_data/enterprise_engineering_toolkit.yml').read_text())['tools']:
        text = ' '.join([tool['name'], tool['purpose'], tool['surface'], tool['output']])
        sources.append(Source('_data/enterprise_engineering_toolkit.yml', tool['run_url'], 'tool catalog', False,
                              'launcher', text, [Passage(tool['id'], text, terms(text))]))
    for file in sorted((root / 'datasets/documentation-contracts').glob('*.json')):
        path = file.relative_to(root).as_posix()
        if path in tracked:
            data = read_json(file)
            text = f"Documentation contracts {file.stem} " + str(data.get('description', data.get('construction', '')))
            sources.append(Source(path, '/' + path, 'synthetic fixture', False, 'contract dataset', text,
                                  list(passages(file.read_text()))))
    return sources


class Library:
    def __init__(self, sources):
        self.sources = sources
        self.metadata = [terms(s.metadata) for s in sources]
        counts = Counter(t for words in self.metadata for t in words)
        self.weights = {t: 1 + math.log((len(sources) + 1) / (n + 1)) for t, n in counts.items()}
        self.unseen = 1 + math.log(len(sources) + 1)

    def search(self, question, mode, method='metadata'):
        query = terms(question)
        weights = {t: self.weights.get(t, self.unseen) for t in sorted(query)}
        total = sum(weights.values())
        if not total:
            return []
        rows = []
        for source, metadata in zip(self.sources, self.metadata):
            if mode == 'reader' and not source.eligible:
                continue
            meta_hits = metadata & query
            meta_score = len(meta_hits) / math.sqrt(max(1, len(query) * len(metadata)))
            if method == 'metadata' and not meta_hits:
                continue
            best, strength, coverage = None, 0, 0
            for p in source.passages:
                hits = query & p.words
                if not hits:
                    continue
                weight = sum(weights[t] for t in sorted(hits))
                # Prefer a shorter witness when two passages match the same terms.
                value = weight / total / (1 + 0.001 * len(p.words))
                if value > strength:
                    best, strength = p, value
                    coverage = sum(weights[t] for t in sorted(hits | meta_hits)) / total
            score = meta_score if method == 'metadata' else strength + meta_score
            if score > 0:
                rows.append((score, source.path, source, best, coverage))
        rows.sort(key=lambda row: (-row[0], row[1]))
        return rows


def accepted(row):
    return row is not None and row[3] is not None and row[4] >= 0.65


def register_matches(root, question):
    text = (root / REGISTER).read_text()
    # The human-readable signal table is the durable owner record.
    matches = []
    for line in text.splitlines():
        if not line.startswith('| LIB-'):
            continue
        key, subject, evidence, owner, action = [s.strip() for s in line.strip('|').split('|')]
        shared = terms(question) & terms(subject)
        if key.lower() == question.lower().strip() or len(shared) >= max(2, 0.6 * len(terms(subject))):
            matches.append(dict(key=key, question=subject, evidence=evidence, owner=owner, next=action))
    return matches


def open_work(question, records):
    page, found = 1, []
    numbers = {int(n) for r in records for n in re.findall(r'(?:pull/|issues/|#)(\d+)', r['owner'])}
    while True:
        req = Request(f'{API}/issues?state=open&per_page=100&page={page}', headers={'User-Agent': 'library-evidence'})
        with urlopen(req, timeout=8) as response:
            items = json.load(response)
        for item in items:
            shared = terms(item['title']) & terms(question)
            if item['number'] in numbers or (shared and len(shared) >= 0.5 * len(terms(question))):
                found.append({'title': item['title'], 'url': item['html_url']})
        if len(items) < 100:
            return found
        page += 1


def verify_claim(root):
    article = root / 'research/executable-knowledge-architecture/index.md'
    tasks_path = root / 'datasets/documentation-contracts/tasks.json'
    relative = article.relative_to(root)
    for number, line in enumerate(article.read_text().splitlines(), 1):
        match = re.search(r'The scorer checks (\d+) required evidence instances across those questions\.', line)
        if match:
            tasks = read_json(tasks_path)['tasks']
            if not isinstance(tasks, list):
                raise ValueError('expected a list of tasks')
            lists = [task['required_fact_ids'] for task in tasks]
            if any(not isinstance(ids, list) or any(not isinstance(i, str) for i in ids) for ids in lists):
                raise ValueError('expected evidence ID lists')
            count = sum(map(len, lists))
            verdict = 'SUPPORTED' if int(match[1]) == count else 'DIVERGED'
            return verdict, (f'{relative}:{number} — {match[0]}\n'
                             f'{tasks_path.relative_to(root)} — {len(tasks)} tasks, '
                             f'{count} evidence instances across task lists. {verdict}')
    return 'UNKNOWN', f'{relative} — claim wording unavailable. UNKNOWN'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument('question', nargs='?')
    choice.add_argument('--verify-claim', action='store_true', help='recount the article claim from raw task labels')
    parser.add_argument('--mode', choices=['reader', 'editor'], default='editor')
    parser.add_argument('--live', action='store_true', help='also check open public GitHub issues and PRs')
    args = parser.parse_args()
    if args.verify_claim:
        try:
            verdict, message = verify_claim(ROOT)
        except (OSError, KeyError, ValueError, TypeError) as error:
            verdict, message = 'UNKNOWN', f'Raw evidence unavailable: {error}. UNKNOWN'
        print(message)
        return int(verdict != 'SUPPORTED')
    library = Library(load_sources(ROOT))
    rows = library.search(args.question, args.mode)
    row = rows[0] if rows else None
    records = register_matches(ROOT, args.question)
    if accepted(row):
        _, _, source, p, _ = row
        print('Reviewed source candidate' if source.eligible else 'Editorial lead only',
              f'[{source.kind}, {source.status}]')
        print(f'{source.path}:{p.location}', source.route)
        print(p.text)
        if not source.eligible:
            reviewed = library.search(args.question, 'reader')
            if not accepted(reviewed[0] if reviewed else None):
                print('Only an editorial lead cleared the threshold for this question.')
        else:
            url = 'https://dkharlanau.github.io' + source.route
            edges = read_json(ROOT / 'ai/rag/related.json')['edges']
            related = next((e for e in edges if e['source_url'] == url and e['valid']), None)
            if related:
                print('Related reading:', related['target_url'])
        print('Next: compare the passage with the whole question.' if source.eligible else
              'Next: inspect the source and request review before citing it as reader evidence.')
    elif not records:
        print('Insufficient evidence. Narrow the question or inspect an editorial source.')
        if args.mode == 'editor' and row and row[4] >= 0.4:
            print('Unconfirmed search lead:', row[2].path, f'[{row[2].kind}, {row[2].status}]')
    for record in records:
        print('Recorded editorial work:', record['key'], record['owner'])
        if args.mode == 'editor':
            print(record['evidence'], record['next'])
    if not records:
        print('No matching signal in the course register.')
    if args.live:
        try:
            matches = open_work(args.question, records)
            for match in matches:
                print('Already open:', match['title'], match['url'])
            if not matches:
                print('No open title or recorded PR matched.')
        except (URLError, TimeoutError, ValueError, OSError) as error:
            print(f'Open work unknown: {error}')
    else:
        print('Live work status unknown. Use --live to check GitHub.')


if __name__ == '__main__':
    raise SystemExit(main())
